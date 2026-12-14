import fitdecode
import pandas as pd

# already write everything in the notebook, just needs to be assembled in a function
WANTED_FIELDS = ['timestamp', 'position_lat', 'position_long',
                 'enhanced_altitude', 'distance', 'enhanced_speed', 'heart_rate']

# here is not path file cause the function shouldn't know about know about my specific file


def load_fit_file(path):
    """ Read a FIT file and return a DataFrame with one row per record"""
    rows = []
    with fitdecode.FitReader(path) as fit:
        for frame in fit:
            if isinstance(frame, fitdecode.FitDataMessage) and frame.name == "record":
                row = {}
                for field in frame.fields:  # Iterate through each field in the record frame
                    if field.name in WANTED_FIELDS:
                        # add the field name and value to the row dictionary
                        row[field.name] = field.value
                rows.append(row)
    df = pd.DataFrame(rows)
    if "position_lat" not in df.columns or "position_long" not in df.columns:
        raise ValueError("This run doesn't have a GPS data.")
    df["lat"] = df["position_lat"] * (180 / 2**31)
    df["long"] = df["position_long"] * (180 / 2**31)
    return df
