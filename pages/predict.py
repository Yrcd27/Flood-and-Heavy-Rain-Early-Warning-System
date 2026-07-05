"""Predict page — sequential inline steps, dark command-centre theme."""

import sys, datetime
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pandas as pd
import streamlit as st

from src.theme import inject_css
from src.ui import get_is_dark, RISK_COLOR, RISK_BG
from src.model_service import load_model, load_scaler, load_city_metadata, get_cities, get_city_onehot, get_feature_cols
from src.preprocessing import build_input_tensor, dataframe_from_manual_input
from src.predictor import predict_rainfall
from src.risk_classifier import classify_risk
from src.validators import validate_weather_dataframe
from src.sample_data import write_sample_csv
from src.charts import rainfall_trend, temperature_trend, wind_trend, solar_rain_chart, risk_meter_html
from src.config import WEATHER_FEATURE_COLS

inject_css()
dark = get_is_dark()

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
</style>
""", unsafe_allow_html=True)

if st.button("Home", icon=":material/arrow_back:", key="back_home"):
    st.switch_page("pages/home.py")

try:
    model  = load_model()
    scaler = load_scaler()
    meta   = load_city_metadata()
except FileNotFoundError as e:
    st.error(f"Missing model artifact: {e}", icon=":material/error:")
    st.stop()
except Exception as e:
    st.error(f"Failed to load model: {e}", icon=":material/error:")
    st.stop()

cities       = get_cities(meta)
feature_cols = get_feature_cols(meta)

today  = datetime.date.today()
dates  = [today - datetime.timedelta(days=6 - i) for i in range(7)]
day_labels = [f"Day {i}" for i in range(1, 8)]


def reset_forecast_state():
    for key in ["last_result", "last_risk", "last_df", "last_city", "last_dates"]:
        st.session_state.pop(key, None)
    for i in range(7):
        for j in range(len(WEATHER_FEATURE_COLS)):
            st.session_state.pop(f"r{i}_{j}", None)
    st.session_state["input_method"] = "Upload CSV"
    st.session_state["csv_uploader_reset"] = st.session_state.get("csv_uploader_reset", 0) + 1

# ── Page header ───────────────────────────────────────────────────────────────
st.markdown("""
<div style="margin-bottom:2rem;">
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.62rem;font-weight:700;
                text-transform:uppercase;letter-spacing:0.15em;color:#3d5a78;margin-bottom:0.4rem;">
        Flood Early Warning System
    </div>
    <div style="font-family:'Space Grotesk',sans-serif;font-size:1.6rem;font-weight:700;
                color:#dce7f0;letter-spacing:-0.03em;line-height:1.15;">
        Rainfall Forecast
    </div>
    <div style="font-size:0.85rem;color:#7a9ab5;margin-top:0.3rem;line-height:1.6;">
        Complete the three steps below to generate a next-day rainfall prediction.
    </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# STEP 01 — DISTRICT
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="step-header">
    <div class="step-num">01</div>
    <div class="step-label">Select district</div>
</div>""", unsafe_allow_html=True)

col_d, _ = st.columns([2, 3])
with col_d:
    selected_city = st.selectbox(
        "District",
        options=cities,
        index=cities.index("Colombo") if "Colombo" in cities else 0,
        label_visibility="collapsed",
    )

st.markdown(f"""
<div style="font-family:'JetBrains Mono',monospace;font-size:0.67rem;color:#3d5a78;
            margin:0.3rem 0 2rem;line-height:1.5;">
    {len(cities)} districts available
</div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# STEP 02 — INPUT METHOD
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="step-header">
    <div class="step-num">02</div>
    <div class="step-label">Input method</div>
</div>""", unsafe_allow_html=True)

if "input_method" not in st.session_state:
    st.session_state["input_method"] = "Upload CSV"

m1, m2, _pad = st.columns([2, 2, 3])

def _method_card(container, label, subtitle, svg_path, btn_key):
    sel    = st.session_state["input_method"] == label
    border = "#14b8a6" if sel else "#1a2e4a"
    bg     = "rgba(20,184,166,0.07)" if sel else "#0d1629"
    lc     = "#14b8a6" if sel else "#dce7f0"
    with container:
        st.markdown(f"""
<div style="background:{bg};border:1.5px solid {border};border-radius:10px;
            padding:1.1rem 1.25rem;margin-bottom:0.5rem;">
    <svg width="18" height="18" fill="none" stroke="{lc}" stroke-width="1.8"
         stroke-linecap="round" stroke-linejoin="round" viewBox="0 0 24 24"
         style="margin-bottom:0.5rem;display:block;">
        <path d="{svg_path}"/>
    </svg>
    <div style="font-family:'Space Grotesk',sans-serif;font-size:0.875rem;font-weight:700;
                color:{lc};margin-bottom:0.2rem;">{label}</div>
    <div style="font-size:0.76rem;color:#7a9ab5;">{subtitle}</div>
