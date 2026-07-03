"""Navigation shell — Home + Predict only."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))

import streamlit as st

st.set_page_config(
    page_title="Flood Early Warning System | University of Ruhuna",
    page_icon=":material/water_drop:",
    layout="wide",
    initial_sidebar_state="auto",
)

pg = st.navigation(
    {
        "": [st.Page("pages/home.py",    title="Home",    icon=":material/home:")],
        "Application": [
            st.Page("pages/predict.py",  title="Predict", icon=":material/water_drop:"),
        ],
    },
    position="sidebar",
)
pg.run()
