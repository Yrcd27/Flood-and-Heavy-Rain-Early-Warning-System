"""
Turns raw user input into the exact tensor the LSTM expects.

Pipeline (mirrors notebook exactly):
  1. Accept a DataFrame with 7 rows × WEATHER_FEATURE_COLS columns + a 'date' column.
  2. Compute cyclical date features (month_sin/cos, day_sin/cos).
  3. Scale all 11 features with the saved MinMaxScaler.
  4. Tile the city one-hot vector along the time axis.
  5. Concatenate [scaled_features | city_onehot] → shape (1, 7, 38).
"""

import numpy as np
import pandas as pd

from src.config import (
    FINAL_FEATURE_COLS,
    WEATHER_FEATURE_COLS,
    WINDOW_SIZE,
)


def add_cyclical_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add month/day cyclical sin-cos columns derived from the 'date' column."""
    df = df.copy()
    dates = pd.to_datetime(df["date"])
    df["month_sin"] = np.sin(2 * np.pi * dates.dt.month / 12)
    df["month_cos"] = np.cos(2 * np.pi * dates.dt.month / 12)
    df["day_sin"]   = np.sin(2 * np.pi * dates.dt.dayofyear / 365)
    df["day_cos"]   = np.cos(2 * np.pi * dates.dt.dayofyear / 365)
    return df


def build_input_tensor(
    weather_df: pd.DataFrame,
    city_onehot: np.ndarray,
    scaler,
    feature_cols: list[str] | None = None,
) -> np.ndarray:
    """
    Parameters
    ----------
    weather_df  : DataFrame with columns [date] + WEATHER_FEATURE_COLS, exactly WINDOW_SIZE rows.
    city_onehot : 1-D array of length n_cities (27).
    scaler      : Fitted MinMaxScaler (11 features).
    feature_cols: Ordered feature columns from metadata (used as source of truth).

    Returns
    -------
    np.ndarray of shape (1, WINDOW_SIZE, n_features + n_cities).
    """
    feat_cols = feature_cols if feature_cols else FINAL_FEATURE_COLS

    df = add_cyclical_features(weather_df)

    # Ensure correct column order
    df_feat = df[feat_cols].copy()

    if len(df_feat) != WINDOW_SIZE:
        raise ValueError(
            f"Expected exactly {WINDOW_SIZE} rows of weather data, got {len(df_feat)}."
        )

    scaled = scaler.transform(df_feat.values)  # shape (7, 11)

    city_block = np.tile(city_onehot, (WINDOW_SIZE, 1))          # (7, 27)
    combined   = np.concatenate([scaled, city_block], axis=1)    # (7, 38)

    return combined[np.newaxis, :, :]   # (1, 7, 38)


def dataframe_from_manual_input(rows: list[dict]) -> pd.DataFrame:
    """
    rows: list of dicts, each with keys matching WEATHER_FEATURE_COLS + 'date'.
    Returns a clean DataFrame ready for build_input_tensor().
    """
    df = pd.DataFrame(rows)
    df["date"] = pd.to_datetime(df["date"])
    df = df.sort_values("date").reset_index(drop=True)

    for col in WEATHER_FEATURE_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    return df
