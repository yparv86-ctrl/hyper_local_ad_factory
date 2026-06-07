import streamlit as st
import time
import json
import pandas as pd
from src.orchestrator import AdOrchestrator
from src.utils import save_session_to_json, export_to_dataframe

# Initialize Orchestrator
orchestrator = AdOrchestrator()

# --- CINEMATIC CONFIGURATION & THEME INJECTION ---
st.set_page_config(page_title="ATELIER AI | The Automated Creative Engine", page_icon="⚙️", layout="wide")

# Apple & Tesla Minimalist Design System
st.markdown("""
    <style>
    /* Global Reset & Typography */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@200;300;400;500;600&display=swap');
    
    .stApp {
        background-color: #000000;
        color: #F5F5F7;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }
    
    /* Elegant Sidebar Partitioning */
    section[data-testid="stSidebar"] {
        background-color: #0A0A0C !important;
        border-right: 1px solid #1C1C1E;
        padding-top: 2rem;
    }
    
    /* Apple-Style Minimalist Input Fields */
    .stTextInput>div>div>input {
        background-color: #121214 !important;
        color: #FFFFFF !important;
        border: 1px solid #2C2C2E !important;
        border-radius: 8px !important;
        padding: 0.75rem !important;
        font-size: 0.9rem !important;
        font-weight: 300 !important;
        letter-spacing: 0.5px;
        transition: all 0.2s cubic-bezier(0.25, 1, 0.5, 1);
    }
    .stTextInput>div>div>input:focus {
        border-color: #FFFFFF !important;
        box-shadow: 0 0 0 1px #FFFFFF !important;
    }
    
    /* Typography Layout System */
    h1 {
        font-weight: 200 !important;
        letter-spacing: -1px !important;
        color: #FFFFFF !important;
        font-size: 3rem !important;
        margin-bottom: 0.5rem !important;
    }
    h2 {
        font-weight: 300 !important;
        letter-spacing: -0.5px !important;
        color: #FFFFFF !important;
        font-size: 1.75rem !important;
    }
    h3 {
        font-weight: 400 !important;
        letter-spacing: 1px !important;
        color: #86868B !important;
        font-size: 0.8rem !important;
        text-transform: uppercase;
    }
    
    /* High-Performance Action Button (Tesla Style) */
    div.stButton > button:first-child {
        background-color: #FFFFFF !important;
        color: #000000 !important;
        font-weight: 500 !important;
        font-size: 0.9rem !important;
        letter-spacing: 0.5px !important;
        border: none !important;
        border-radius: 30px !important; /* Rounded pill style */
        padding: 0.75rem 2rem !important;
        transition: all 0.25s cubic-bezier(0.25, 1, 0.5, 1) !important;
        width: 100% !important;
        margin-top: 1.5rem;
    }
    div.stButton > button:first-child:hover {
        background-color: #E8E8ED !important;
        transform: scale(1.01);
    }
    
    /* Monolithic Content Cards */
    .tesla-card {
        background-color: #0A0A0C;
        border: 1px solid #1C1C1E;
        padding: 2rem;
        border-radius: 12px;
        margin-bottom: 1.5rem;
        transition: border-color 0.3s ease;
    }
    .tesla-card:hover {
        border-color: #3A3A3C;
    }
    .editorial-hook {
        font-size: 1.5rem;
        font-weight: 300;
        line-height: 1.4;
        color: #F5F5F7;
        letter-spacing: -0.3px;
    }
    
    /* Clean status bar styling override */
    .stStatusWidget {
        background-color: #0A0A0C !important;
        border: 1px solid #1C1C1E !important;
        border-radius: 8px !important;
    }

    /* Metric Badges */
    .metric-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        background-color: #1C1C1E;
        color: #FFFFFF;
        font-size: 0.75rem;
        font-weight: 500;
        letter-spacing: 0.5px;
        border: 1px solid #3A3A3C;
        margin-right: 0.5rem;
        margin-bottom: 0.5rem;
    }
    .metric-value {
        color: #00FF41; /* Matrix/Tesla green for positive metrics */
        margin-left: 0.25rem;
    }
    </style>
""", unsafe_allow_html=True)

# --- CANVAS DISPLAY SYSTEM ---
st.markdown("<div style='margin-top: 3rem;'></div>", unsafe_allow_html=True)
st.markdown("<h1>Atelier AI.</h1>", unsafe_allow_html=True)
st.markdown("<p style='color: #86868B; font-size: 1.1rem; font-weight: 300; letter-spacing: -0.1px; margin-bottom: 4rem;'>Autonomous Creative Capital for Premium Enterprises.</p>", unsafe_allow_html=True)

# --- SIDEBAR INTERFACE MATRIX ---
st.sidebar.markdown("<h3>System Configuration</h3>", unsafe_allow_html=True)
biz_name = st.sidebar.text_input("ENTERPRISE / BRAND", placeholder="e.g., LUNAR RESEARCH")
industry = st.sidebar.text_input("VERTICAL / SECTOR", placeholder="e.g., Aerospace Architecture")
promotion = st.sidebar.text_input("OFFERING / PROMOTION", placeholder="e.g., Private Fleet Access")
location = st.sidebar.text_input("GEOGRAPHIC NODE", placeholder="e.g., Global Matrix")

generate_btn = st.sidebar.button("Initialize Engine")

# Initialize session state for persistence
if 'campaign_data' not in st.session_state:
    st.session_state.campaign_data = None
if 'summary_text' not in st.session_state:
    st.session_state.summary_text = ""

