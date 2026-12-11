"""
Jack K
This program implements history loading and summarization functions from
Spotify extended streaming history data files.
"""

import pandas as pd
from pathlib import Path


class HistorySelectors:
    TIMESTAMP = "ts"
    TRACK_NAME = "master_metadata_track_name"
    ARTIST_NAME = "master_metadata_album_artist_name"
    ALBUM_NAME = "master_metadata_album_album_name"
    TRACK_URI = "spotify_track_uri"


def load_history(
    path: str = "Spotify Extended Streaming History",
) -> pd.DataFrame:
    """
    Loads Spotify listening history from a local folder at a given filepath
    as a string. Returns a pandas DataFrame containing the loaded data.
    """
    folder = Path(path)

    json_files = list(folder.glob("Streaming_History_Audio*.json"))

    full_data = pd.DataFrame()

    for file in json_files:
        added_data = pd.read_json(file)
        full_data = pd.concat(
            [full_data, added_data], axis=0, ignore_index=True
        )

    full_data = full_data.dropna(subset="spotify_track_uri")

    return full_data


def plays_per_container(df: pd.DataFrame, group_filter: str) -> pd.DataFrame:
    """
    Takes in a dataframe and a filter to group the data by, and returns
    the grouped data as a sorted dataframe.
    """
    sorted_sizes = df.groupby(group_filter, as_index=False).size()
    sorted_sizes = sorted_sizes.sort_values("size", ascending=False)

    return sorted_sizes
