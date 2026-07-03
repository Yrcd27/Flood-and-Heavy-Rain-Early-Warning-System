"""Design system — dark command-centre aesthetic, teal primary."""

import streamlit as st
from src.ui import RISK_COLOR, RISK_BG, get_is_dark  # re-export for backwards compat

__all__ = ["inject_css", "get_is_dark", "RISK_COLOR", "RISK_BG"]


_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500;700&display=swap');

/* ── Tokens ─────────────────────────────────────────────────────── */
:root {
    --bg:          #080d1a;
    --panel:       #0d1629;
    --raised:      #13203a;
    --border:      #1a2e4a;
    --border-hi:   #1e3a5a;
    --text:        #dce7f0;
    --mid:         #7a9ab5;
    --dim:         #3d5a78;
    --teal:        #14b8a6;
    --teal-dk:     #0d9488;
    --teal-glow:   rgba(20,184,166,0.15);
    --teal-ring:   rgba(20,184,166,0.25);
    --font-display:'Space Grotesk', sans-serif;
    --font-body:   'Inter', sans-serif;
    --font-mono:   'JetBrains Mono', monospace;
}

/* ── Reset ───────────────────────────────────────────────────────── */
html, body, [class*="css"], button, input, select, textarea {
    font-family: var(--font-body) !important;
}
#MainMenu, footer, header { visibility: hidden; }

/* ── App shell ───────────────────────────────────────────────────── */
[data-testid="stAppViewContainer"],
[data-testid="stMain"] { background: var(--bg) !important; }
.main .block-container {
    background: var(--bg);
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1080px;
}

/* ── Typography ─────────────────────────────────────────────────── */
h1,h2,h3,h4,h5,h6 {
    font-family: var(--font-display) !important;
    color: var(--text) !important;
    letter-spacing: -0.02em !important;
}
p, li { color: var(--mid); }

