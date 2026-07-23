import streamlit as st

from services.solarwind_live import (
    get_latest_space_weather,
    get_history
)

from services.electron_live import (
    get_latest_electron,
    get_electron_history
)

from services.goes_live import (
    get_latest_goes,
    get_goes_history
)

from services.threat import calculate_rti

from services.recommendations import (
    get_recommendation
)

from components.cards import (
    show_live_cards
)

from components.charts import (
    solar_wind_chart,
    density_chart,
    bz_chart,
    bt_chart,
    electron_chart,
    proton_chart
)

from components.gauges import (
    radiation_gauge,
    threat_level
)


# ==========================================================
# PAGE
# ==========================================================

from components.layout import (
    load_css,
    show_sidebar,
    show_header
)

load_css()

show_sidebar()

show_header(

    "🛰 Live Space Weather",

    "NOAA GOES • NOAA Solar Wind • Real-Time Monitoring"

)

st.divider()


# ==========================================================
# LOAD DATA
# ==========================================================

with st.spinner("Connecting to NOAA..."):

    solar_latest = get_latest_space_weather()

    solar_history = get_history()

    electron_latest = get_latest_electron()

    electron_history = get_electron_history()

    proton_latest = get_latest_goes()

    proton_history = get_goes_history()


# ==========================================================
# CHECK CONNECTION
# ==========================================================

if (

    solar_latest is None

    or electron_latest is None

    or proton_latest is None

):

    st.error("Unable to connect to NOAA.")

    st.stop()


# ==========================================================
# TOP CARDS
# ==========================================================

show_live_cards(

    solar_latest,

    electron_latest,

    proton_latest

)

st.divider()


# ==========================================================
# THREAT INDEX
# ==========================================================

score = calculate_rti(

    solar_latest["speed"],

    solar_latest["density"],

    solar_latest["bz"],

    electron_latest["flux"]

)

status = threat_level(score)

recommendation = get_recommendation(score)


left, right = st.columns([1,2])


with left:

    st.plotly_chart(

        radiation_gauge(score),

        use_container_width=True

    )


with right:

    st.subheader("Radiation Threat Assessment")

    st.metric(

        "Current Threat",

        status

    )

    st.info(recommendation)

    st.write("")

    st.write("### Latest NOAA Observation")

    st.write(

        f"Solar Wind : **{solar_latest['time']}**"

    )

    st.write(

        f"Electron Flux : **{electron_latest['time']}**"

    )

    st.write(

        f"Proton Flux : **{proton_latest['time']}**"

    )


st.divider()


# ==========================================================
# LIVE CHARTS
# ==========================================================

tabs = st.tabs(

    [

        "Solar Wind",

        "Electron Flux",

        "Proton Flux",

        "Magnetic Field"

    ]

)


# ==========================================================
# TAB 1
# ==========================================================

with tabs[0]:

    st.subheader("Solar Wind Speed")

    st.plotly_chart(

        solar_wind_chart(

            solar_history

        ),

        use_container_width=True

    )

    st.subheader("Plasma Density")

    st.plotly_chart(

        density_chart(

            solar_history

        ),

        use_container_width=True

    )


# ==========================================================
# TAB 2
# ==========================================================

with tabs[1]:

    st.subheader("GOES Electron Flux")

    st.plotly_chart(

        electron_chart(

            electron_history

        ),

        use_container_width=True

    )


# ==========================================================
# TAB 3
# ==========================================================

with tabs[2]:

    st.subheader("GOES Proton Flux")

    st.plotly_chart(

        proton_chart(

            proton_history

        ),

        use_container_width=True

    )


# ==========================================================
# TAB 4
# ==========================================================

with tabs[3]:

    st.subheader("IMF Bz")

    st.plotly_chart(

        bz_chart(

            solar_history

        ),

        use_container_width=True

    )

    st.subheader("IMF Bt")

    st.plotly_chart(

        bt_chart(

            solar_history

        ),

        use_container_width=True

    )


st.divider()

st.success("✅ Live NOAA Space Weather Connected")