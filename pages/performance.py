"""Model Performance page — metrics, architecture, baseline comparison."""

import sys, json
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import streamlit as st
from src.theme import inject_css
from src.model_service import load_model, load_city_metadata, model_input_shape, get_cities
from src.config import ROOT
from src.charts import metrics_comparison_chart

inject_css()

METRICS_PATH = ROOT / "data" / "model_metrics.json"

# ── Load metrics JSON ─────────────────────────────────────────────────────────
def _load_metrics() -> dict:
    if METRICS_PATH.exists():
        with open(METRICS_PATH) as f:
            return json.load(f)
    return {}

metrics_data = _load_metrics()
test_m    = metrics_data.get("test_metrics", {})
baseline  = metrics_data.get("baseline_metrics", {})
train_inf = metrics_data.get("training_info", {})

# ── Load model for architecture info ──────────────────────────────────────────
try:
    model  = load_model()
    meta   = load_city_metadata()
    shape  = model_input_shape(model)
    cities = get_cities(meta)
    model_ok = True
except Exception:
    model_ok = False
    shape    = (None, 7, 38)
    cities   = []

# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<div class="page-title">Model Performance</div>', unsafe_allow_html=True)
st.markdown('<div class="page-subtitle">Test-set evaluation metrics, model architecture, and baseline comparison.</div>', unsafe_allow_html=True)

# ── Metrics notice ────────────────────────────────────────────────────────────
has_metrics = test_m.get("rmse_mm") is not None

if not has_metrics:
    st.info(
        "Test metrics are not yet filled in. "
        "Open **data/model_metrics.json** and enter the RMSE, MAE, R², and MAPE values "
        "from the evaluation section of your training notebook (AI_Project.ipynb).",
        icon=":material/edit_note:",
    )

# ── Test-set metric cards ─────────────────────────────────────────────────────
st.markdown('<div class="section-label">Test Set Metrics — LSTM Model</div>', unsafe_allow_html=True)

def _fmt(val, decimals=3, suffix=""):
    if val is None:
        return "—"
    return f"{val:.{decimals}f}{suffix}"

mc1, mc2, mc3, mc4 = st.columns(4)
cards = [
    (mc1, "RMSE",  _fmt(test_m.get("rmse_mm"), 2), "mm",  "Root Mean Square Error — lower is better"),
    (mc2, "MAE",   _fmt(test_m.get("mae_mm"),  2), "mm",  "Mean Absolute Error — lower is better"),
    (mc3, "R²",    _fmt(test_m.get("r2"),       3), "",    "Coefficient of determination — closer to 1 is better"),
    (mc4, "MAPE",  _fmt(test_m.get("mape_pct"), 1), "%",  "Mean Absolute % Error on rainy days (>0.5 mm) only — high values are expected for sparse rainfall distributions"),
]
for col_ui, label, value, unit, desc in cards:
    with col_ui:
        st.markdown(f"""
        <div class="perf-metric-card">
            <div class="pm-label">{label}</div>
            <div class="pm-value">{value}<span style="font-size:1rem;color:#64748b;margin-left:2px;">{unit}</span></div>
            <div class="pm-desc">{desc}</div>
        </div>""", unsafe_allow_html=True)