</div>""", unsafe_allow_html=True)
        lbl = "Selected" if sel else "Select"
        if st.button(lbl, key=btn_key, use_container_width=True,
                     type="primary" if sel else "secondary"):
            st.session_state["input_method"] = label
            st.rerun()

_method_card(m1, "Manual Entry", "Fill in the tabbed day-by-day form",
    "M16.862 4.487l1.687-1.688a1.875 1.875 0 1 1 2.652 2.652L10.582 16.07a4.5 4.5 0 0 1-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 0 1 1.13-1.897l8.932-8.931Z",
    "btn_manual")
_method_card(m2, "Upload CSV", "Upload a 7-row CSV file",
    "M3 16.5v2.25A2.25 2.25 0 0 0 5.25 21h13.5A2.25 2.25 0 0 0 21 18.75V16.5m-13.5-9L12 3m0 0 4.5 4.5M12 3v13.5",
    "btn_csv")

st.markdown("<div style='height:2rem'></div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# STEP 03 — DATA ENTRY
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="step-header">
    <div class="step-num">03</div>
    <div class="step-label">Enter 7-day observations</div>
</div>""", unsafe_allow_html=True)

COL_LABELS = {
    "temperature_2m_mean (°C)":        "Mean Temperature (°C)",
    "apparent_temperature_mean (°C)":  "Apparent Temperature (°C)",
    "precipitation_sum (mm)":          "Precipitation (mm)",
    "precipitation_hours (h)":         "Precipitation Hours (h)",
    "wind_speed_10m_max (km/h)":       "Max Wind Speed (km/h)",
    "wind_gusts_10m_max (km/h)":       "Max Wind Gusts (km/h)",
    "shortwave_radiation_sum (MJ/m²)": "Shortwave Radiation (MJ/m²)",
}

weather_df: pd.DataFrame | None = None
input_method = st.session_state.get("input_method", "Upload CSV")

if input_method == "Manual Entry":
    tabs = st.tabs(day_labels)
    rows = []
    for i, (tab, date) in enumerate(zip(tabs, dates)):
        with tab:
            row = {"date": str(date)}
            ca, cb = st.columns(2)
            for j, col_name in enumerate(WEATHER_FEATURE_COLS):
                target = ca if j % 2 == 0 else cb
                with target:
                    row[col_name] = st.number_input(
                        COL_LABELS.get(col_name, col_name),
                        value=None,
                        step=0.1, format="%.2f",
                        placeholder="Enter value",
                        key=f"r{i}_{j}",
                    )
            rows.append(row)
    has_any_manual_value = any(
        row.get(col_name) is not None
        for row in rows
        for col_name in WEATHER_FEATURE_COLS
    )
    if has_any_manual_value:
        weather_df = dataframe_from_manual_input(rows)

else:
    sp = write_sample_csv()
    dl_col, _ = st.columns([2, 5])
    with dl_col:
        with open(sp, "rb") as f:
            st.download_button("Download CSV template", data=f,
                               file_name="sample_input.csv", mime="text/csv",
                               use_container_width=True, icon=":material/download:")
    st.markdown("""
<div style="font-size:0.8rem;color:#7a9ab5;line-height:1.65;margin:0.75rem 0;">
    Upload a CSV with exactly <strong style="color:#dce7f0;">7 rows</strong>, oldest first.
    Required: <code style="font-family:'JetBrains Mono',monospace;color:#14b8a6;font-size:0.75rem;">date</code>
    column plus all 7 weather feature columns.
</div>""", unsafe_allow_html=True)
    uploader_key = f"csv_file_{st.session_state.get('csv_uploader_reset', 0)}"
    uploaded = st.file_uploader("CSV file", type=["csv"], label_visibility="collapsed", key=uploader_key)
    if uploaded:
        try:
            weather_df = pd.read_csv(uploaded)
            st.success(f"Loaded {uploaded.name} — {len(weather_df)} rows", icon=":material/check_circle:")
        except Exception as e:
            st.error(f"Could not parse file: {e}", icon=":material/error:")

if weather_df is not None:
    with st.expander("Preview input data"):
        preview = weather_df.copy()
        if "date" in preview.columns:
            preview["date"] = pd.to_datetime(preview["date"]).dt.strftime("%Y-%m-%d")
        st.dataframe(preview, use_container_width=True, hide_index=True)

# ─────────────────────────────────────────────────────────────────────────────
# GENERATE FORECAST
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
st.markdown('<hr style="border-color:#1a2e4a;margin:0 0 1.25rem;">', unsafe_allow_html=True)

if st.button("Generate forecast", type="primary", use_container_width=True, icon=":material/bolt:"):
    if weather_df is None:
        st.error("No data — complete Step 3 first.", icon=":material/error:")
    else:
        errors = validate_weather_dataframe(weather_df)
        if errors:
            for e in errors:
                st.error(e, icon=":material/error:")
        else:
            with st.spinner("Generating forecast…"):
                try:
                    onehot = get_city_onehot(meta, selected_city)
                    tensor = build_input_tensor(weather_df, onehot, scaler, feature_cols)
                    result = predict_rainfall(model, tensor, scaler, feature_cols)
                    risk   = classify_risk(result["rainfall_mm"])
                    st.session_state.update({
                        "last_result": result,
                        "last_risk":   risk,
                        "last_df":     weather_df.copy(),
                        "last_city":   selected_city,
                        "last_dates":  [f"Day {i}" for i in range(1, len(weather_df) + 1)],
                    })
                except Exception as e:
                    st.error("Something went wrong while generating the forecast. Please check your input data and try again.", icon=":material/error:")