# --- EXECUTION STAGE ---
if generate_btn:
    if not (biz_name and industry and promotion and location):
        st.sidebar.error("Parameters incomplete.")
    else:
        try:
            st.session_state.summary_text = ""
            
            with st.status("Assembling Creative Assets...", expanded=True) as status:
                summary_container = st.empty() # Container for streaming summary inside status or outside
                for update in orchestrator.run_pipeline(biz_name, industry, promotion, location):
                    if update["status"] == "streaming_summary":
                        st.session_state.summary_text = update["full_text"]
                        # Optionally show it as it streams
                        # summary_container.write(st.session_state.summary_text)
                    elif update["status"] == "✓ Pipeline Complete":
                        st.session_state.campaign_data = update["final_data"]
                        status.update(label="System Ready.", state="complete", expanded=False)
                    else:
                        st.write(update["status"])
            
            # Save to history
            if st.session_state.campaign_data:
                save_session_to_json(st.session_state.campaign_data.model_dump())

        except Exception as e:
            st.error(f"Execution terminated: {str(e)}")

# --- DISPLAY STAGE ---
if st.session_state.campaign_data:
    data = st.session_state.campaign_data
    
    # Metric Badges
    st.markdown(f"""
    <div style="margin-bottom: 2rem;">
        <span class="metric-badge">BRAND ALIGNMENT <span class="metric-value">{data.enterprise_metrics.brand_alignment:.2f}</span></span>
        <span class="metric-badge">CONVERSION PROB <span class="metric-value">{data.enterprise_metrics.conversion_probability:.2f}</span></span>
        <span class="metric-badge">MARKET FIT <span class="metric-value">{data.enterprise_metrics.market_fit:.2f}</span></span>
        <span class="metric-badge">INNOVATION <span class="metric-value">{data.enterprise_metrics.innovation_score:.2f}</span></span>
    </div>
    """, unsafe_allow_html=True)

    # Distribution Matrix (Tabs)
    tab1, tab2, tab3 = st.tabs(["Strategic Matrix", "Creative Ad Copy", "Enterprise Report"])

    with tab1:
        st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
        col1, col2 = st.columns(2, gap="large")
        with col1:
            st.markdown(f"""
            <div class="tesla-card">
                <h3>Competitor Analysis</h3>
                <p style="color: #86868B; font-size: 0.95rem; line-height: 1.5; font-weight: 300; margin-top: 1rem;">
                    {data.competitor_analysis_summary}
                </p>
            </div>
            """, unsafe_allow_html=True)
        with col2:
            st.markdown("<h3>Target Personas</h3>", unsafe_allow_html=True)
            for persona in data.target_personas:
                st.markdown(f"""
                <div class="tesla-card">
                    <p style="color: #FFFFFF; font-size: 1.1rem; font-weight: 400;">{persona.persona_name}</p>
                    <p style="color: #86868B; font-size: 0.9rem; font-weight: 300;">Pain: {persona.pain_point}</p>
                    <p style="color: #FFFFFF; font-size: 0.9rem; font-weight: 300;">Desire: {persona.desire}</p>
                </div>
                """, unsafe_allow_html=True)

    with tab2:
        st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
        st.markdown("<h3>Psychological Hooks</h3>", unsafe_allow_html=True)
        hooks_cols = st.columns(len(data.psychological_hooks))
        for i, hook in enumerate(data.psychological_hooks):
            with hooks_cols[i]:
                st.markdown(f"""
                <div class="tesla-card">
                    <h3>{hook.angle_type}</h3>
                    <p class="editorial-hook" style="font-size: 1.1rem; margin-top: 1rem;">“{hook.hook_text}”</p>
                    <p style="color: #86868B; font-size: 0.8rem; margin-top: 1rem;">{hook.rationale}</p>
                </div>
                """, unsafe_allow_html=True)
        
        st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
        st.markdown("<h3>Ad Variations</h3>", unsafe_allow_html=True)
        for var in data.ad_variations:
            with st.expander(f"{var.variation_name}: {var.headline}"):
                st.write(f"**Primary Text:** {var.primary_text}")
                st.write(f"**CTA:** {var.call_to_action}")
                st.write(f"**Media Brief:** {var.media_brief}")

    with tab3:
        st.markdown("<div style='margin-top: 2rem;'></div>", unsafe_allow_html=True)
        st.markdown("<h3>Executive Summary</h3>", unsafe_allow_html=True)
        st.markdown(f"""
        <div class="tesla-card">
            <p style="color: #F5F5F7; font-size: 1.1rem; line-height: 1.6; font-weight: 300;">
                {data.executive_summary if data.executive_summary else st.session_state.summary_text}
            </p>
        </div>
        """, unsafe_allow_html=True)
        
        # Export Features
        st.markdown("<h3>Export Suite</h3>", unsafe_allow_html=True)
        col_ex1, col_ex2 = st.columns(2)
        
        # JSON Export
        json_string = json.dumps(data.model_dump(), indent=2)
        col_ex1.download_button(
            label="Download Campaign JSON",
            data=json_string,
            file_name=f"campaign_{biz_name.lower().replace(' ', '_')}.json",
            mime="application/json"
        )
        
        # CSV Export (via Pandas)
        df = export_to_dataframe([data.model_dump()])
        csv = df.to_csv(index=False).encode('utf-8')
        col_ex2.download_button(
            label="Download Campaign CSV",
            data=csv,
            file_name=f"campaign_{biz_name.lower().replace(' ', '_')}.csv",
            mime="text/csv"
        )

elif not generate_btn:
    st.markdown(
        "<div style='margin-top: 8rem; color: #3A3A3C; font-weight: 300; font-size: 1rem; letter-spacing: -0.2px;'>"
        "Waiting for input parameters. Define your configuration in the console panel to compile."
        "</div>", 
        unsafe_allow_html=True
    )
