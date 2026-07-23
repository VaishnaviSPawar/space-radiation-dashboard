import requests
import pandas as pd

# -------------------------------------------------------
# NOAA GOES Electron Flux
# -------------------------------------------------------

URL = "https://services.swpc.noaa.gov/json/goes/primary/integral-electrons-1-day.json"


def load_electron_data():

    response = requests.get(URL, timeout=15)
    response.raise_for_status()

    data = response.json()

    df = pd.DataFrame(data)

    df["time_tag"] = pd.to_datetime(df["time_tag"])

    return df


# -------------------------------------------------------
# Latest Values
# -------------------------------------------------------

def get_latest_electron():

    df = load_electron_data()

    latest = df.iloc[-1]

    return {

        "time": latest["time_tag"],

        "flux": float(latest["flux"]),

        "energy": latest["energy"],

        "satellite": latest["satellite"]

    }


# -------------------------------------------------------
# History
# -------------------------------------------------------

def get_electron_history():

    return load_electron_data()


# -------------------------------------------------------

if __name__ == "__main__":

    print(get_latest_electron())