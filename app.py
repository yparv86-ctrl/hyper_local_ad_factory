import streamlit as st
import time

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

# --- EXECUTION STAGE ---
if generate_btn:
    if not (biz_name and industry and promotion and location):
        st.sidebar.error("Parameters incomplete.")
    else:
        try:
            with st.status("Assembling Creative Assets...", expanded=True) as status:
                st.write("✓ Deconstructing competitor density maps...")
                time.sleep(1.0)
                st.write("✓ Calibrating hyper-focused cognitive hooks...")
                time.sleep(1.0)
                st.write("✓ Formatting final strategic copy blueprints...")
                time.sleep(0.8)
                status.update(label="System Ready.", state="complete", expanded=False)
            
            st.markdown("<div style='margin-top: 3rem;'></div>", unsafe_allow_html=True)
            st.markdown("<h2>Campaign Archetype Matrix</h2>", unsafe_allow_html=True)
            st.markdown("<hr style='border-color: #1C1C1E; margin-bottom: 2rem;'>", unsafe_allow_html=True)
            
            col1, col2 = st.columns(2, gap="large")
            
            with col1:
                st.markdown(f"""
                <div class="tesla-card">
                    <h3>01 / CORE AUDIENCE PERSPECTIVE</h3>
                    <p style="color: #FFFFFF; font-size: 1.2rem; font-weight: 300; margin-top: 1rem; margin-bottom: 0.5rem;">The Sovereign Connoisseur</p>
                    <p style="color: #86868B; font-size: 0.95rem; line-height: 1.5; font-weight: 300;">
                        Discerning clients navigating premium markets in {location} requiring absolute precision, seamless onboarding, and high-tier status validation.
                    </p>
                </div>
                """, unsafe_allow_html=True)
                
            with col2:
                st.markdown(f"""
                <div class="tesla-card">
                    <h3>02 / STRATEGIC PSYCHOLOGICAL ANGLE</h3>
                    <div style="margin-top: 1rem;"></div>
                    <p class="editorial-hook">“Some constraints are chosen. Others are engineered away. Elevate your approach to {industry} permanently.”</p>
                </div>
                """, unsafe_allow_html=True)
                
        except Exception as e:
            st.error(f"Execution terminated: {str(e)}")
else:
    st.markdown(
        "<div style='margin-top: 8rem; color: #3A3A3C; font-weight: 300; font-size: 1rem; letter-spacing: -0.2px;'>"
        "Waiting for input parameters. Define your configuration in the console panel to compile."
        "</div>", 
        unsafe_allow_html=True
    )