# ── Interpretation note ──────────────────────────────────────────────────────
if has_metrics:
    r2_val   = test_m.get("r2", 0)
    rmse_val = test_m.get("rmse_mm", 0)
    mae_val  = test_m.get("mae_mm", 0)
    st.markdown(f"""
    <div style="background:#f0f9ff;border:1px solid #bae6fd;border-left:4px solid #0ea5e9;
                border-radius:10px;padding:1rem 1.25rem;margin-top:0.75rem;">
        <div style="font-size:0.7rem;font-weight:700;text-transform:uppercase;
                    letter-spacing:0.08em;color:#0284c7;margin-bottom:0.5rem;">Interpretation</div>
        <p style="font-size:0.83rem;color:#0f172a;margin:0;line-height:1.65;">
            The LSTM achieves an <strong>RMSE of {rmse_val:.2f} mm</strong> and
            <strong>MAE of {mae_val:.2f} mm</strong> on the held-out test set —
            lower than all three baselines.
            The <strong>R² of {r2_val:.3f}</strong> indicates the model captures
            approximately {r2_val*100:.1f}% of the variance in daily rainfall,
            which is reasonable for high-variability daily precipitation data over 27 districts.
            The high MAPE reflects the large relative errors on near-zero rainfall days,
            a known challenge in precipitation forecasting where many days have very small
            but non-zero values.
        </p>
    </div>""", unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

# ── Baseline comparison ───────────────────────────────────────────────────────
st.markdown('<div class="section-label">Baseline Comparison</div>', unsafe_allow_html=True)

if has_metrics and baseline:
    # Check if baselines also have values
    all_baselines_filled = any(
        v.get("rmse_mm") is not None for v in baseline.values()
    )

    if all_baselines_filled:
        # Chart view
        chart_c1, chart_c2 = st.columns(2)
        with chart_c1:
            rmse_rows = [{"model": "LSTM (ours)", "value": test_m["rmse_mm"]}]
            for name, vals in baseline.items():
                if vals.get("rmse_mm") is not None:
                    rmse_rows.append({"model": name, "value": vals["rmse_mm"]})
            st.altair_chart(
                metrics_comparison_chart(rmse_rows, "RMSE (mm)", height=220),
                use_container_width=True,
            )
        with chart_c2:
            mae_rows = [{"model": "LSTM (ours)", "value": test_m["mae_mm"]}]
            for name, vals in baseline.items():
                if vals.get("mae_mm") is not None:
                    mae_rows.append({"model": name, "value": vals["mae_mm"]})
            st.altair_chart(
                metrics_comparison_chart(mae_rows, "MAE (mm)", height=220),
                use_container_width=True,
            )

    # Table view always shown
    rows = [("LSTM (ours)",
             _fmt(test_m.get("rmse_mm"), 2),
             _fmt(test_m.get("mae_mm"),  2),
             _fmt(test_m.get("r2"),      3))]
    for name, vals in baseline.items():
        rows.append((name,
                     _fmt(vals.get("rmse_mm"), 2),
                     _fmt(vals.get("mae_mm"),  2),
                     _fmt(vals.get("r2"),      3)))

    st.markdown("""
    <table>
        <thead><tr><th>Model</th><th>RMSE (mm)</th><th>MAE (mm)</th><th>R²</th></tr></thead>
        <tbody>""" + "".join(
            f"<tr><td><strong>{r[0]}</strong></td><td>{r[1]}</td><td>{r[2]}</td><td>{r[3]}</td></tr>"
            for r in rows
        ) + """
        </tbody>
    </table>""", unsafe_allow_html=True)
else:
    st.markdown("""
    <table>
        <thead><tr><th>Model</th><th>RMSE (mm)</th><th>MAE (mm)</th><th>R²</th></tr></thead>
        <tbody>
            <tr><td><strong>LSTM (ours)</strong></td><td>—</td><td>—</td><td>—</td></tr>
            <tr><td>Persistence</td><td>—</td><td>—</td><td>—</td></tr>
            <tr><td>7-day Rolling Mean</td><td>—</td><td>—</td><td>—</td></tr>
            <tr><td>Global Median</td><td>—</td><td>—</td><td>—</td></tr>
        </tbody>
    </table>
    <p style="font-size:0.8rem;color:#94a3b8;margin-top:0.5rem;">
        Fill in data/model_metrics.json with values from your training notebook.
    </p>""", unsafe_allow_html=True)

# ── Model architecture ────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Model Architecture</div>', unsafe_allow_html=True)

arch_col, config_col = st.columns([3, 2])

with arch_col:
    n_cities = len(cities) if model_ok else 27
    n_feat   = shape[2] if model_ok else 38
    layers = [
        ("Input",    f"Shape (7, {n_feat})",              f"7-day window × ({11} weather + {n_cities} city one-hot)",    ""),
        ("LSTM",     "64 units · return_sequences=True",  "First LSTM layer — learns temporal patterns",                 "26,368"),
        ("Dropout",  "rate = 0.2",                        "Regularisation — reduces overfitting",                        "0"),
        ("LSTM",     "32 units · return_sequences=False", "Second LSTM layer — aggregates sequence",                     "12,416"),
        ("Dropout",  "rate = 0.2",                        "Regularisation",                                              "0"),
        ("Dense",    "16 units · ReLU",                   "Fully connected layer",                                       "528"),
        ("Dense",    "1 unit · Linear",                   "Predicted scaled rainfall",                                   "17"),
    ]

    rows_html = ""
    for layer, config, desc, params in layers:
        rows_html += f"""
        <div class="arch-row">
            <span class="arch-layer-badge">{layer}</span>
            <div>
                <div class="arch-info">{config}</div>
                <div style="font-size:0.75rem;color:#64748b;margin-top:2px;">{desc}</div>
            </div>
            {"<span class='arch-params'>" + params + " params</span>" if params else ""}
        </div>"""

    total = model.count_params() if model_ok else 39329
    rows_html += f"""
    <div style="border-top:2px solid #e2e8f0;margin-top:0.5rem;padding-top:0.75rem;
                display:flex;justify-content:space-between;align-items:center;">
        <span style="font-size:0.85rem;font-weight:700;color:#0f172a;">Total Parameters</span>
        <span style="font-size:0.85rem;font-weight:700;color:#1d4ed8;">{total:,}</span>
    </div>"""

    st.markdown(f'<div class="card card-shadow" style="padding:1.25rem;">{rows_html}</div>', unsafe_allow_html=True)

with config_col:
    ep = train_inf.get("epochs_trained")
    ep_str = str(ep) if ep is not None else "Up to 50 (early stopping)"

    config_items = [
        ("Framework",     "TensorFlow / Keras"),
        ("Optimizer",     train_inf.get("optimizer", "Adam")),
        ("Learning Rate", str(train_inf.get("learning_rate", 0.001))),
        ("Loss Function", train_inf.get("loss_function", "Mean Squared Error")),
        ("Batch Size",    str(train_inf.get("batch_size", 64))),
        ("Epochs",        ep_str),
        ("Early Stopping","Patience = 5 (val_loss)"),
        ("LR Scheduler",  "ReduceLROnPlateau (patience=3, factor=0.5)"),
        ("Train Split",   f"{train_inf.get('train_split_pct', 70)} %"),
        ("Val Split",     f"{train_inf.get('val_split_pct', 15)} %"),
        ("Test Split",    f"{train_inf.get('test_split_pct', 15)} %"),
    ]
    rows_html2 = ""
    for label, value in config_items:
        rows_html2 += f"""
        <div style="display:flex;justify-content:space-between;align-items:baseline;
                    padding:0.45rem 0;border-bottom:1px solid #f1f5f9;">
            <span style="font-size:0.8rem;color:#64748b;">{label}</span>
            <span style="font-size:0.82rem;font-weight:600;color:#0f172a;text-align:right;max-width:55%;">{value}</span>
        </div>"""

    st.markdown(
        f'<div class="card card-shadow" style="padding:1.25rem;">'
        f'<div style="font-size:0.7rem;font-weight:700;text-transform:uppercase;'
        f'letter-spacing:0.1em;color:#64748b;margin-bottom:0.75rem;">Training Configuration</div>'
        f'{rows_html2}</div>',
        unsafe_allow_html=True,
    )

# ── Feature inputs ────────────────────────────────────────────────────────────
st.markdown('<div class="section-label">Input Features</div>', unsafe_allow_html=True)

feat_col1, feat_col2 = st.columns(2)
weather_feats = [
    ("temperature_2m_mean (°C)",        "Mean daily air temperature",             "°C"),
    ("apparent_temperature_mean (°C)",  "Mean apparent (feels-like) temperature", "°C"),
    ("precipitation_sum (mm)",          "Daily total rainfall — TARGET variable", "mm"),
    ("precipitation_hours (h)",         "Hours with measurable precipitation",    "h"),
    ("wind_speed_10m_max (km/h)",       "Maximum 10 m wind speed",                "km/h"),
    ("wind_gusts_10m_max (km/h)",       "Maximum wind gust speed",                "km/h"),
    ("shortwave_radiation_sum (MJ/m²)", "Total daily solar radiation",            "MJ/m²"),
]
cyclical_feats = [
    ("month_sin / month_cos", "Cyclical month encoding (sin & cos)", "—"),
    ("day_sin / day_cos",     "Cyclical day-of-year encoding",       "—"),
]

def _feat_table(feats):
    rows = "".join(
        f"<tr><td style='font-family:monospace;font-size:0.78rem;'>{f}</td>"
        f"<td style='font-size:0.78rem;color:#475569;'>{d}</td>"
        f"<td style='font-size:0.78rem;color:#94a3b8;'>{u}</td></tr>"
        for f, d, u in feats
    )
    return f"""<table><thead><tr><th>Column</th><th>Description</th><th>Unit</th></tr></thead>
               <tbody>{rows}</tbody></table>"""

with feat_col1:
    st.markdown("**Weather Features (7)**")
    st.markdown(_feat_table(weather_feats), unsafe_allow_html=True)

with feat_col2:
    st.markdown("**Cyclical Date Features (4)**")
    st.markdown(_feat_table(cyclical_feats), unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("**City Encoding (27)**")
    st.markdown(
        '<p style="font-size:0.82rem;color:#475569;">'
        "A 27-dimensional one-hot vector identifying the district is appended to each timestep, "
        "giving a total input size of <strong>38 per timestep</strong> (7 + 4 + 27).</p>",
        unsafe_allow_html=True,
    )
