from pydantic import BaseModel, Field
from typing import List

class TargetPersona(BaseModel):
    persona_name: str = Field(..., description="Name of the specific customer segment.")
    pain_point: str = Field(..., description="The core frustration or problem.")
    desire: str = Field(..., description="The ultimate positive outcome.")

class MarketingHook(BaseModel):
    angle_type: str = Field(..., description="Psychological angle.")
    hook_text: str = Field(..., description="The attention-grabbing opening line.")
    rationale: str = Field(..., description="Why this hook works.")

class AdCopyVariation(BaseModel):
    variation_name: str = Field(..., description="E.g., Variation 1.")
    headline: str = Field(..., description="Meta Ad headline.")
    primary_text: str = Field(..., description="The main ad copy body text.")
    call_to_action: str = Field(..., description="Explicit CTA.")
    media_brief: str = Field(..., description="Visual asset suggestion.")

class EnterpriseMetrics(BaseModel):
    brand_alignment: float = Field(..., description="Score from 0 to 1 representing how well the content aligns with brand values.")
    conversion_probability: float = Field(..., description="Estimated probability of conversion.")
    market_fit: float = Field(..., description="Score from 0 to 1 representing market fit.")
    innovation_score: float = Field(..., description="Score from 0 to 1 representing the innovation level of the copy.")

class LocalAdCampaignPayload(BaseModel):
    competitor_analysis_summary: str = Field(..., description="Summary of local competitor positioning.")
    target_personas: List[TargetPersona] = Field(..., max_items=2)
    psychological_hooks: List[MarketingHook] = Field(..., max_items=3)
    ad_variations: List[AdCopyVariation] = Field(..., max_items=3)

class EnterpriseCampaignPayload(LocalAdCampaignPayload):
    enterprise_metrics: EnterpriseMetrics
    executive_summary: str = Field(..., description="A high-level summary for stakeholders.")
