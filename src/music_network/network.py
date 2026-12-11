"""
Jack K
This module implements network graph creation and visualization of
Spotify collaboration and history data.
"""

import pandas as pd
import networkx as nx
import history
import infomap

from pyvis.network import Network


def node_attributes_from_history(G: nx.Graph) -> None:
    """
    Adds attributes to nodes in G from stored Spotify streaming history.
    If the artist has been listened to, their stream count is stored as
    a node's value. If not, their value is set to 0 and color is set to
    red.
    """
    df = history.load_history()

    artist_container_name = history.HistorySelectors.ARTIST_NAME

    sizes = history.plays_per_container(df, artist_container_name)

    past_artists = df[artist_container_name].unique()
    sizes = sizes.set_index(artist_container_name)

    for artist in G.nodes():
        if artist in past_artists:
            G.nodes[artist]["value"] = int(sizes.loc[artist, "size"])
        else:
            # Have not steamed this artists' primary songs before
            G.nodes[artist]["value"] = 0
            G.nodes[artist]["color"] = "red"


def add_node_attributes(
    G: nx.Graph, info_df: pd.DataFrame
):
    for idx, node in enumerate(G.nodes):
        print(f"{idx} / {len(G.nodes)}")

        artist_info = info_df[info_df["id"] == node]

        if not artist_info.empty:
            G.nodes[node]["label"] = artist_info["name"].item()
            G.nodes[node]["image"] = artist_info["image_url"].item()
            G.nodes[node]["shape"] = "circularImage"


def export_digraph_with_degree(G: nx.DiGraph, prefix: str = ""):
    nx.write_pajek(G, f"{prefix}-full-directed.net")
    pd.DataFrame(G.out_degree).to_csv(f"{prefix}-directed-outdeg.csv")
    pd.DataFrame(G.in_degree).to_csv(f"{prefix}-directed-indeg.csv")


def export_pyvis(filepath, G):
    net = Network(notebook=False, height="1500px", select_menu=True)
    net.from_nx(G)
    net.show_buttons()
    net.force_atlas_2based()

    print(f"Saved graph to {filepath}")
    net.save_graph(filepath)


def make_pruned_network(df: pd.DataFrame, info_df: pd.DataFrame):
    """
    Takes in a collaboration DataFrame and filepath and saves a
    pyvis interactive network visualization to the filepath. The
    generated network is pruned of leaf nodes. Leaf nodes are nodes
    with only one collaborative partner.
    """
    df = df.rename(columns={"track_name": "title", "play_count": "value"})

    G = nx.from_pandas_edgelist(
        df,
        source="artist_name",
        target="collaborator_name",
        edge_key="track_id",
        # edge_attr=["title", "value",],
        create_using=nx.DiGraph
    )

    add_node_attributes(G, info_df)

    if len(G) < 1:
        print("Recieved empty graph!")

    result = infomap.run(G, seed=0, num_trials=20)

    export_digraph_with_degree(G, "full")
    export_digraph_with_degree(nx.k_core(G, 2), "2-core")
    export_pyvis("nx.html", G)

    return G
