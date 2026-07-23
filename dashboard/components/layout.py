import streamlit as st
from pathlib import Path


def load_css():

    css = Path(__file__).parent.parent / "assets" / "style.css"

    if css.exists():
        with open(css, encoding="utf-8") as f:
            st.markdown(
                f"<style>{f.read()}</style>",
                unsafe_allow_html=True
            )


def show_sidebar():

    with st.sidebar:

        st.image(
            "https://upload.wikimedia.org/wikipedia/commons/b/bd/Indian_Space_Research_Organisation_Logo.svg",
            width=120
        )

        st.markdown("## ISRO")

        st.caption("Space Radiation Forecasting")

        st.divider()

        st.success("🟢 Dashboard Running")

        st.info("NOAA Live Connected")

        st.divider()

        st.caption("Version 2.0")

        st.caption("ISRO Hackathon 2026")


def show_header(title, subtitle):

    st.title(title)

    st.caption(subtitle)

    st.divider()