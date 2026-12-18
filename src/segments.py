import pandas as pd

# default settings
SEGMENT_LENGTH_M = 200  # length of each segment in meters
PACE_BINS = [0, 0.90, 1.00, 1.10, float("inf")]  # pace bins for categorization
PACE_LABELS = ["very fast", "fast", "steady", "easy"]  # labels for pace bins
PACE_COLORS = {"very fast": "purple", "fast": "pink",
               "steady": "orange", "easy": "gold"}  # colors for pace categories


def add_segments(df, segment_length=SEGMENT_LENGTH_M):
    """Add a 'segment' column: which piece of the run each point belongs to."""
    df = df.copy()  # create a copy of the DataFrame to avoid modifying the original
    df["segment"] = (df["distance"] // segment_length).astype(int)
    return df
