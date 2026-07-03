"""Landing page — full-width, no sidebar."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
from src.theme import inject_css
from src.model_service import load_model, load_city_metadata, model_input_shape, get_cities

inject_css()

st.markdown("""
<style>
section[data-testid="stSidebar"],
[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"] { display: none !important; }
[data-testid="stAppViewContainer"] > .main { margin-left: 0 !important; }
.stMainBlockContainer {
    max-width: 1100px !important;
    padding-left: 2.5rem !important;
    padding-right: 2.5rem !important;
    padding-top: 0 !important;
}
/* Remove header from layout so hero reaches the very top */
header[data-testid="stHeader"] { display: none !important; }
</style>
""", unsafe_allow_html=True)

try:
    _model  = load_model()
    _meta   = load_city_metadata()
    _cities = get_cities(_meta)
    _params = _model.count_params()
    _ok     = True
except Exception:
    _ok     = False
    _cities = []
    _params = 39329

n = len(_cities) if _ok else 27

# ── HERO ──────────────────────────────────────────────────────────────────────
dot   = "#16c784" if _ok else "#ff4757"
label = f"Model online &nbsp;&middot;&nbsp; {n} districts ready" if _ok else "Model offline — place artifacts in models/"

st.markdown(f"""
<div style="background:linear-gradient(160deg,#040e1c 0%,#091728 55%,#07192d 100%);
            border:1px solid #1a2e4a;border-radius:16px;
            padding:4rem 3.5rem 3.5rem;margin-bottom:0;position:relative;overflow:hidden;
            min-height:90vh;box-sizing:border-box;
            display:flex;flex-direction:column;justify-content:center;">
    <div style="position:absolute;top:0;right:0;width:480px;height:100%;
                background:radial-gradient(ellipse at 80% 40%,rgba(20,184,166,0.07) 0%,transparent 65%);
                pointer-events:none;"></div>
    <div style="position:absolute;bottom:-80px;left:-40px;width:300px;height:300px;
                background:radial-gradient(circle,rgba(14,165,233,0.04) 0%,transparent 70%);
                pointer-events:none;"></div>
    <div style="display:flex;align-items:center;gap:0.9rem;margin-bottom:1.5rem;flex-wrap:wrap;">
        <div style="font-family:'JetBrains Mono',monospace;font-size:0.62rem;font-weight:700;
                    text-transform:uppercase;letter-spacing:0.15em;color:#3d5a78;">
            EC6301 &nbsp;&middot;&nbsp; Artificial Intelligence &nbsp;&middot;&nbsp; University of Ruhuna
        </div>
        <div style="display:inline-flex;align-items:center;gap:0.45rem;
                    background:rgba(255,255,255,0.04);border:1px solid rgba(255,255,255,0.07);
                    border-radius:20px;padding:0.2rem 0.75rem;">
            <span style="width:6px;height:6px;border-radius:50%;background:{dot};
                         display:inline-block;box-shadow:0 0 8px {dot};flex-shrink:0;"></span>
            <span style="font-family:'JetBrains Mono',monospace;font-size:0.62rem;
                         color:rgba(255,255,255,0.5);">{label}</span>
        </div>
    </div>
    <div style="font-family:'Space Grotesk',sans-serif;font-size:3.2rem;font-weight:800;
                line-height:1.08;letter-spacing:-0.035em;margin-bottom:1.1rem;">
        <span style="color:#dce7f0;">Know before</span><br>
        <span style="color:#14b8a6;">it floods.</span>
    </div>
    <div style="font-family:'Inter',sans-serif;font-size:1rem;color:#7a9ab5;
                line-height:1.75;max-width:500px;margin-bottom:2.25rem;">
        LSTM-based multivariate rainfall forecasting across {n}&nbsp;Sri Lankan districts.
        Enter 7&nbsp;days of observations get an instant next-day flood risk assessment.
    </div>
    <div style="display:flex;gap:1.5rem;align-items:center;flex-wrap:wrap;">
        <div style="font-family:'JetBrains Mono',monospace;font-size:0.68rem;color:#3d5a78;
                    display:flex;gap:1.5rem;">
            <span><span style="color:#14b8a6;font-weight:700;">{n}</span> districts</span>
            <span><span style="color:#14b8a6;font-weight:700;">7</span>-day window</span>
            <span><span style="color:#14b8a6;font-weight:700;">4</span> risk levels</span>
            <span><span style="color:#14b8a6;font-weight:700;">next-day</span> forecast</span>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height:2.5rem'></div>", unsafe_allow_html=True)

# ── GET STARTED ───────────────────────────────────────────────────────────────
st.markdown('<div class="eyebrow">Get started</div>', unsafe_allow_html=True)

st.markdown("""
<div style="background:linear-gradient(120deg,#071828 0%,#0a2035 50%,#071422 100%);
            border:1px solid #1e3a5a;border-top:2px solid #14b8a6;
            border-radius:14px;padding:2.5rem 3rem;">
    <div style="display:flex;align-items:flex-start;justify-content:space-between;
                flex-wrap:wrap;gap:2rem;">
        <div style="flex:1;min-width:280px;">
            <div style="font-family:'Space Grotesk',sans-serif;font-size:1.45rem;
                        font-weight:700;color:#dce7f0;letter-spacing:-0.025em;
                        line-height:1.3;margin-bottom:0.65rem;">
                Run a flood risk forecast now.
            </div>
            <div style="font-size:0.875rem;color:#7a9ab5;line-height:1.7;max-width:460px;">
                Select a district, enter 7&nbsp;days of weather observations,
                and get a next-day rainfall prediction with risk classification.
                Takes under a minute. No sign-in required.
            </div>
            <div style="display:flex;gap:2rem;margin-top:1.25rem;flex-wrap:wrap;">
                <div style="font-family:'JetBrains Mono',monospace;font-size:0.65rem;color:#3d5a78;">
                    <span style="color:#14b8a6;font-weight:700;">Manual entry</span>
                    &nbsp;&mdash;&nbsp; fill in the tabbed form
                </div>
                <div style="font-family:'JetBrains Mono',monospace;font-size:0.65rem;color:#3d5a78;">
                    <span style="color:#14b8a6;font-weight:700;">CSV upload</span>
                    &nbsp;&mdash;&nbsp; drop a 7-row spreadsheet
                </div>
            </div>
        </div>
        <div style="min-width:200px;">
            <div style="font-family:'JetBrains Mono',monospace;font-size:0.6rem;font-weight:700;
                        text-transform:uppercase;letter-spacing:0.12em;color:#3d5a78;margin-bottom:0.65rem;">
                What you&apos;ll get
            </div>
            <div style="font-size:0.78rem;color:#7a9ab5;line-height:1.6;">
                <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.35rem;">
                    <span style="color:#14b8a6;">&#9654;</span> Next-day rainfall in mm
                </div>
                <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.35rem;">
                    <span style="color:#14b8a6;">&#9654;</span> Low / Medium / High / Extreme risk level
                </div>
                <div style="display:flex;align-items:center;gap:0.5rem;margin-bottom:0.35rem;">
                    <span style="color:#14b8a6;">&#9654;</span> Visual risk meter &amp; trend charts
                </div>
                <div style="display:flex;align-items:center;gap:0.5rem;">
                    <span style="color:#14b8a6;">&#9654;</span> 7-day weather breakdown
                </div>
            </div>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='height:0.75rem'></div>", unsafe_allow_html=True)
cta_col, _ = st.columns([2, 5])
with cta_col:
    if st.button("Start a forecast", type="primary", use_container_width=True, icon=":material/arrow_forward:"):
        st.switch_page("pages/predict.py")

st.markdown("<div style='height:2.5rem'></div>", unsafe_allow_html=True)

# ── HOW IT WORKS ─────────────────────────────────────────────────────────────
st.markdown('<div class="eyebrow">How it works</div>', unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)
steps_data = [
    (c1, "01", "Select a district",
     "Pick from 27 Sri Lankan districts. The model automatically adapts to each region's climate patterns to deliver a localised forecast.",
     "#14b8a6",
     "M15 10.5a3 3 0 1 1-6 0 3 3 0 0 1 6 0Zm4.5 0c0 7.142-7.5 11.25-7.5 11.25S4.5 17.642 4.5 10.5a7.5 7.5 0 1 1 15 0Z"),
    (c2, "02", "Enter 7-day observations",
     "Provide daily temperature, precipitation, wind speed, and solar radiation for the past week — via the tabbed form or a CSV upload.",
     "#0ea5e9",
     "M16.862 4.487l1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Z"),
    (c3, "03", "Receive risk assessment",
     "The LSTM predicts next-day rainfall in mm and classifies it as Low, Medium, High, or Extreme — aligned with Sri Lanka Met Dept advisory levels.",
     "#8b5cf6",
     "M3 13.125C3 12.504 3.504 12 4.125 12h2.25c.621 0 1.125.504 1.125 1.125v6.75C7.5 20.496 6.996 21 6.375 21h-2.25A1.125 1.125 0 0 1 3 19.875v-6.75ZM9.75 8.625c0-.621.504-1.125 1.125-1.125h2.25c.621 0 1.125.504 1.125 1.125v11.25c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 0 1-1.125-1.125V8.625ZM16.5 4.125c0-.621.504-1.125 1.125-1.125h2.25C20.496 3 21 3.504 21 4.125v15.75c0 .621-.504 1.125-1.125 1.125h-2.25a1.125 1.125 0 0 1-1.125-1.125V4.125Z"),
]
for col, num, title, body, color, d in steps_data:
    with col:
        st.markdown(f"""
<div style="background:#0d1629;border:1px solid #1a2e4a;border-radius:12px;
            padding:1.6rem 1.5rem;height:100%;position:relative;overflow:hidden;">
    <div style="position:absolute;top:1rem;right:1.25rem;
                font-family:'JetBrains Mono',monospace;font-size:2.5rem;font-weight:800;
                color:{color};opacity:0.07;letter-spacing:-0.04em;line-height:1;">{num}</div>
    <div style="width:40px;height:40px;border-radius:9px;background:{color}18;
                display:flex;align-items:center;justify-content:center;margin-bottom:1.1rem;">
        <svg width="18" height="18" fill="none" stroke="{color}" stroke-width="1.8"
             stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24">
            <path d="{d}"/>
        </svg>
    </div>
    <div style="font-family:'Space Grotesk',sans-serif;font-size:0.925rem;font-weight:700;
                color:#dce7f0;letter-spacing:-0.02em;margin-bottom:0.55rem;">{title}</div>
    <div style="font-size:0.8rem;color:#7a9ab5;line-height:1.65;">{body}</div>
</div>""", unsafe_allow_html=True)

st.markdown("<div style='height:2.5rem'></div>", unsafe_allow_html=True)

# ── RISK LEVELS ───────────────────────────────────────────────────────────────
st.markdown('<div class="eyebrow">Risk levels</div>', unsafe_allow_html=True)

rl1, rl2 = st.columns(2)
_risk_levels = [
    ("Low",     "#16c784", "< 8 mm",     "No significant flood risk detected. Conditions appear stable."),
    ("Medium",  "#f7b731", "8 – 14 mm",  "Moderate rainfall risk detected. Monitor local weather updates."),
    ("High",    "#ff6b35", "15 – 21 mm", "Heavy rainfall risk detected. Prepare for possible flooding."),
    ("Extreme", "#ff4757", "≥ 22 mm",    "Severe rainfall risk detected. Immediate precautions recommended."),
]
for i, (level, color, rng, msg) in enumerate(_risk_levels):
    with (rl1 if i < 2 else rl2):
        st.markdown(f"""
<div style="display:flex;align-items:center;gap:1.1rem;background:#0d1629;
            border:1px solid #1a2e4a;border-left:3px solid {color};
            border-radius:10px;padding:0.9rem 1.2rem;margin-bottom:0.5rem;">
    <div style="min-width:100px;">
        <div style="font-family:'JetBrains Mono',monospace;font-size:0.6rem;font-weight:700;
                    text-transform:uppercase;letter-spacing:0.1em;color:{color};margin-bottom:0.2rem;">{level}</div>
        <div style="font-family:'JetBrains Mono',monospace;font-size:0.9rem;font-weight:700;
                    color:#dce7f0;">{rng}</div>
    </div>
    <div style="font-size:0.78rem;color:#7a9ab5;line-height:1.5;border-left:1px solid #1a2e4a;
                padding-left:1.1rem;">{msg}</div>
</div>""", unsafe_allow_html=True)

# ── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("<div style='height:2.5rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="border-top:1px solid #1a2e4a;padding-top:1.5rem;
            display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:0.5rem;">
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.65rem;color:#3d5a78;">
        Department of Electrical and Information Engineering &nbsp;&middot;&nbsp; University of Ruhuna &nbsp;&middot;&nbsp; 2025
    </div>
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.62rem;color:#2d4560;">
        AI estimates only &mdash; not an official warning system
    </div>
</div>""", unsafe_allow_html=True)
