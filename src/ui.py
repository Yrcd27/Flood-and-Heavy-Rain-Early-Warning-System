"""Runtime UI utilities — deliberately kept in a separate file from theme.py
so that predict.py can import these without depending on the CSS bundle."""

import streamlit as st

RISK_COLOR = {
    "Low":     "#16c784",
    "Medium":  "#f7b731",
    "High":    "#ff6b35",
    "Extreme": "#ff4757",
}
RISK_BG = {
    "Low":     "rgba(22,199,132,0.10)",
    "Medium":  "rgba(247,183,49,0.10)",
    "High":    "rgba(255,107,53,0.10)",
    "Extreme": "rgba(255,71,87,0.10)",
}


def get_is_dark() -> bool:
    try:
        return st.context.theme.get("base", "dark") == "dark"
    except AttributeError:
        pass
    try:
        return (st.get_option("theme.base") or "dark") == "dark"
    except Exception:
        return True
