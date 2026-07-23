import requests
import pandas as pd

# ==========================================================
# NOAA GOES Proton Flux
# ==========================================================

GOES_URL = (
    "https://services.swpc.noaa.gov/json/goes/primary/integral-protons-3-day.json"
)

# ----------------------------------------------------------
# Download GOES Data
# ----------------------------------------------------------

def get_goes_dataframe():

    try:

        response = requests.get(GOES_URL, timeout=15)
        response.raise_for_status()

        data = response.json()

        df = pd.DataFrame(data)

        return df

    except Exception as e:

        print("GOES Download Error :", e)

        return pd.DataFrame()


# ----------------------------------------------------------
# Latest proton Flux
# ----------------------------------------------------------

def get_latest_goes():

    df = get_goes_dataframe()

    if df.empty:

        return None

    latest = df.iloc[-1]

    result = {

        "time": latest["time_tag"],

        "proton_flux": float(latest["flux"]),

        "energy": latest["energy"],

        "satellite": latest["satellite"]

    }

    return result


# ----------------------------------------------------------
# History
# ----------------------------------------------------------

def get_goes_history():

    df = get_goes_dataframe()

    if df.empty:
        return pd.DataFrame()

    # Convert time
    df["time_tag"] = pd.to_datetime(df["time_tag"])

    # Rename NOAA column
    df.rename(
        columns={
            "flux": "proton_flux"
        },
        inplace=True
    )

    return df


# ----------------------------------------------------------
# Testing
# ----------------------------------------------------------

if __name__ == "__main__":

    print(get_latest_goes())