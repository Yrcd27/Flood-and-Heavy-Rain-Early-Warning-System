"""Maps predicted rainfall (mm) to a labelled risk level."""

from src.config import RISK_THRESHOLDS, RISK_COLORS, RISK_MESSAGES, RISK_ICONS


def classify_risk(rainfall_mm: float) -> dict:
    """
    Returns a dict with keys: level, color, message, icon, rainfall_mm.
    Thresholds follow Sri Lanka Meteorological Department advisory levels.
    """
    rainfall_mm = max(0.0, float(rainfall_mm))

    for level, (lo, hi) in RISK_THRESHOLDS.items():
        if lo <= rainfall_mm < hi:
            return {
                "level":       level,
                "color":       RISK_COLORS[level],
                "message":     RISK_MESSAGES[level],
                "icon":        RISK_ICONS[level],
                "rainfall_mm": rainfall_mm,
            }

    # Fallback (should not be reached)
    return {
        "level":       "Extreme",
        "color":       RISK_COLORS["Extreme"],
        "message":     RISK_MESSAGES["Extreme"],
        "icon":        RISK_ICONS["Extreme"],
        "rainfall_mm": rainfall_mm,
    }
