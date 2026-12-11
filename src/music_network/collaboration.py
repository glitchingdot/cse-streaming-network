"""
Jack K
This module implements DataFrame creation from Spotify listening and
artist collaboration data.
"""

import pandas as pd

import api
import data
import history


def get_collab_tracks(artist_id, albums) -> list[data.Track]:
    tracks: list[data.Track] = []

    for album in albums:
        album_tracks = api.get_album_tracks(album)

        for track in album_tracks:
            track_artists = track.get_artists()

            # Is it a collab at all AND is the artist on the specific track
            # Artists can collab on one track but are listed as 'appears on',
            # including them in the album

            if len(track_artists) > 1 and track.has_artist_id(artist_id):
                tracks.append(track)

    return tracks


def make_collaboration_df(
    target_artist_id: str,
    info: dict[str, str],
    play_counts: pd.DataFrame = pd.DataFrame(),
):
    """
    Takes in an artist ID as a string and returns a pandas DataFrame
    containing the artist's collaborations.

    Contains the columns collaborator_id, collaborator_name, track_id,
    track_name, play_count, artist_id, and artist_name.
    """
    artist_name = info["name"]

    # Get albums (Can be empty)
    albums = api.get_albums_from_artist_id(target_artist_id)

    tracks = get_collab_tracks(target_artist_id, albums)

    rows: list[list[str]] = []

    for track in tracks:
        artists = track.get_artists()
        for artist in artists:

            # Artists don't collaborate with themselves
            if artist.get_id() != target_artist_id:
                play_count = 0
                if track.get_uri() in play_counts.index:
                    play_count = play_counts.loc[track.get_uri()].item

                row_data = [
                    artist.get_id(),
                    artist.get_name(),
                    track.get_id(),
                    track.get_name(),
                    play_count,
                ]

                rows.append(row_data)

    df = pd.DataFrame(rows)

    if not df.empty:
        df.columns = [
            "collaborator_id",
            "collaborator_name",
            "track_id",
            "track_name",
            "play_count",
        ]
        df["artist_id"] = target_artist_id
        df["artist_name"] = artist_name
        df = df.drop_duplicates()

    return df


def make_info_dict(target_artist_id: str) -> dict[str, str]:
    artist_json = api.get_artist_from_id(target_artist_id)

    result = {}
    if artist_json:
        result["id"] = artist_json["id"]
        result["uri"] = artist_json["uri"]
        result["name"] = artist_json["name"]

        if len(artist_json["images"]) > 0:
            result["image_url"] = artist_json["images"][0]["url"]

    return result


def make_artist_df(artists: list[str]) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Takes in a list of artist IDs as strings and returns a pandas DataFrame
    containing the artists' collaborations.

    Contains the columns collaborator_id, collaborator_name, track_id,
    track_name, play_count, artist_id, and artist_name.
    """

    df = pd.DataFrame()

    hist_df = history.load_history()
    play_counts = history.plays_per_container(
        hist_df, history.HistorySelectors.TRACK_URI
    )
    play_counts = play_counts.set_index(history.HistorySelectors.TRACK_URI)

    frames = []
    infos = []

    for idx, artist in enumerate(artists):
        print(f"{idx} / {len(artists)} ({artist})")
        info = make_info_dict(artist)
        collabs = make_collaboration_df(artist, info, play_counts)

        infos.append(info)
        frames.append(collabs)

    df = pd.concat(frames, ignore_index=True)
    info_df = pd.DataFrame(infos)

    return (df, info_df)


def search_artist_with_track_id(track_id: str):
    track_json = api.get_track_from_id(track_id)

    if track_json is not None:
        for artist_json in track_json["artists"]:
            print(f"Looking for {artist_json["name"]}")

            artist_id = artist_json["id"]
            info = make_info_dict(artist_id)
            make_collaboration_df(artist_id, info)


def search_listening_from_api(df: pd.DataFrame):
    artists_with_songs = df[
        [
            history.HistorySelectors.ARTIST_NAME,
            history.HistorySelectors.TRACK_URI,
        ]
    ]

    track_plays = history.plays_per_container(
        df, history.HistorySelectors.TRACK_URI
    )

    joined = artists_with_songs.merge(
        track_plays, on=history.HistorySelectors.TRACK_URI
    )
    joined = joined.set_index(history.HistorySelectors.TRACK_URI)
    joined = joined.drop_duplicates()
    joined = joined.sort_values("size", ascending=False)

    joined = joined.groupby(history.HistorySelectors.ARTIST_NAME).head(1)
    joined = joined.reset_index()
    joined["ids"] = joined[history.HistorySelectors.TRACK_URI].apply(
        lambda x: x.split(":")[2]
    )
    joined["ids"].apply(lambda x: search_artist_with_track_id(x))
