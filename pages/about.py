"""About page — project overview, team, dataset, methodology, references."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
from src.theme import inject_css

inject_css()

st.markdown('<div class="page-title">About This Project</div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">EC6301 Artificial Intelligence · Mini Project · University of Ruhuna</div>', unsafe_allow_html=True)

# ── Project overview ──────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Overview</div>', unsafe_allow_html=True)
st.markdown("""
<div class="card card-shadow" style="padding:1.5rem;">
    <p style="font-size:0.9rem;color:#334155;line-height:1.7;margin:0;">
        Floods caused by heavy rainfall are among the most frequent natural disasters affecting Sri Lanka,
        leading to infrastructure damage, economic loss, and threats to human safety.
        This project develops an LSTM-based deep-learning early warning system that predicts
        short-term daily rainfall intensity from multivariate meteorological time-series data
        and automatically classifies the result into actionable flood risk levels.
        The system addresses the gap identified in literature where most studies focus on prediction
        accuracy alone, without integrating an operational early-warning output.
    </p>
</div>""", unsafe_allow_html=True)

# ── Objectives ────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Objectives</div>', unsafe_allow_html=True)
objectives = [
    "Develop a multivariate time-series rainfall prediction model using LSTM networks.",
    "Integrate meteorological parameters including temperature, radiation, wind speed, and historical rainfall.",
    "Design a flood risk classification mechanism based on predicted rainfall intensity.",
    "Evaluate prediction performance using RMSE, MAE, R², and MAPE metrics.",
    "Implement a prototype dashboard that visualises rainfall forecasts and risk levels.",
]
items_html = "".join(
    f'<li style="font-size:0.875rem;color:#334155;margin-bottom:0.5rem;line-height:1.5;">{o}</li>'
    for o in objectives
)
st.markdown(f'<ul style="padding-left:1.25rem;margin:0;">{items_html}</ul>', unsafe_allow_html=True)

# ── Team ──────────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Team — Group 17</div>', unsafe_allow_html=True)
team = [
    ("EG/2022/5364", "Tennekoon T.M.T.A.B."),
    ("EG/2022/5156", "Kumara W.A.P.V."),
    ("EG/2022/5232", "Pandigama Y.C."),
    ("EG/2022/5080", "Imantha K.L.L."),
]
team_cols = st.columns(4)
for col_ui, (reg, name) in zip(team_cols, team):
    with col_ui:
        st.markdown(f"""
        <div style="background:#ffffff;border:1px solid #e2e8f0;border-radius:10px;
                    padding:1rem 1.1rem;box-shadow:0 1px 3px rgba(0,0,0,0.05);">
            <div style="font-size:0.68rem;font-weight:700;text-transform:uppercase;
                        letter-spacing:0.08em;color:#1d4ed8;margin-bottom:0.35rem;">{reg}</div>
            <div style="font-size:0.875rem;font-weight:600;color:#0f172a;line-height:1.3;">{name}</div>
        </div>""", unsafe_allow_html=True)

# ── Dataset ───────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Dataset</div>', unsafe_allow_html=True)
d_col1, d_col2 = st.columns(2)
with d_col1:
    st.markdown("""
    <div class="card card-shadow" style="padding:1.25rem;">
        <div style="font-size:0.75rem;font-weight:700;text-transform:uppercase;
                    letter-spacing:0.08em;color:#64748b;margin-bottom:0.75rem;">Source</div>
        <p style="font-size:0.875rem;color:#334155;margin:0 0 0.5rem;line-height:1.6;">
            <strong>Sri Lanka Weather Data for All Districts</strong><br>
            Kaggle · tharindumadhusanka9<br>
            Daily meteorological observations · 2010 – 2024
        </p>
        <p style="font-size:0.78rem;color:#94a3b8;margin:0;font-family:monospace;word-break:break-all;">
            kaggle.com/datasets/tharindumadhusanka9/<br>sri-lanka-weather-data-for-all-districts
        </p>
    </div>""", unsafe_allow_html=True)
with d_col2:
    st.markdown("""
    <table>
        <thead><tr><th>Property</th><th>Value</th></tr></thead>
        <tbody>
            <tr><td>Districts</td><td>27</td></tr>
            <tr><td>Frequency</td><td>Daily</td></tr>
            <tr><td>Date Range</td><td>2010 – 2024</td></tr>
            <tr><td>Train / Val / Test</td><td>70 % / 15 % / 15 %</td></tr>
            <tr><td>Scaler</td><td>MinMaxScaler (global)</td></tr>
        </tbody>
    </table>""", unsafe_allow_html=True)

# ── Methodology ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Methodology</div>', unsafe_allow_html=True)
steps = [
    ("Data Collection",    "Daily weather data obtained from the Kaggle Sri Lanka dataset and merged with district location metadata."),
    ("Preprocessing",      "Missing values filled by linear interpolation (up to 3-day gaps). Min-Max scaling applied globally across all district training rows."),
    ("Feature Engineering","Cyclical month and day-of-year encodings (sin/cos) added. 27-dimensional one-hot district vectors appended to each timestep."),
    ("Sequence Creation",  "7-day sliding windows extracted for each district. Each sample shape: (7, 38) — 11 features + 27 city one-hot."),
    ("Model Training",     "Stacked LSTM (64 → 32 units) with Dropout (0.2), Dense (16 → 1). Adam optimiser, MSE loss, EarlyStopping and ReduceLROnPlateau callbacks."),
    ("Risk Classification","Predicted rainfall inverse-scaled to mm. Threshold-based classification: Low / Medium / High / Extreme, aligned with Sri Lanka Meteorological Department advisory levels."),
    ("Dashboard",          "Streamlit multi-page app with Altair charts, HTML risk meter, and model performance display."),
]
for i, (title, desc) in enumerate(steps, 1):
    st.markdown(f"""
    <div style="display:flex;gap:1rem;margin-bottom:0.75rem;align-items:flex-start;">
        <div style="min-width:28px;height:28px;border-radius:50%;background:#1d4ed8;
                    color:white;display:flex;align-items:center;justify-content:center;
                    font-size:0.78rem;font-weight:700;flex-shrink:0;margin-top:2px;">{i}</div>
        <div>
            <div style="font-size:0.875rem;font-weight:600;color:#0f172a;margin-bottom:2px;">{title}</div>
            <div style="font-size:0.82rem;color:#475569;line-height:1.55;">{desc}</div>
        </div>
    </div>""", unsafe_allow_html=True)

# ── Risk thresholds ───────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Risk Classification — Threshold Reference</div>', unsafe_allow_html=True)
st.markdown("""
<table>
    <thead><tr><th>Level</th><th>Rainfall</th><th>Advisory</th></tr></thead>
    <tbody>
        <tr><td style="color:#16a34a;font-weight:700;">Low</td><td>&lt; 25 mm</td><td>No immediate heavy rainfall risk detected.</td></tr>
        <tr><td style="color:#b45309;font-weight:700;">Medium</td><td>25 – 74 mm</td><td>Moderate rainfall risk. Stay aware of weather updates.</td></tr>
        <tr><td style="color:#ea580c;font-weight:700;">High</td><td>75 – 124 mm</td><td>Heavy rainfall risk. Prepare for possible localized flooding.</td></tr>
        <tr><td style="color:#dc2626;font-weight:700;">Extreme</td><td>≥ 125 mm</td><td>Severe rainfall risk. Immediate caution is recommended.</td></tr>
    </tbody>
