"""
Jack K
This program implements visualization functions to visualize Spotify data.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

import history

sns.set_theme()

def visualize_collaboration_counts(df: pd.DataFrame, count=20):
    """
    Takes in a pandas DataFrame and displays a bar chart the visualizes
    artist collaboration pairs.
    """
    partners = df.groupby(
        ["artist_name", "collaborator_name"], as_index=False
    ).size()

    partners["name"] = (
        partners["artist_name"] + " & " + partners["collaborator_name"]
    )
    partners["name"] = partners["name"].str.replace("$", "S", regex=False)
    partners = partners.sort_values("size", ascending=False)
    partners = partners.head(count)

    g = sns.catplot(
        partners, x="size", y="name", kind="bar", hue="artist_name"
    )

    g.figure.suptitle("Top 20 Most Common Artist Pairs")

    if g.legend:
        g.legend.set_title("Primary Artist")

    g.set_axis_labels("Songs Released Together", "Artist Names")

    plt.tight_layout()
    plt.show()


def visualize_artist_plays():
    df = history.load_history()
    df["date"] = pd.to_datetime(df["ts"]).dt.date

    new_df = df[["date", history.HistorySelectors.ARTIST_NAME]]
    new_df = new_df.rename(
        columns={history.HistorySelectors.ARTIST_NAME: "artist"}
    )

    with_sizes = new_df.groupby(["date", "artist"], as_index=False).size()
    with_sizes["Total Plays"] = with_sizes.groupby(["artist"])["size"].cumsum()

    with_sizes = with_sizes[
        with_sizes["artist"].isin(
            [
                "EDEN",
                "Porter Robinson",
                "Madeon",
                "The Midnight",
                "Half an Orange",
            ]
        )
    ]

    dates = with_sizes["date"].unique()

    fig, ax = plt.subplots()

    plt.tight_layout()
    plt.show()


def visualize_top_artists(count: int = 10):
    df = history.load_history()

    plays = history.plays_per_container(
        df, history.HistorySelectors.ARTIST_NAME
    )


    ax = sns.barplot(
        data=plays.head(count), x=history.HistorySelectors.ARTIST_NAME, y="size"
    )

    for container in ax.containers:
        ax.bar_label(container, fmt="%.0f", padding=3)

    ax.set_xlabel("Artist Name")
    ax.set_ylabel("Total Streams")

    plt.tight_layout()
    plt.show()


def visualize_dist(min_play_count: int = 10):
    df = history.load_history()
    print(df[history.HistorySelectors.TRACK_URI])
    print(df.columns)
    plays = history.plays_per_container(
        df, history.HistorySelectors.ARTIST_NAME
    )

    limited_artists = plays[plays["size"] >= min_play_count]

    limited_artists.to_csv("plays.csv")

    print(len(limited_artists))
    print(limited_artists.tail())

    ax = sns.histplot(data=limited_artists, x="size")

    for container in ax.containers:
        ax.bar_label(container, fmt="%.0f", padding=3)

    ax.set_xlabel("Plays per artist")

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    # visualize_artist_plays()
    # visualize_dist()
    # visualize_top_artists()
    pass
