"""Unit tests for the risk classifier."""

import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from src.risk_classifier import classify_risk


def test_low_risk():
    result = classify_risk(0.0)
    assert result["level"] == "Low"

    result = classify_risk(10.0)
    assert result["level"] == "Low"

    result = classify_risk(24.9)
    assert result["level"] == "Low"


def test_medium_risk():
    result = classify_risk(25.0)
    assert result["level"] == "Medium"

    result = classify_risk(50.0)
    assert result["level"] == "Medium"

    result = classify_risk(74.9)
    assert result["level"] == "Medium"


def test_high_risk():
    result = classify_risk(75.0)
    assert result["level"] == "High"

    result = classify_risk(100.0)
    assert result["level"] == "High"

    result = classify_risk(124.9)
    assert result["level"] == "High"


def test_extreme_risk():
    result = classify_risk(125.0)
    assert result["level"] == "Extreme"

    result = classify_risk(200.0)
    assert result["level"] == "Extreme"


def test_negative_clipped():
    """Negative rainfall should be clipped to 0 (Low risk)."""
    result = classify_risk(-5.0)
    assert result["level"] == "Low"
    assert result["rainfall_mm"] == 0.0


def test_result_keys():
    result = classify_risk(30.0)
    for key in ("level", "color", "message", "icon", "rainfall_mm"):
        assert key in result, f"Missing key: {key}"


if __name__ == "__main__":
    test_low_risk()
    test_medium_risk()
    test_high_risk()
    test_extreme_risk()
    test_negative_clipped()
    test_result_keys()
    print("All tests passed.")
