import requests
import pandas as pd


# ---------------------------------------
# NOAA Real-Time Solar Wind Plasma
# ---------------------------------------

PLASMA_URL = "https://services.swpc.noaa.gov/products/solar-wind/plasma-2-hour.json"

MAG_URL = "https://services.swpc.noaa.gov/products/solar-wind/mag-2-hour.json"


# ---------------------------------------
# Download Plasma Data
# ---------------------------------------

def load_plasma():

    try:

        data = requests.get(
            PLASMA_URL,
            timeout=10
        ).json()

        df = pd.DataFrame(
            data[1:],
            columns=data[0]
        )

        df.columns = [
            c.lower().replace(" ", "_")
            for c in df.columns
        ]

        return df

    except Exception as e:

        print(e)

        return None


# ---------------------------------------
# Download Magnetic Field Data
# ---------------------------------------

def load_magnetic():

    try:

        data = requests.get(
            MAG_URL,
            timeout=10
        ).json()

        df = pd.DataFrame(
            data[1:],
            columns=data[0]
        )

        df.columns = [
            c.lower().replace(" ", "_")
            for c in df.columns
        ]

        return df

    except Exception as e:

        print(e)

        return None


# ---------------------------------------
# Latest Values
# ---------------------------------------

def get_latest_space_weather():

    df = get_history()

    if df is None:
        return None

    latest = df.iloc[-1]

    return {

        "time": latest["time_tag"],

        "speed": float(latest["speed"]),

        "density": float(latest["density"]),

        "temperature": float(latest["temperature"]),

        "bz": float(latest["bz_gsm"]),

        "bt": float(latest["bt"])

    }
# ---------------------------------------
# Complete Data
# ---------------------------------------

def get_history():

    plasma = load_plasma()
    mag = load_magnetic()

    if plasma is None or mag is None:
        return None

    plasma["time_tag"] = pd.to_datetime(plasma["time_tag"])
    mag["time_tag"] = pd.to_datetime(mag["time_tag"])

    plasma = plasma.sort_values("time_tag")
    mag = mag.sort_values("time_tag")

    merged = pd.merge_asof(
        plasma,
        mag[
            [
                "time_tag",
                "bz_gsm",
                "bt"
            ]
        ],
        on="time_tag",
        direction="nearest",
        tolerance=pd.Timedelta("2min")
    )

    return merged