/* ── Sidebar ────────────────────────────────────────────────────── */
[data-testid="stSidebar"] {
    background: #060b16 !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--mid) !important; }
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 { color: var(--text) !important; }

[data-testid="stSidebarNavItems"] a {
    border-radius: 6px !important;
    margin: 2px 4px !important;
    padding: 0.45rem 0.75rem !important;
    transition: background 0.15s !important;
}
[data-testid="stSidebarNavItems"] a span { color: var(--mid) !important; font-size: 0.85rem !important; }
[data-testid="stSidebarNavItems"] a:hover span { color: var(--text) !important; }
[data-testid="stSidebarNavItems"] a[aria-selected="true"] {
    background: var(--teal-glow) !important;
    border-left: 2px solid var(--teal) !important;
}
[data-testid="stSidebarNavItems"] a[aria-selected="true"] span { color: var(--teal) !important; }

/* ── Buttons ────────────────────────────────────────────────────── */
[data-testid="stButton"] > button {
    border-radius: 8px !important;
    font-family: var(--font-body) !important;
    font-weight: 600 !important;
    font-size: 0.875rem !important;
    transition: all 0.15s ease !important;
    height: 42px !important;
}

/* Primary — shell (kind attr = older Streamlit; stBaseButton-primary = newer) */
[data-testid="stButton"] > button[kind="primary"],
[data-testid="stBaseButton-primary"] {
    background: var(--teal) !important;
    border: none !important;
    color: #000000 !important;
}
/* Primary — force black on every text descendant */
[data-testid="stButton"] > button[kind="primary"] *,
[data-testid="stBaseButton-primary"] *,
[data-testid="stButton"] > button[kind="primary"] p,
[data-testid="stBaseButton-primary"] p,
[data-testid="stButton"] > button[kind="primary"] span,
[data-testid="stBaseButton-primary"] span,
[data-testid="stButton"] > button[kind="primary"] div,
[data-testid="stBaseButton-primary"] div {
    color: #000000 !important;
    background: transparent !important;
}
/* Primary hover */
[data-testid="stButton"] > button[kind="primary"]:hover,
[data-testid="stBaseButton-primary"]:hover {
    background: var(--teal-dk) !important;
    box-shadow: 0 0 20px var(--teal-ring) !important;
    transform: translateY(-1px) !important;
}
[data-testid="stButton"] > button[kind="primary"]:hover *,
[data-testid="stBaseButton-primary"]:hover * {
    color: #000000 !important;
}

/* Secondary */
[data-testid="stButton"] > button:not([kind="primary"]),
[data-testid="stBaseButton-secondary"] {
    background: var(--raised) !important;
    border: 1px solid var(--border-hi) !important;
    color: var(--text) !important;
}
[data-testid="stButton"] > button:not([kind="primary"]) *,
[data-testid="stBaseButton-secondary"] * {
    color: var(--text) !important;
    background: transparent !important;
}
[data-testid="stButton"] > button:not([kind="primary"]):hover,
[data-testid="stBaseButton-secondary"]:hover {
    border-color: var(--teal) !important;
    background: var(--teal-glow) !important;
}
[data-testid="stButton"] > button:not([kind="primary"]):hover *,
[data-testid="stBaseButton-secondary"]:hover * {
    color: var(--teal) !important;
}

[data-testid="stDownloadButton"] > button {
    border-radius: 8px !important;
    font-weight: 600 !important;
    background: var(--raised) !important;
    border: 1px solid var(--border-hi) !important;
    color: var(--text) !important;
    height: 42px !important;
}

/* ── Inputs ──────────────────────────────────────────────────────── */
[data-testid="stSelectbox"] label,
[data-testid="stNumberInput"] label,
[data-testid="stFileUploader"] label,
[data-testid="stTextInput"] label {
    font-weight: 600 !important;
    font-size: 0.8rem !important;
    color: var(--mid) !important;
    text-transform: uppercase !important;
    letter-spacing: 0.07em !important;
}
[data-testid="stSelectbox"] > div > div {
    background: var(--panel) !important;
    border-color: var(--border-hi) !important;
    color: var(--text) !important;
    border-radius: 8px !important;
}
[data-testid="stSelectbox"] > div > div:focus-within {
    border-color: var(--teal) !important;
    box-shadow: 0 0 0 3px var(--teal-glow) !important;
}
[data-testid="stNumberInput"] > div {
    background: var(--panel) !important;
    border-color: var(--border-hi) !important;
    border-radius: 8px !important;
}
[data-testid="stNumberInput"] input {
    color: var(--text) !important;
    background: transparent !important;
    font-family: var(--font-mono) !important;
}

/* ── Tabs ────────────────────────────────────────────────────────── */
[data-testid="stTabs"] [data-baseweb="tab-list"] {
    background: var(--panel) !important;
    border-radius: 8px !important;
    padding: 3px !important;
    gap: 2px !important;
    border: 1px solid var(--border) !important;
}
[data-testid="stTabs"] [data-baseweb="tab"] {
    font-size: 0.78rem !important;
    font-weight: 500 !important;
    color: var(--mid) !important;
    border-radius: 6px !important;
    padding: 0.3rem 0.65rem !important;
    font-family: var(--font-body) !important;
}
[data-testid="stTabs"] [aria-selected="true"] {
    background: var(--raised) !important;
    color: var(--teal) !important;
    font-weight: 700 !important;
}
[data-testid="stTabs"] [data-baseweb="tab-border"] { display: none !important; }

/* ── Alerts ──────────────────────────────────────────────────────── */
[data-testid="stAlert"] {
    border-radius: 8px !important;
    background: var(--panel) !important;
    border-color: var(--border-hi) !important;
}
[data-testid="stAlert"] p { color: var(--text) !important; }

/* ── Expander ────────────────────────────────────────────────────── */
[data-testid="stExpander"] {
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    background: var(--panel) !important;
}
[data-testid="stExpander"] summary { color: var(--text) !important; font-weight: 600 !important; }

/* ── Dataframe ───────────────────────────────────────────────────── */
[data-testid="stDataFrame"] { background: var(--panel) !important; border-radius: 8px !important; }

/* ── Divider ─────────────────────────────────────────────────────── */
hr { border-color: var(--border) !important; margin: 0.25rem 0 !important; }

/* ── File uploader ───────────────────────────────────────────────── */
[data-testid="stFileUploader"] section {
    background: var(--panel) !important;
    border: 2px dashed var(--border-hi) !important;
    border-radius: 10px !important;
}
[data-testid="stFileUploader"] section:hover {
    border-color: var(--teal) !important;
}

/* ══ Custom classes ══════════════════════════════════════════════ */

.pg-title {
    font-family: var(--font-display);
    font-size: 1.6rem;
    font-weight: 700;
    color: var(--text);
    letter-spacing: -0.03em;
    margin: 0 0 0.2rem;
}
.pg-sub {
    font-size: 0.85rem;
    color: var(--mid);
    margin: 0 0 1.75rem;
    line-height: 1.6;
}

.eyebrow {
    font-family: var(--font-mono);
    font-size: 0.65rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    color: var(--dim);
    margin-bottom: 0.5rem;
}

.step-header {
    display: flex;
    align-items: center;
    gap: 0.85rem;
    margin-bottom: 1rem;
    padding-top: 0.25rem;
}
.step-num {
    font-family: var(--font-mono);
    font-size: 0.7rem;
    font-weight: 700;
    color: var(--teal);
    background: var(--teal-glow);
    border: 1px solid var(--teal-ring);
    border-radius: 6px;
    padding: 0.25rem 0.55rem;
    letter-spacing: 0.05em;
    flex-shrink: 0;
}
.step-label {
    font-family: var(--font-display);
    font-size: 1rem;
    font-weight: 700;
    color: var(--text);
    letter-spacing: -0.02em;
}

.panel {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.4rem 1.6rem;
}

.risk-banner {
    border-radius: 12px;
    padding: 1.6rem 2rem;
    margin: 0.75rem 0 1.5rem;
    border-left: 4px solid;
}
.rb-eyebrow {
    font-family: var(--font-mono);
    font-size: 0.62rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.15em;
    opacity: 0.65;
    margin-bottom: 0.35rem;
}
.rb-level {
    font-family: var(--font-display);
    font-size: 1.5rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    margin-bottom: 0.45rem;
    line-height: 1.1;
}
.rb-msg { font-size: 0.875rem; color: var(--mid); line-height: 1.6; }
.rb-disclaimer {
    font-family: var(--font-mono);
    font-size: 0.65rem;
    color: var(--dim);
    margin-top: 0.85rem;
    padding-top: 0.75rem;
    border-top: 1px solid rgba(255,255,255,0.05);
    line-height: 1.5;
}

.metric-chip {
    background: var(--panel);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1.1rem 1.3rem;
    text-align: center;
}
.mc-lbl {
    font-family: var(--font-mono);
    font-size: 0.6rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--dim);
    margin-bottom: 0.5rem;
}
.mc-val {
    font-family: var(--font-mono);
    font-size: 1.55rem;
    font-weight: 700;
    color: var(--text);
    letter-spacing: -0.02em;
    line-height: 1;
}
.mc-unit {
    font-size: 0.7rem;
    color: var(--mid);
    margin-top: 0.25rem;
}
</style>
"""


def inject_css():
    st.markdown(_CSS, unsafe_allow_html=True)
