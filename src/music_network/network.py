"""
Jack K
This module implements network graph creation and visualization of
Spotify collaboration and history data.
"""

import pandas as pd
import networkx as nx
import history
import infomap
import visualize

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


def add_node_attributes(G: nx.Graph, info_df: pd.DataFrame):
    for idx, node in enumerate(G.nodes):
        print(f"{idx} / {len(G.nodes)}")

        artist_info = info_df[info_df["id"] == node]

        if not artist_info.empty:
            G.nodes[node]["label"] = artist_info["name"].item()
            G.nodes[node]["image"] = artist_info["image_url"].item()
            G.nodes[node]["shape"] = "circularImage"


def export_digraph_with_degree(G: nx.DiGraph, prefix: str = ""):
    nx.write_pajek(G, f"{prefix}-directed.net")
    pd.DataFrame(G.out_degree).to_csv(f"{prefix}-directed-outdeg.csv")
    pd.DataFrame(G.in_degree).to_csv(f"{prefix}-directed-indeg.csv")


def export_pyvis(filepath, G: nx.DiGraph):
    net = Network(notebook=False, height="1500px", select_menu=True)
    net.from_nx(G)
    net.show_buttons()
    net.force_atlas_2based()

    print(f"Saved graph to {filepath}")
    net.save_graph(filepath)


def infomap_results(G: nx.DiGraph, seed=3, num_trials=20):
    result = infomap.run(
        G,
        seed=seed,
        num_trials=num_trials,
        directed=True,
    )

    print(f"Nodes: {len(G.nodes)}, Edges: {len(G.edges)}")
    print(f"Top-level modules: {result.num_top_modules}")
    print(f"Effective Top Modules: {result.effective_num_top_modules}")
    print(f"Levels: {result.num_levels}")
    print(f"Codelength: {result.codelength:.4f} bits/step")
    print(f"Relative Codelength Savings: {result.relative_codelength_savings}")
    print(result.effective_num_top_modules)

    return result


def make_pruned_network(
    df: pd.DataFrame, info_df: pd.DataFrame
) -> tuple[nx.DiGraph, infomap.Result]:
    """
    Takes in a collaboration DataFrame and filepath and returns a
    directed network and InfoMap analysis results.
    """
    df = df.rename(columns={"track_name": "title", "play_count": "value"})

    G = nx.from_pandas_edgelist(
        df,
        source="artist_name",
        target="collaborator_name",
        edge_key="track_id",
        create_using=nx.DiGraph,
    )

    add_node_attributes(G, info_df)

    # Data cleaning to remove radio station
    G.remove_node("On The Radar")
    G.remove_nodes_from(list(nx.isolates(G)))

    if len(G) < 1:
        print("Recieved empty graph!")

    result = infomap_results(G)

    nx.write_pajek(G, "full-directed.net")
    nx.write_edgelist(G, "edgelist.edgelist")

    return G, result
