"""Input validation for manual entries and uploaded CSVs."""

import pandas as pd
import numpy as np

from src.config import WEATHER_FEATURE_COLS, WINDOW_SIZE

# Acceptable value ranges (sanity, not strict physics limits)
_RANGES = {
    "temperature_2m_mean (°C)":         (0,   50),
    "apparent_temperature_mean (°C)":   (-5,  55),
    "precipitation_sum (mm)":           (0,   600),
    "precipitation_hours (h)":          (0,   24),
    "wind_speed_10m_max (km/h)":        (0,   200),
    "wind_gusts_10m_max (km/h)":        (0,   300),
    "shortwave_radiation_sum (MJ/m²)":  (0,   50),
}


def validate_weather_dataframe(df: pd.DataFrame) -> list[str]:
    """
    Returns a list of human-readable error strings.
    Empty list means the DataFrame is valid.
    """
    errors: list[str] = []

    # Check required columns
    missing = [c for c in WEATHER_FEATURE_COLS if c not in df.columns]
    if missing:
        errors.append(f"Missing columns: {', '.join(missing)}")
        return errors   # cannot proceed without columns

    # Must be a 'date' column
    if "date" not in df.columns:
        errors.append("A 'date' column is required (format YYYY-MM-DD).")

    # Row count
    if len(df) != WINDOW_SIZE:
        errors.append(
            f"Exactly {WINDOW_SIZE} rows are required (one per day). Got {len(df)}."
        )

    # Numeric check & range check
    for col in WEATHER_FEATURE_COLS:
        series = pd.to_numeric(df[col], errors="coerce")
        n_null = series.isna().sum()
        if n_null:
            errors.append(f"'{col}' has {n_null} non-numeric or missing value(s).")
            continue
        lo, hi = _RANGES.get(col, (-np.inf, np.inf))
        out_of_range = ((series < lo) | (series > hi)).sum()
        if out_of_range:
            errors.append(
                f"'{col}': {out_of_range} value(s) outside plausible range [{lo}, {hi}]."
            )

    # Date parse
    if "date" in df.columns:
        try:
            pd.to_datetime(df["date"])
        except Exception:
            errors.append("'date' column could not be parsed. Use YYYY-MM-DD format.")

    return errors


def validate_manual_row(row: dict, day_label: str) -> list[str]:
    """Validate a single day's manual input dict."""
    errors: list[str] = []
    for col in WEATHER_FEATURE_COLS:
        val = row.get(col)
        if val is None or str(val).strip() == "":
            errors.append(f"[{day_label}] '{col}' is required.")
            continue
        try:
            fval = float(val)
        except (ValueError, TypeError):
            errors.append(f"[{day_label}] '{col}' must be a number.")
            continue
        lo, hi = _RANGES.get(col, (-np.inf, np.inf))
        if not (lo <= fval <= hi):
            errors.append(
                f"[{day_label}] '{col}' = {fval} is outside plausible range [{lo}, {hi}]."
            )
    return errors
