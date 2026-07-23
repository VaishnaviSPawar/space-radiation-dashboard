import streamlit as st
from datetime import datetime, timezone

from components.layout import (
    load_css,
    show_sidebar,
    show_header
)

# ==========================================================
# PAGE CONFIG
# ==========================================================

st.set_page_config(
    page_title="ISRO Space Radiation Forecasting",
    page_icon="🛰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# LOAD GLOBAL CSS
# ==========================================================

load_css()

# ==========================================================
# SIDEBAR
# ==========================================================

show_sidebar()

# ==========================================================
# HEADER
# ==========================================================

show_header(
    "🛰 ISRO Space Radiation Forecasting System",
    "Artificial Intelligence Powered Space Weather Decision Support System"
)

# ==========================================================
# STATUS BAR
# ==========================================================

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.metric(
        "NOAA",
        "Connected"
    )

with c2:
    st.metric(
        "GOES",
        "Online"
    )

with c3:
    st.metric(
        "ML Model",
        "Ready"
    )

with c4:
    st.metric(
        "UTC",
        datetime.now(timezone.utc).strftime("%H:%M:%S")
    )

st.divider()

# ==========================================================
# HOME PAGE
# ==========================================================

st.header("Mission Overview")

st.markdown("""

This dashboard provides

- 🌍 Real-Time NOAA Solar Wind Monitoring
- ☀ Solar Wind Plasma & IMF Monitoring
- 🛰 GOES Electron Flux Monitoring
- ☢ GOES Proton Flux Monitoring
- 🤖 AI Based Radiation Forecasting
- ⚠ Radiation Threat Assessment
- 🧠 Explainable AI
- 🛰 Satellite Safety Recommendations

""")

st.info(
    "⬅ Select **Live Space Weather** from the sidebar to begin monitoring."
)

st.divider()

st.caption(
    "ISRO Hackathon 2026 | AI Powered Space Radiation Forecasting System"
)