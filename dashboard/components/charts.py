import plotly.graph_objects as go


# ==========================================================
# Common Plot Style
# ==========================================================

def apply_layout(fig, title, ylabel):

    fig.update_layout(

        title=title,

        template="plotly_dark",

        height=380,

        paper_bgcolor="#0E1117",

        plot_bgcolor="#0E1117",

        hovermode="x unified",

        margin=dict(
            l=20,
            r=20,
            t=50,
            b=20
        ),

        xaxis_title="Time",

        yaxis_title=ylabel,

        font=dict(size=14)

    )

    return fig


# ==========================================================
# Solar Wind Speed
# ==========================================================

def solar_wind_chart(df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=df["time_tag"],

            y=df["speed"],

            mode="lines",

            name="Speed",

            line=dict(
                color="cyan",
                width=3
            )

        )

    )

    return apply_layout(
        fig,
        "Solar Wind Speed",
        "km/s"
    )


# ==========================================================
# Plasma Density
# ==========================================================

def density_chart(df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=df["time_tag"],

            y=df["density"],

            mode="lines",

            name="Density",

            line=dict(
                color="lime",
                width=3
            )

        )

    )

    return apply_layout(
        fig,
        "Plasma Density",
        "Particles/cm³"
    )


# ==========================================================
# IMF Bz
# ==========================================================

def bz_chart(df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=df["time_tag"],

            y=df["bz_gsm"],

            mode="lines",

            name="Bz",

            line=dict(
                color="orange",
                width=3
            )

        )

    )

    fig.add_hline(
        y=0,
        line_dash="dash",
        line_color="red"
    )

    return apply_layout(
        fig,
        "Interplanetary Magnetic Field Bz",
        "nT"
    )


# ==========================================================
# IMF Bt
# ==========================================================

def bt_chart(df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=df["time_tag"],

            y=df["bt"],

            mode="lines",

            name="Bt",

            line=dict(
                color="yellow",
                width=3
            )

        )

    )

    return apply_layout(
        fig,
        "Interplanetary Magnetic Field Bt",
        "nT"
    )


# ==========================================================
# Electron Flux
# ==========================================================

def electron_chart(df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=df["time_tag"],

            y=df["flux"],

            mode="lines",

            name="Electron Flux",

            line=dict(
                color="magenta",
                width=3
            )

        )

    )

    return apply_layout(
        fig,
        "GOES Electron Flux",
        "Flux"
    )


# ==========================================================
# Proton Flux
# ==========================================================

def proton_chart(df):

    fig = go.Figure()

    fig.add_trace(

        go.Scatter(

            x=df["time_tag"],

            y=df["proton_flux"],

            mode="lines",

            name="Proton Flux",

            line=dict(
                color="red",
                width=3
            )

        )

    )

    return apply_layout(
        fig,
        "GOES Proton Flux",
        "Flux"
    )