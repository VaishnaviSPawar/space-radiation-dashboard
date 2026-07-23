import plotly.graph_objects as go


# ==========================================================
# Radiation Threat Gauge
# ==========================================================

def radiation_gauge(score):

    fig = go.Figure(
        go.Indicator(

            mode="gauge+number",

            value=score,

            number={
                "suffix": "%",
                "font": {
                    "size": 42,
                    "color": "white"
                }
            },

            title={
                "text": "<b>Radiation Threat Index</b>",
                "font": {
                    "size": 22
                }
            },

            gauge={

                "axis": {
                    "range": [0, 100],
                    "tickwidth": 2,
                    "tickcolor": "white"
                },

                "bar": {
                    "color": "#00E5FF",
                    "thickness": 0.35
                },

                "bgcolor": "#0E1117",

                "borderwidth": 2,

                "bordercolor": "white",

                "steps": [

                    {
                        "range": [0, 25],
                        "color": "#00C853"
                    },

                    {
                        "range": [25, 50],
                        "color": "#FFD600"
                    },

                    {
                        "range": [50, 75],
                        "color": "#FF9800"
                    },

                    {
                        "range": [75, 100],
                        "color": "#D50000"
                    }

                ],

                "threshold": {

                    "line": {
                        "color": "white",
                        "width": 5
                    },

                    "thickness": 0.8,

                    "value": score

                }

            }

        )
    )

    fig.update_layout(

        height=360,

        margin=dict(
            l=20,
            r=20,
            t=70,
            b=20
        ),

        paper_bgcolor="#0E1117",

        font=dict(
            color="white",
            size=14
        )

    )

    return fig


# ==========================================================
# Threat Level
# ==========================================================

def threat_level(score):

    if score < 25:

        return "🟢 SAFE"

    elif score < 50:

        return "🟡 WATCH"

    elif score < 75:

        return "🟠 DANGER"

    else:

        return "🔴 CRITICAL"