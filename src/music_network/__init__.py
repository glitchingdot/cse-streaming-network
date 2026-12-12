"""
Jack K
This program calls Spotify dataframe and network generation and
visualization functions.
"""

import collaboration
import network
import cache
import api
import visualize


def main():
    artists = [
        "3dz0NnIZhtKKeXZxLOxCam",  # Porter Robinson
        "4pb4rqWSoGUgxm63xmJ8xc",  # Madeon
        "4zVCMnjw54nkhGHU4e1Pav",  # isoXO
        "1SlTeYo2NYg93bGqlQYkwE",  # Wavedash
        "6O4EGCCb6DoIiR6B1QCQgp",  # Toro Y Moi
        "07UJz804RJxqNvxFXC3h9H",  # Sam Gelliatry
        "7t8sK02zmZ9f6e6eJA9oSJ",  # James Ivy
        "7HfUJxeVTgrvhk0eWHFzV7",  # underscores
        "2HkSsS8O2U2gPhnCGVN5vn",  # Between Friends
        "0fGcIStdT1OpFFhOC7Wp36",  # Teezo Touchdown
        "2mQLwfvZtvtTbipKn3xHmK",  # Erick the Architect
        "4QM5QCHicznALtX885CnZC",  # Slayyyter
        "21mKp7DqtSNHhCAU2ugvUw",  # ODESZA
        "7wg1qvie3KqDNQbAkTdbX0",  # Louis the Child
        "3gIRvgZssIb9aiirIg0nI3",  # Jeremy Zucker
        "2qxJFvFYMEDqd7ui6kSAcq",  # Zedd
        "4oLeXFyACqeem2VImYeBFe",  # Fred.. again,
        "4tZwfgrHOc3mvqYlEYSvVi",  # Daft Punk
        "2NFrAuh8RQdQoS7iYFbckw",  # The Midnight
        "3MekbRujJg5VZThubOlrkR",  # Ninajirachi
        "49tQo2QULno7gxHutgccqF",  # LANY
        "3mIj9lX2MWuHmhNCA7LSCW",  # The 1975
        "1N9JxmOPJqhMCw219uoEi8",  # Atlas in Motion
        "6R1kfr0GIWnwxY4zW11Vag",  # Frost Children
    ]

    artists = cache.get_all_cached_artist_ids()
    df, info_df = collaboration.make_artist_df(artists)
    G, result = network.make_pruned_network(df, info_df)
    rdf = result.to_dataframe()

    visualize.visualize_dist()
    visualize.visualize_top_artists_by_streams()

    print(visualize.describe_module_sizes(result))
    print(visualize.get_top_artists_of_modules(rdf))

    visualize.visualize_module_flow(rdf)
    visualize.visualize_top_artist_flow(rdf)
    visualize.visualize_out_degree_distribution(G)
    visualize.visualize_community_size_dist(rdf)




if __name__ == "__main__":
    try:
        cache.session.headers.update(
            {
                "Authorization":
                f"Bearer {api.authorize_client_credentials_flow()}"
            }
        )
        cache.cache_requests_only = True

        main()
    finally:
        cache.session.close()
