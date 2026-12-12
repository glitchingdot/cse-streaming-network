"""
Jack K
This program implements visualization functions to visualize Spotify data.
"""

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import infomap
import networkx

import history

sns.set_theme()


def visualize_top_artists_by_streams(count: int = 10) -> None:
    """
    This function takes in a count of top artists as an int, and plots the top
    artists by the number of total streams as a bar chart. Saves to a file
    Top_X_By_Streams.png
    """
    df = history.load_history()

    plays = history.plays_per_container(
        df, history.HistorySelectors.ARTIST_NAME
    )

    print(plays.head(count))

    ax = sns.barplot(
        data=plays.head(count),
        y=history.HistorySelectors.ARTIST_NAME,
        x="size",
    )
    print(len(df))

    ax.set_xlabel("Total Streams")
    ax.set_ylabel("Artist Name")
    ax.set_title(f"Top {count} Artists by Streams")

    plt.tight_layout()
    plt.savefig(f"Top_{count}_By_Streams.png")
    plt.show()


def visualize_dist(min_play_count: int = 10) -> None:
    """
    This function takes in a minimum play count as an int, and plots the
    distribution of artists with streams about the minimum as a hisogram.
    PlayDistribution.png
    """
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

    ax.set_xlabel("Plays")
    ax.set_ylabel("Total Artists")
    ax.set_title(
        f"Distribution of Artists by Plays (Plays > {min_play_count})"
    )

    plt.tight_layout()
    plt.savefig("PlayDistribution.png")
    plt.show()


def visualize_community_size_dist(df: pd.DataFrame) -> None:
    """
    This function takes in an InfoMap results Pandas dataframe, and plots the
    distribution of community sizes while removing outliers. Saves as a file
    to Community_Sizes.png
    """
    sizes = df.groupby("module_id", as_index=False).size()
    filtered_sizes = sizes[sizes["size"] > 1]
    sorted_sizes = filtered_sizes.sort_values("size", ascending=False)
    print(len(sizes))
    print(len(filtered_sizes))
    print(sorted_sizes["size"].describe())

    q1 = sorted_sizes["size"].quantile(0.25)
    q3 = sorted_sizes["size"].quantile(0.75)
    iqr = q3 - q1

    lower_bound = max(0, q1 - 1.5 * iqr)
    upper_bound = q3 + 1.5 * iqr

    filtered_df = sorted_sizes[
        sorted_sizes["size"].between(lower_bound, upper_bound)
    ]

    ax = sns.histplot(filtered_df, x="size")

    ax.set_xlabel("Module / Community Size")

    title = "Distribution of Module Sizes (1.5x IQR Rule) "
    title += f"[{lower_bound}, {upper_bound}]"

    ax.set_title(title)

    plt.tight_layout()
    plt.savefig("Community_Sizes.png")


def get_top_artists_of_modules(
    df: pd.DataFrame, module_count: int = 4, artist_count: int = 3
) -> pd.DataFrame:
    """
    This function takes in an InfoMap results Pandas dataframe, and an
    optional module count and artist count both as ints. Returns a
    dataframe representing the top artists by flow of the top modules by flow.
    """
    df = df.sort_values("flow", ascending=False)
    groups = df.groupby("module_id").head(artist_count)
    groups = groups.sort_values(["module_id", "flow"], ascending=[True, False])
    return groups.head(module_count * artist_count)


def describe_module_sizes(result: infomap.Result) -> pd.Series:
    """
    This function takes in an InfoMap results object, and returns a
    statistical summary of the module sizes as a Series.
    """
    df = result.to_dataframe()
    grp = df.groupby("module_id", as_index=False).size()

    filtered_sizes = grp[grp["size"] > 1]
    sorted_sizes = filtered_sizes.sort_values("size", ascending=False)
    # Get the effective top modules
    effective_modules = sorted_sizes.head(
        int(result.effective_num_top_modules)
    )

    return effective_modules["size"].describe()


def visualize_module_flow(df: pd.DataFrame, count: int = 10) -> None:
    """
    This function takes in an InfoMap results Pandas dataframe, and an
    optional count of modules to plot. Plots the top modules by flow as a
    bar chart and saves to Top_X_Module_Flow.png.
    """
    grp = df[["module_id", "flow"]].groupby("module_id", as_index=False).sum()
    grp = grp.sort_values("flow", ascending=False)

    ax = sns.barplot(data=grp.head(count), x="module_id", y="flow")

    ax.set_xlabel("Module ID")
    ax.set_ylabel("Flow")
    ax.set_title(f"Top {count} Modules by Flow")

    plt.tight_layout()
    plt.savefig(f"Top_{count}_Module_Flow.png")
    plt.show()


def visualize_top_artist_flow(df: pd.DataFrame, count: int = 10) -> None:
    """
    This function takes in an InfoMap results Pandas dataframe, and an
    optional count of modules to plot. Plots the top artists by flow as a
    bar chart and saves to Top_X_Artist_Flow.png.
    """
    df = df.nlargest(count, "flow")

    ax = sns.barplot(data=df, y="name", x="flow")

    ax.tick_params(axis="x", rotation=45)

    ax.set_xlabel("Flow")
    ax.set_ylabel("Artist Name")
    ax.set_title(f"Top {count} Artists by Flow")

    plt.tight_layout()
    plt.savefig(f"Top_{count}_Artist_Flow.png")
    plt.show()


def visualize_out_degree_distribution(G: networkx.DiGraph) -> None:
    """
    This function takes in a NetworkX directed graph, and plots the top
    out degree distribution as a histogram while removing outliers.
    Saves to a file Out_Degree_Distribution.png.
    """
    degrees = pd.DataFrame(
        {
            "node":  [node for node in G.nodes],
            "out": [G.out_degree(node) for node in G.nodes],
            "in": [G.in_degree(node) for node in G.nodes],
        }
    )

    out_mask = degrees["out"] > 0

    print(degrees[out_mask].describe())

    q1 = degrees[out_mask]["out"].quantile(0.25)
    q3 = degrees[out_mask]["out"].quantile(0.75)
    iqr = q3 - q1

    lower_bound = max(1, q1 - 1.5 * iqr)
    upper_bound = q3 + 1.5 * iqr

    filtered_df = degrees[
        degrees["out"].between(lower_bound, upper_bound)
    ]

    print(degrees[degrees["out"] > upper_bound].sort_values("out"))

    ax = sns.histplot(
        data=filtered_df, x="out", discrete=True,
    )

    title = "Distribution of Out Degree from Searched Artists (1.5x IQR Rule) "
    title += f"[{lower_bound}, {upper_bound}]"
    ax.set_title(title)
    ax.set_xlabel("Out Degree")

    plt.tight_layout()
    plt.savefig("Out_Degree_Distribution.png")
    plt.show()