</table>""", unsafe_allow_html=True)

# ── Limitations ───────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Limitations</div>', unsafe_allow_html=True)
st.warning(
    "Predictions depend on the quality and recency of the 7-day input window. "
    "The model was trained on historical daily averages and may not capture sudden, localised convective events. "
    "Humidity and atmospheric pressure were not available in the selected dataset. "
    "**This system is a university demonstration project and must not be used as an official disaster warning.**",
    icon=":material/warning:",
)

# ── References ────────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Key References</div>', unsafe_allow_html=True)
refs = [
    "Hochreiter & Schmidhuber (1997). Long short-term memory. Neural Computation, 9(8), 1735–1780.",
    "Poornima & Pushpalatha (2019). Prediction of rainfall using intensified LSTM. Atmosphere, 10(11), 668.",
    "Manandhar et al. (2019). A data-driven approach for accurate rainfall prediction. arXiv:1907.04816.",
    "Kratzert et al. (2019). Towards learning universal hydrological behaviours via ML. HESS, 23, 5089–5110.",
    "Pedregosa et al. (2011). Scikit-learn: Machine learning in Python. JMLR, 12, 2825–2830.",
    "Abadi et al. (2016). TensorFlow: A system for large-scale machine learning. OSDI.",
]
refs_html = "".join(
    f'<li style="font-size:0.8rem;color:#475569;margin-bottom:0.4rem;line-height:1.55;">{r}</li>'
    for r in refs
)
st.markdown(f'<ol style="padding-left:1.25rem;margin:0;">{refs_html}</ol>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)
st.markdown(
    '<p style="font-size:0.75rem;color:#94a3b8;text-align:center;">'
    'Department of Electrical and Information Engineering · University of Ruhuna · 2025'
    '</p>',
    unsafe_allow_html=True,
)
