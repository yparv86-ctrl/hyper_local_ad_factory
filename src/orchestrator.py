import os
import json
import time
from typing import Generator, Any
from google import genai
from pydantic import BaseModel
from src.schemas import (
    LocalAdCampaignPayload, 
    EnterpriseCampaignPayload, 
    EnterpriseMetrics,
    TargetPersona,
    MarketingHook,
    AdCopyVariation
)
from src.prompts import ANALYST_PROMPT, CREATIVE_PROMPT, OPTIMIZER_PROMPT

class AdOrchestrator:
    def __init__(self):
        self.api_key = os.getenv("GEMINI_API_KEY")
        if self.api_key:
            self.client = genai.Client(api_key=self.api_key)
        else:
            self.client = None

    def _generate_structured(self, prompt: str, schema: Any) -> Any:
        if not self.client:
            # Fallback for development without API key
            time.sleep(1)
            # Create a more realistic mock based on the schema
            if schema.__name__ == "AnalystOutput":
                return schema(
                    competitor_analysis_summary="Analysis for " + prompt[:20],
                    target_personas=[
                        TargetPersona(persona_name="Premium Client", pain_point="Lack of exclusivity", desire="Tailored excellence"),
                        TargetPersona(persona_name="Enterprise Leader", pain_point="Efficiency gaps", desire="Seamless integration")
                    ]
                )
            elif schema.__name__ == "CreativeOutput":
                return schema(
                    psychological_hooks=[
                        MarketingHook(angle_type="Exclusivity", hook_text="Reserved for the few.", rationale="Creates scarcity."),
                        MarketingHook(angle_type="Precision", hook_text="Engineered to perfection.", rationale="Builds trust.")
                    ],
                    ad_variations=[
                        AdCopyVariation(
                            variation_name="Variation 1",
                            headline="Elevate Your Standard",
                            primary_text="Experience the future of excellence.",
                            call_to_action="Learn More",
                            media_brief="Sleek minimalist visual."
                        )
                    ]
                )
            elif schema.__name__ == "EnterpriseMetrics":
                return schema(
                    brand_alignment=0.95,
                    conversion_probability=0.85,
                    market_fit=0.90,
                    innovation_score=0.88
                )
            return schema.model_construct()

        response = self.client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt,
            config={
                "response_mime_type": "application/json",
                "response_schema": schema,
            },
        )
        return response.parsed

    def run_pipeline(self, biz_name: str, industry: str, promotion: str, location: str) -> Generator[dict, None, None]:
        # Agent 1: Market Analyst
        yield {"status": "Market Analyst is deconstructing competitor density maps...", "step": 1}
        analyst_input = ANALYST_PROMPT.format(
            biz_name=biz_name, industry=industry, promotion=promotion, location=location
        )
        
        # We need a partial schema for the first step or use the full one and fill it.
        # Let's define what Analyst returns.
        class AnalystOutput(BaseModel):
            competitor_analysis_summary: str
            target_personas: list[TargetPersona]

        analyst_results = self._generate_structured(analyst_input, AnalystOutput)
        yield {"status": "✓ Analyst Analysis Complete", "data": analyst_results, "step": 1}

        # Agent 2: Creative Director
        yield {"status": "Creative Director is calibrating hyper-focused cognitive hooks...", "step": 2}
        creative_input = CREATIVE_PROMPT.format(
            analysis_summary=analyst_results.competitor_analysis_summary,
            personas=json.dumps([p.model_dump() for p in analyst_results.target_personas])
        )
        
        class CreativeOutput(BaseModel):
            psychological_hooks: list[MarketingHook]
            ad_variations: list[AdCopyVariation]

        creative_results = self._generate_structured(creative_input, CreativeOutput)
        yield {"status": "✓ Creative Direction Complete", "data": creative_results, "step": 2}

        # Agent 3: Enterprise Optimizer
        yield {"status": "Enterprise Optimizer is calculating metrics and final report...", "step": 3}
        
        campaign_data = {
            **analyst_results.model_dump(),
            **creative_results.model_dump()
        }
        
        optimizer_input = OPTIMIZER_PROMPT.format(
            campaign_data=json.dumps(campaign_data)
        )

        # For the Optimizer, we want streaming for the executive summary, 
        # but we also need structured metrics.
        # One way is to do it in two calls or one call with structured output including the summary.
        # But the requirement says "streaming text output (Executive Summary)".
        
        # To get both structured metrics and streaming text, I'll do a structured call for metrics
        # and then a streaming call for the summary, OR I'll just use the streaming call to get both (harder to parse).
        # Let's do a structured call for metrics first.
        
        metrics = self._generate_structured(optimizer_input, EnterpriseMetrics)
        
        # Now stream the executive summary
        summary_placeholder = ""
        if self.client:
            stream = self.client.models.generate_content_stream(
                model="gemini-2.0-flash",
                contents=f"{optimizer_input}\n\nFocus ONLY on providing the Executive Summary text now. Do not return JSON.",
            )
            for chunk in stream:
                if chunk.text:
                    summary_placeholder += chunk.text
                    yield {"status": "streaming_summary", "chunk": chunk.text, "full_text": summary_placeholder, "step": 3}
        else:
            # Fallback
            summary_placeholder = "This is a simulated enterprise executive summary for " + biz_name
            for word in summary_placeholder.split():
                time.sleep(0.1)
                yield {"status": "streaming_summary", "chunk": word + " ", "full_text": "", "step": 3}
            yield {"status": "streaming_summary", "chunk": "", "full_text": summary_placeholder, "step": 3}

        # Final Payload
        final_payload = EnterpriseCampaignPayload(
            competitor_analysis_summary=analyst_results.competitor_analysis_summary,
            target_personas=analyst_results.target_personas,
            psychological_hooks=creative_results.psychological_hooks,
            ad_variations=creative_results.ad_variations,
            enterprise_metrics=metrics,
            executive_summary=summary_placeholder
        )
        
        yield {"status": "✓ Pipeline Complete", "final_data": final_payload, "step": 4}
