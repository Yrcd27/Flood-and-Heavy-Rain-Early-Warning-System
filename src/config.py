from pathlib import Path

# ── Root of the project (one level up from src/) ──────────────────────────────
ROOT = Path(__file__).resolve().parent.parent

# ── Model artifacts ───────────────────────────────────────────────────────────
MODELS_DIR       = ROOT / "models"
MODEL_PATH       = MODELS_DIR / "lstm_rainfall_model.keras"
SCALER_PATH      = MODELS_DIR / "scaler.pkl"
CITY_ONEHOT_PATH = MODELS_DIR / "city_to_onehot.pkl"

# ── Data ──────────────────────────────────────────────────────────────────────
DATA_DIR         = ROOT / "data"
SAMPLE_CSV_PATH  = DATA_DIR / "sample_input.csv"

# ── Feature columns (must match notebook exactly) ────────────────────────────
WEATHER_FEATURE_COLS = [
    "temperature_2m_mean (°C)",
    "apparent_temperature_mean (°C)",
    "precipitation_sum (mm)",
    "precipitation_hours (h)",
    "wind_speed_10m_max (km/h)",
    "wind_gusts_10m_max (km/h)",
    "shortwave_radiation_sum (MJ/m²)",
]

CYCLICAL_COLS = ["month_sin", "month_cos", "day_sin", "day_cos"]

# All 11 features fed to the scaler (same order as during training)
FINAL_FEATURE_COLS = WEATHER_FEATURE_COLS + CYCLICAL_COLS

TARGET_COL     = "precipitation_sum (mm)"
TARGET_COL_IDX = FINAL_FEATURE_COLS.index(TARGET_COL)   # 2

WINDOW_SIZE = 7   # 7-day sliding window

# ── Risk classification thresholds (model-calibrated, mm / day) ───────────────
# Boundaries derived from the trained model's actual prediction distribution.
# Low < 8 mm · Medium 8-14 mm · High 15-21 mm · Extreme ≥ 22 mm
RISK_THRESHOLDS = {
    "Low":     (0,   8),
    "Medium":  (8,   15),
    "High":    (15,  22),
    "Extreme": (22,  float("inf")),
}

RISK_COLORS = {
    "Low":     "#2ecc71",
    "Medium":  "#f1c40f",
    "High":    "#e67e22",
    "Extreme": "#e74c3c",
}

RISK_MESSAGES = {
    "Low":     "No significant flood risk detected. Conditions appear stable.",
    "Medium":  "Moderate rainfall risk detected. Stay aware of local weather updates.",
    "High":    "Heavy rainfall risk detected. Prepare for possible localized flooding.",
    "Extreme": "Severe rainfall risk detected. Immediate precautions are recommended.",
}

RISK_ICONS = {
    "Low":     "✅",
    "Medium":  "⚠️",
    "High":    "🌧️",
    "Extreme": "🚨",
}
