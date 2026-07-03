"""Runs the LSTM model and returns a prediction dict."""

import numpy as np

from src.config import FINAL_FEATURE_COLS, TARGET_COL_IDX


def predict_rainfall(
    model,
    input_tensor: np.ndarray,
    scaler,
    feature_cols: list[str] | None = None,
) -> dict:
    """
    Parameters
    ----------
    model        : Loaded Keras model.
    input_tensor : Shape (1, WINDOW_SIZE, n_weather_features + n_cities).
    scaler       : Fitted MinMaxScaler (n_weather_features features).
    feature_cols : Feature column list from metadata.

    Returns
    -------
    dict with keys: rainfall_mm (float), scaled_prediction (float).
    """
    feat_cols   = feature_cols if feature_cols else FINAL_FEATURE_COLS
    n_feat      = len(feat_cols)
    target_idx  = feat_cols.index("precipitation_sum (mm)") if "precipitation_sum (mm)" in feat_cols else TARGET_COL_IDX

    scaled_pred = float(model.predict(input_tensor, verbose=0).flatten()[0])

    # Inverse-transform: rebuild a dummy row with only the target column filled
    dummy = np.zeros((1, n_feat))
    dummy[0, target_idx] = scaled_pred
    rainfall_mm = float(scaler.inverse_transform(dummy)[0, target_idx])
    rainfall_mm = max(0.0, rainfall_mm)   # rainfall cannot be negative

    return {
        "rainfall_mm":       rainfall_mm,
        "scaled_prediction": scaled_pred,
    }
