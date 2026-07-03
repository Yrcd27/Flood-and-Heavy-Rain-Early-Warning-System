"""Generates a realistic sample input CSV for Colombo in June."""

import pandas as pd
import numpy as np
from pathlib import Path

from src.config import WEATHER_FEATURE_COLS, WINDOW_SIZE, SAMPLE_CSV_PATH


# Realistic defaults for Colombo in the south-west monsoon (June)
_SAMPLE_ROWS = [
    {
        "date": "2024-06-01",
        "temperature_2m_mean (°C)":        28.4,
        "apparent_temperature_mean (°C)":  32.1,
        "precipitation_sum (mm)":           8.2,
        "precipitation_hours (h)":          3.0,
        "wind_speed_10m_max (km/h)":       22.5,
        "wind_gusts_10m_max (km/h)":       35.0,
        "shortwave_radiation_sum (MJ/m²)": 12.4,
    },
    {
        "date": "2024-06-02",
        "temperature_2m_mean (°C)":        27.9,
        "apparent_temperature_mean (°C)":  31.6,
        "precipitation_sum (mm)":          15.3,
        "precipitation_hours (h)":          5.0,
        "wind_speed_10m_max (km/h)":       24.0,
        "wind_gusts_10m_max (km/h)":       38.5,
        "shortwave_radiation_sum (MJ/m²)": 10.8,
    },
    {
        "date": "2024-06-03",
        "temperature_2m_mean (°C)":        27.5,
        "apparent_temperature_mean (°C)":  31.0,
        "precipitation_sum (mm)":          32.0,
        "precipitation_hours (h)":          8.0,
        "wind_speed_10m_max (km/h)":       28.0,
        "wind_gusts_10m_max (km/h)":       44.0,
        "shortwave_radiation_sum (MJ/m²)":  8.5,
    },
    {
        "date": "2024-06-04",
        "temperature_2m_mean (°C)":        27.1,
        "apparent_temperature_mean (°C)":  30.5,
        "precipitation_sum (mm)":          45.6,
        "precipitation_hours (h)":         10.0,
        "wind_speed_10m_max (km/h)":       30.0,
        "wind_gusts_10m_max (km/h)":       48.0,
        "shortwave_radiation_sum (MJ/m²)":  7.2,
    },
    {
        "date": "2024-06-05",
        "temperature_2m_mean (°C)":        26.8,
        "apparent_temperature_mean (°C)":  30.0,
        "precipitation_sum (mm)":          58.2,
        "precipitation_hours (h)":         12.0,
        "wind_speed_10m_max (km/h)":       33.0,
        "wind_gusts_10m_max (km/h)":       52.0,
        "shortwave_radiation_sum (MJ/m²)":  6.0,
    },
    {
        "date": "2024-06-06",
        "temperature_2m_mean (°C)":        26.5,
        "apparent_temperature_mean (°C)":  29.8,
        "precipitation_sum (mm)":          70.1,
        "precipitation_hours (h)":         14.0,
        "wind_speed_10m_max (km/h)":       35.0,
        "wind_gusts_10m_max (km/h)":       56.0,
        "shortwave_radiation_sum (MJ/m²)":  5.5,
    },
    {
        "date": "2024-06-07",
        "temperature_2m_mean (°C)":        26.2,
        "apparent_temperature_mean (°C)":  29.5,
        "precipitation_sum (mm)":          82.4,
        "precipitation_hours (h)":         15.0,
        "wind_speed_10m_max (km/h)":       36.0,
        "wind_gusts_10m_max (km/h)":       58.0,
        "shortwave_radiation_sum (MJ/m²)":  5.0,
    },
]


def get_sample_dataframe() -> pd.DataFrame:
    return pd.DataFrame(_SAMPLE_ROWS)


def write_sample_csv() -> Path:
    """Write sample_input.csv to the data/ folder and return the path."""
    SAMPLE_CSV_PATH.parent.mkdir(parents=True, exist_ok=True)
    df = get_sample_dataframe()
    df.to_csv(SAMPLE_CSV_PATH, index=False)
    return SAMPLE_CSV_PATH


if __name__ == "__main__":
    path = write_sample_csv()
    print(f"Sample CSV written to: {path}")
