"""Dark-mode-aware Altair charts + pure-CSS risk meter."""

import altair as alt
import pandas as pd

_FONT = "Inter, 'Segoe UI', system-ui, sans-serif"

_RISK_COLORS = {
    "Low":     "#16c784",
    "Medium":  "#f7b731",
    "High":    "#ff6b35",
    "Extreme": "#ff4757",
}

_THRESHOLDS = [
    ("Low",     0,   8,  "#16c784"),
    ("Medium",  8,  15,  "#f7b731"),
    ("High",   15,  22,  "#ff6b35"),
    ("Extreme", 22, 35,  "#ff4757"),
]


def _colors(dark: bool) -> dict:
    if dark:
        return dict(
            text="#dce7f0", muted="#7a9ab5",
            grid="#1a2e4a", domain="#1a2e4a",
            bg="#0d1629", bg2="#13203a",
        )
    return dict(
        text="#0f172a", muted="#64748b",
        grid="#e2e8f0", domain="#e2e8f0",
        bg="#ffffff", bg2="#f8fafc",
    )


def _cfg(chart: alt.Chart, dark: bool) -> alt.Chart:
    c = _colors(dark)
    return (
        chart
        .configure_view(strokeOpacity=0, fill=c["bg"])
        .configure_axis(
            labelFont=_FONT, titleFont=_FONT,
            labelColor=c["muted"], titleColor=c["text"],
            labelFontSize=11, titleFontSize=12,
            gridColor=c["grid"], domainColor=c["domain"],
            tickColor=c["grid"],
        )
        .configure_title(
            font=_FONT, color=c["text"],
            fontSize=13, fontWeight=600, anchor="start",
        )
        .configure_legend(
            labelFont=_FONT, titleFont=_FONT,
            labelColor=c["muted"], titleColor=c["text"],
            labelFontSize=11, titleFontSize=11,
            orient="bottom", padding=8,
            fillColor=c["bg"], strokeColor=c["grid"],
        )
    )


def rainfall_trend(dates: list, values: list, dark: bool = False, height: int = 280) -> alt.Chart:
    c = _colors(dark)
    df = pd.DataFrame({"Date": dates, "Rainfall": values})

    bars = (
        alt.Chart(df)
        .mark_bar(cornerRadiusTopLeft=4, cornerRadiusTopRight=4, color="#0d9488", opacity=0.88)
        .encode(
            x=alt.X("Date:N", sort=None, axis=alt.Axis(labelAngle=0, title="Date")),
            y=alt.Y("Rainfall:Q", axis=alt.Axis(title="Rainfall (mm)"), scale=alt.Scale(domainMin=0)),
            tooltip=[alt.Tooltip("Date:N"), alt.Tooltip("Rainfall:Q", format=".1f", title="Rainfall (mm)")],
        )
    )

    rule_df = pd.DataFrame([
        {"v": 8,  "label": "Medium  8 mm"},
        {"v": 15, "label": "High  15 mm"},
        {"v": 22, "label": "Extreme  22 mm"},
    ])
    rules = (
        alt.Chart(rule_df)
        .mark_rule(strokeDash=[5, 4], strokeWidth=1.5, opacity=0.75)
        .encode(
            y=alt.Y("v:Q"),
            color=alt.Color("label:N", scale=alt.Scale(
                domain=["Medium  8 mm", "High  15 mm", "Extreme  22 mm"],
                range=["#d97706", "#ea580c", "#dc2626"],
            ), title="Threshold"),
        )
    )

    return _cfg((bars + rules).properties(height=height, title="7-Day Input Rainfall Trend"), dark)


def temperature_trend(dates: list, temp: list, apparent: list, dark: bool = False, height: int = 240) -> alt.Chart:
    df = pd.DataFrame({
        "Date":  dates * 2,
        "Temp":  temp + apparent,
        "Series":["Mean Temp (°C)"] * len(dates) + ["Apparent Temp (°C)"] * len(dates),
    })
    chart = (
        alt.Chart(df)
        .mark_line(point=alt.OverlayMarkDef(size=45, filled=True))
        .encode(
            x=alt.X("Date:N", sort=None, axis=alt.Axis(labelAngle=0, title="Date")),
            y=alt.Y("Temp:Q", axis=alt.Axis(title="Temperature (°C)")),
            color=alt.Color("Series:N", scale=alt.Scale(
                domain=["Mean Temp (°C)", "Apparent Temp (°C)"],
                range=["#ef4444", "#f97316"],
            ), title=""),
            strokeDash=alt.condition(
                alt.datum.Series == "Apparent Temp (°C)",
                alt.value([5, 4]), alt.value([0]),
            ),
            tooltip=[alt.Tooltip("Date:N"), alt.Tooltip("Series:N"), alt.Tooltip("Temp:Q", format=".1f")],
        )
        .properties(height=height, title="Temperature Trend")
    )
    return _cfg(chart, dark)


