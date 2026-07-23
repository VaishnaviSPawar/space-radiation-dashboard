import streamlit as st


# ==========================================================
# Small Metric Card
# ==========================================================

def metric_card(title, value, unit=""):

    if value is None:
        value = "--"

    try:
        value = round(float(value), 2)
    except:
        pass

    st.metric(
        label=title,
        value=f"{value} {unit}"
    )


# ==========================================================
# Live Dashboard Cards
# ==========================================================

def show_live_cards(solar, electron, proton):

    st.subheader("Live Space Weather Parameters")

    row1 = st.columns(3)

    with row1[0]:
        metric_card(
            "Solar Wind Speed",
            solar["speed"],
            "km/s"
        )

    with row1[1]:
        metric_card(
            "Electron Flux",
            electron["flux"],
            electron["energy"]
        )

    with row1[2]:
        metric_card(
            "Proton Flux",
            proton["proton_flux"],
            proton["energy"]
        )

    st.write("")

    row2 = st.columns(3)

    with row2[0]:
        metric_card(
            "Plasma Density",
            solar["density"],
            "cm⁻³"
        )

    with row2[1]:
        metric_card(
            "IMF Bz",
            solar["bz"],
            "nT"
        )

    with row2[2]:
        metric_card(
            "IMF Bt",
            solar["bt"],
            "nT"
        )