# ─────────────────────────────────────────────────────────────────────────────
# RESULTS
# ─────────────────────────────────────────────────────────────────────────────
if "last_result" not in st.session_state:
    st.markdown("""
<div style="margin-top:2rem;background:#0d1629;border:1px dashed #1a2e4a;border-radius:12px;
            padding:3rem;text-align:center;">
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.65rem;font-weight:700;
                text-transform:uppercase;letter-spacing:0.15em;color:#3d5a78;margin-bottom:0.75rem;">
        No forecast yet
    </div>
    <div style="font-size:0.9rem;color:#4e6a85;line-height:1.6;">
        Complete the steps above and click <strong style="color:#7a9ab5;">Generate forecast</strong>.
    </div>
</div>""", unsafe_allow_html=True)
else:
    res     = st.session_state["last_result"]
    risk    = st.session_state["last_risk"]
    rdf     = st.session_state["last_df"]
    rcity   = st.session_state["last_city"]
    rdates  = st.session_state["last_dates"]
    rain_mm = res["rainfall_mm"]
    level   = risk["level"]
    color   = RISK_COLOR[level]
    bg      = RISK_BG[level]

    st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)
    st.markdown(f"""
<div style="font-family:'JetBrains Mono',monospace;font-size:0.62rem;font-weight:700;
            text-transform:uppercase;letter-spacing:0.15em;color:#3d5a78;margin-bottom:0.75rem;">
    Results
</div>
<div style="background:{bg};border:1px solid {color}30;border-left:4px solid {color};
            border-radius:12px;padding:1.75rem 2rem;margin-bottom:1.5rem;">
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.62rem;font-weight:700;
                text-transform:uppercase;letter-spacing:0.15em;color:{color};opacity:0.7;
                margin-bottom:0.35rem;">
        Flood risk assessment &nbsp;&middot;&nbsp; {rcity}
    </div>
    <div style="font-family:'Space Grotesk',sans-serif;font-size:1.6rem;font-weight:800;
                color:{color};letter-spacing:-0.03em;margin-bottom:0.5rem;line-height:1.1;">
        {level} Risk
    </div>
    <div style="font-size:0.9rem;color:#7a9ab5;line-height:1.65;">{risk['message']}</div>
    <div style="font-family:'JetBrains Mono',monospace;font-size:0.62rem;color:#3d5a78;
                margin-top:0.9rem;padding-top:0.75rem;border-top:1px solid {color}20;line-height:1.5;">
        AI estimate only. Refer to the Sri Lanka Meteorological Department for official warnings.
    </div>
</div>""", unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)
    for col, val, unit, lbl, mono in [
        (m1, f"{rain_mm:.1f}", "mm / day",      "Predicted Rainfall", True),
        (m2, level,            "classification", "Risk Level",         False),
        (m3, rcity,            "7-day window",   "District",           False),
    ]:
        with col:
            vc = color if lbl == "Risk Level" else "#dce7f0"
            vs = "1.7rem" if mono else "1.3rem"
            ff = "'JetBrains Mono',monospace" if mono else "'Space Grotesk',sans-serif"
            st.markdown(f"""
<div class="metric-chip">
    <div class="mc-lbl">{lbl}</div>
    <div style="font-family:{ff};font-size:{vs};font-weight:700;color:{vc};
                letter-spacing:-0.02em;line-height:1.1;margin:0.4rem 0 0.25rem;">{val}</div>
    <div class="mc-unit">{unit}</div>
</div>""", unsafe_allow_html=True)

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    st.markdown(risk_meter_html(rain_mm, level, dark=True), unsafe_allow_html=True)
    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

    rain_vals = rdf["precipitation_sum (mm)"].tolist()
    st.altair_chart(rainfall_trend(rdates, rain_vals, dark=True, height=280), use_container_width=True)

    ch1, ch2 = st.columns(2)
    with ch1:
        st.altair_chart(temperature_trend(
            rdates,
            rdf["temperature_2m_mean (°C)"].tolist(),
            rdf["apparent_temperature_mean (°C)"].tolist(),
            dark=True, height=240,
        ), use_container_width=True)
    with ch2:
        st.altair_chart(wind_trend(
            rdates,
            rdf["wind_speed_10m_max (km/h)"].tolist(),
            rdf["wind_gusts_10m_max (km/h)"].tolist(),
            dark=True, height=240,
        ), use_container_width=True)

    st.altair_chart(solar_rain_chart(
        rdates,
        rdf["shortwave_radiation_sum (MJ/m²)"].tolist(),
        rdf["precipitation_hours (h)"].tolist(),
        dark=True, height=220,
    ), use_container_width=True)

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    if st.button("New forecast", icon=":material/refresh:"):
        reset_forecast_state()
        st.rerun()
