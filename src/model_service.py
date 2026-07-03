"""Loads and caches all model artifacts."""

import pickle
import streamlit as st

from src.config import MODEL_PATH, SCALER_PATH, CITY_ONEHOT_PATH


@st.cache_resource(show_spinner="Loading LSTM model…")
def load_model():
    """Returns the compiled Keras model (cached across reruns)."""
    import tensorflow as tf  # deferred so Streamlit can start without TF loaded

    if not MODEL_PATH.exists():
        raise FileNotFoundError(
            f"Model file not found: {MODEL_PATH}\n"
            "Place lstm_rainfall_model.keras inside the models/ folder."
        )
    return tf.keras.models.load_model(str(MODEL_PATH))


@st.cache_resource(show_spinner="Loading scaler…")
def load_scaler():
    """Returns the fitted MinMaxScaler (cached across reruns)."""
    if not SCALER_PATH.exists():
        raise FileNotFoundError(
            f"Scaler file not found: {SCALER_PATH}\n"
            "Place scaler.pkl inside the models/ folder."
        )
    with open(SCALER_PATH, "rb") as f:
        return pickle.load(f)


@st.cache_resource(show_spinner="Loading city metadata…")
def load_city_metadata():
    """Returns the full metadata dict from city_to_onehot.pkl."""
    if not CITY_ONEHOT_PATH.exists():
        raise FileNotFoundError(
            f"Metadata file not found: {CITY_ONEHOT_PATH}\n"
            "Place city_to_onehot.pkl inside the models/ folder."
        )
    with open(CITY_ONEHOT_PATH, "rb") as f:
        return pickle.load(f)


def get_cities(meta: dict) -> list[str]:
    return meta["cities"]


def get_city_onehot(meta: dict, city: str):
    return meta["city_to_onehot"][city]


def get_window_size(meta: dict) -> int:
    return int(meta.get("WINDOW_SIZE", 7))


def get_feature_cols(meta: dict) -> list[str]:
    return meta.get("final_feature_cols", [])


def model_input_shape(model) -> tuple:
    return model.input_shape   # (None, window_size, n_features)
