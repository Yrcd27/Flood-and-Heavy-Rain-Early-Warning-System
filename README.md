# Flood and Heavy Rain Early Warning System

LSTM-based next-day rainfall prediction and flood risk classification across 27 Sri Lankan districts.

**Group 17 · EC6301 Artificial Intelligence · 6th Semester · Department of Electrical and Information Engineering · University of Ruhuna**

---

## What It Does

1. User selects one of **27 Sri Lankan districts**.
2. User provides **7 consecutive days** of weather observations (manual entry or CSV upload).
3. The dashboard feeds those observations into a pre-trained stacked **LSTM model**.
4. The model outputs a **next-day rainfall prediction in mm**.
5. The prediction is classified into one of four **flood risk levels** and displayed with a risk meter, trend charts, and an advisory message.

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| UI framework | Streamlit |
| Deep learning | TensorFlow / Keras (LSTM) |
| Preprocessing | scikit-learn MinMaxScaler |
| Charts | Altair |
| Language | Python 3.9 – 3.11 |

---

## Model Architecture

```
Input  →  (batch, 7 days, 38 features)
           └── 11 weather/cyclical features (scaled) + 27-dim city one-hot
LSTM   →  64 units, return_sequences=True
Dropout → 0.2
LSTM   →  32 units
Dropout → 0.2
Dense  →  16 units, ReLU
Dense  →  1 unit, linear  (predicted rainfall in scaled space)
```

Input features (11 total, fed to scaler):

| # | Feature | Unit |
|---|---------|------|
| 1 | temperature_2m_mean | °C |
| 2 | apparent_temperature_mean | °C |
| 3 | precipitation_sum | mm |
| 4 | precipitation_hours | h |
| 5 | wind_speed_10m_max | km/h |
| 6 | wind_gusts_10m_max | km/h |
| 7 | shortwave_radiation_sum | MJ/m² |
| 8 | month_sin | — |
| 9 | month_cos | — |
| 10 | day_sin | — |
| 11 | day_cos | — |

Features 8–11 are cyclical encodings derived from the `date` column; they are not
entered by the user.

---

## Risk Level Thresholds

> **Note:** These thresholds are recalibrated to match the model's actual output range.
> See `THRESHOLD_NOTE.txt` for full explanation and retraining instructions.

| Level | Predicted rainfall | Advisory |
|-------|--------------------|----------|
| Low | < 8 mm | No significant flood risk. Conditions appear stable. |
| Medium | 8 – 14 mm | Moderate rainfall risk. Monitor local weather updates. |
| High | 15 – 21 mm | Heavy rainfall risk. Prepare for possible flooding. |
| Extreme | ≥ 22 mm | Severe rainfall risk. Immediate precautions recommended. |

---

## Folder Structure

```
Project/
├── app.py                          # Streamlit entry point (navigation shell)
├── requirements.txt
├── README.md
├── THRESHOLD_NOTE.txt              # Why thresholds were recalibrated + retraining guide
├── .gitignore
│
├── pages/
│   ├── home.py                     # Landing page (hero, how-it-works, risk level cards)
│   └── predict.py                  # Forecast page (3-step input → result flow)
│
├── src/
│   ├── __init__.py
│   ├── config.py                   # All paths, feature columns, thresholds, constants
│   ├── model_service.py            # Cached artifact loaders (model, scaler, city map)
│   ├── preprocessing.py            # CSV → cyclical features → scaled tensor (1, 7, 38)
│   ├── predictor.py                # model.predict() + inverse-transform → mm
│   ├── risk_classifier.py          # mm → risk level dict using config thresholds
│   ├── charts.py                   # Altair charts + HTML/CSS risk meter
│   ├── theme.py                    # Global CSS injection
│   ├── validators.py               # Input validation helpers
│   ├── ui.py                       # Shared UI components
│   └── sample_data.py              # Sample CSV generator
│
├── models/
│   ├── lstm_rainfall_model.keras   # Pre-trained LSTM (input shape (7, 38))
│   ├── scaler.pkl                  # Fitted MinMaxScaler (11 features)
│   └── city_to_onehot.pkl          # Dict: cities list, one-hot map, feature cols, window size
│
├── data/
│   ├── sample_input.csv            # Auto-generated CSV upload template
│   └── model_metrics.json          # Evaluated metrics (RMSE, MAE, R², MAPE)
│
├── sample_inputs/
│   ├── high_risk.csv               # 7-day heavy-rain input → High risk prediction
│   └── extreme_risk.csv            # 7-day extreme-rain input → Extreme risk prediction
│
├── docs/
│   ├── AI_Project.ipynb            # Training notebook (data prep, model, evaluation)
│   └── G17.pdf                     # Project report
│
└── tests/
    └── test_risk_classifier.py
```

---

## Setup (Windows PowerShell)

### 1. Create a virtual environment

```powershell
cd "F:\6th Sem Yrcd\Artificial Intelligence\Project"
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

> If you see a script execution error:
> `Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned`

### 2. Install dependencies

```powershell
pip install -r requirements.txt
```

> TensorFlow requires **Python 3.9 – 3.11**. On Python 3.12+, use:
> `py -3.11 -m venv .venv`

### 3. Place model artifacts

Ensure these three files are present in `models/`:

| File | Description |
|------|-------------|
| `lstm_rainfall_model.keras` | Saved Keras model |
| `scaler.pkl` | Fitted MinMaxScaler |
| `city_to_onehot.pkl` | City → one-hot mapping |

### 4. Run the dashboard

```powershell
streamlit run app.py
```

Open `http://localhost:8501` in your browser.

---

## CSV Upload Format

The CSV must have **exactly 7 rows** (one per day, oldest → most recent) with these columns:

| Column | Unit |
|--------|------|
| `date` | YYYY-MM-DD |
| `temperature_2m_mean (°C)` | °C |
| `apparent_temperature_mean (°C)` | °C |
| `precipitation_sum (mm)` | mm |
| `precipitation_hours (h)` | hours |
| `wind_speed_10m_max (km/h)` | km/h |
| `wind_gusts_10m_max (km/h)` | km/h |
| `shortwave_radiation_sum (MJ/m²)` | MJ/m² |

Use the files in `sample_inputs/` as upload templates.

---

## Run Unit Tests

```powershell
python -m pytest tests/
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| `ModuleNotFoundError: tensorflow` | `pip install tensorflow` inside the venv |
| `ModuleNotFoundError: streamlit` | `pip install streamlit` |
| `FileNotFoundError: models/...` | Place all three model files in `models/` |
| TensorFlow not supporting Python 3.12+ | `py -3.11 -m venv .venv` |
| CSV shape error | CSV must have exactly 7 rows and all required columns |
| Permission error on `Activate.ps1` | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |
| All predictions show "Low" risk | See `THRESHOLD_NOTE.txt` — thresholds may need recalibration |

---

## Retraining

To retrain the model and restore the Sri Lanka Met Dept physical thresholds,
see **`THRESHOLD_NOTE.txt`** for step-by-step instructions.

---

## Disclaimer

This is a university demonstration project. Predictions are AI estimates based on
historical weather patterns and must **not** replace official advisories from the
Sri Lanka Meteorological Department.