def wind_trend(dates: list, speed: list, gusts: list, dark: bool = False, height: int = 240) -> alt.Chart:
    df = pd.DataFrame({
        "Date":   dates * 2,
        "Speed":  speed + gusts,
        "Series": ["Max Wind (km/h)"] * len(dates) + ["Max Gusts (km/h)"] * len(dates),
    })
    chart = (
        alt.Chart(df)
        .mark_area(opacity=0.22, line={"strokeWidth": 2})
        .encode(
            x=alt.X("Date:N", sort=None, axis=alt.Axis(labelAngle=0, title="Date")),
            y=alt.Y("Speed:Q", axis=alt.Axis(title="Speed (km/h)"), scale=alt.Scale(domainMin=0)),
            color=alt.Color("Series:N", scale=alt.Scale(
                domain=["Max Wind (km/h)", "Max Gusts (km/h)"],
                range=["#6366f1", "#8b5cf6"],
            ), title=""),
            tooltip=[alt.Tooltip("Date:N"), alt.Tooltip("Series:N"), alt.Tooltip("Speed:Q", format=".1f")],
        )
        .properties(height=height, title="Wind Speed Trend")
    )
    return _cfg(chart, dark)


def solar_rain_chart(dates: list, radiation: list, rain_hours: list, dark: bool = False, height: int = 230) -> alt.Chart:
    df = pd.DataFrame({
        "Date":   dates * 2,
        "Value":  radiation + rain_hours,
        "Metric": ["Solar Radiation (MJ/m²)"] * len(dates) + ["Rain Hours (h)"] * len(dates),
    })
    chart = (
        alt.Chart(df)
        .mark_bar(cornerRadiusTopLeft=3, cornerRadiusTopRight=3, opacity=0.82)
        .encode(
            x=alt.X("Date:N", sort=None, axis=alt.Axis(labelAngle=0, title="Date")),
            y=alt.Y("Value:Q", axis=alt.Axis(title="")),
            color=alt.Color("Metric:N", scale=alt.Scale(
                domain=["Solar Radiation (MJ/m²)", "Rain Hours (h)"],
                range=["#f59e0b", "#06b6d4"],
            ), title=""),
            xOffset="Metric:N",
            tooltip=[alt.Tooltip("Date:N"), alt.Tooltip("Metric:N"), alt.Tooltip("Value:Q", format=".1f")],
        )
        .properties(height=height, title="Solar Radiation & Precipitation Hours")
    )
    return _cfg(chart, dark)


# ── HTML risk meter ───────────────────────────────────────────────────────────
def risk_meter_html(rainfall_mm: float, risk_level: str, dark: bool = False) -> str:
    MAX_MM = 35
    val    = min(max(rainfall_mm, 0), MAX_MM)
    pct    = (val / MAX_MM) * 100
    b      = {8: (8 / MAX_MM)*100, 15: (15/MAX_MM)*100, 22: (22/MAX_MM)*100}
    mc     = _RISK_COLORS[risk_level]

    track_bg = "#13203a" if dark else "#f1f5f9"

    zones = [
        (0,       b[8],   "rgba(22,199,132,0.18)"),
        (b[8],    b[15],  "rgba(247,183,49,0.18)"),
        (b[15],   b[22],  "rgba(255,107,53,0.18)"),
        (b[22],   100,    "rgba(255,71,87,0.18)"),
    ]
    zones_html = "".join(
        f'<div style="position:absolute;left:{lo:.2f}%;width:{hi-lo:.2f}%;height:100%;background:{bg};'
        f'{"border-radius:8px 0 0 8px;" if lo==0 else ""}{"border-radius:0 8px 8px 0;" if hi==100 else ""}"></div>'
        for lo, hi, bg in zones
    )

    tick_color  = "#3d5a78" if dark else "#64748b"
    label_color = "#3d5a78" if dark else "#64748b"

    legend = "".join(
        f'<span style="display:inline-flex;align-items:center;gap:5px;">'
        f'<span style="width:9px;height:9px;border-radius:2px;background:{c};opacity:0.55;display:inline-block;"></span>'
        f'<span style="color:{c};font-weight:600;font-size:0.72rem;">{l}</span></span>'
        for l, c in _RISK_COLORS.items()
    )

    return f"""
    <div style="margin:0.75rem 0 0.5rem;">
        <div style="font-size:0.67rem;font-weight:700;text-transform:uppercase;
                    letter-spacing:0.1em;color:{label_color};margin-bottom:0.65rem;">
            Rainfall Risk Meter
        </div>
        <div style="position:relative;height:38px;border-radius:8px;
                    background:{track_bg};overflow:visible;">
            {zones_html}
            <div style="position:absolute;left:calc({pct:.2f}% - 2px);
                        top:-10px;bottom:-10px;width:4px;
                        background:{mc};border-radius:3px;
                        box-shadow:0 0 0 5px {mc}28;z-index:2;"></div>
            <div style="position:absolute;left:calc({pct:.2f}% - 24px);
                        top:-32px;background:{mc};color:#fff;
                        font-size:0.72rem;font-weight:700;
                        padding:3px 8px;border-radius:20px;
                        white-space:nowrap;z-index:3;">
                {rainfall_mm:.1f} mm
            </div>
        </div>
        <div style="position:relative;height:18px;margin-top:6px;
                    font-size:0.67rem;color:{tick_color};">
            <span style="position:absolute;left:0;">0</span>
            <span style="position:absolute;left:{b[8]:.1f}%;transform:translateX(-50%);">8</span>
            <span style="position:absolute;left:{b[15]:.1f}%;transform:translateX(-50%);">15</span>
            <span style="position:absolute;left:{b[22]:.1f}%;transform:translateX(-50%);">22</span>
            <span style="position:absolute;right:0;">35+ mm</span>
        </div>
        <div style="display:flex;gap:1rem;flex-wrap:wrap;margin-top:0.9rem;">
            {legend}
        </div>
    </div>"""
