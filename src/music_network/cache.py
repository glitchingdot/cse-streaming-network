"""
Jack K
This module implements API caching
"""

import requests
import json

from pathlib import Path
from typing import Any

session = requests.session()
cache_requests_only = False


def make_cached_call(
    url: str, arg: str, params: dict[str, str] = {}
) -> dict[str, Any] | None:
    """
    Takes in a url, a formatting argument for the url, Can additionally
    recieve additional params. Returns either JSON from a GET request to a
    given URL, or a local cached copy.
    """
    url = url.format(arg)

    qstr = ""

    for param in params.keys():
        value = params[param]
        qstr += f"{param}{value}"

    cache_path = Path(f"cache/{url.split("v1/")[1]}{qstr}.json")

    if cache_path.exists():
        with open(cache_path, "r") as f:
            return json.load(f)
    else:
        if not cache_requests_only:
            print(f"Loading {url}{qstr} from Spotify!")

            resp = session.get(url=url, params=params)

            if resp.status_code != 200:
                print(
                    f"Error {resp.status_code}: {resp.reason} on {url}{qstr}"
                )
                return None

            data = resp.json()

            cache_path.parent.mkdir(parents=True, exist_ok=True)
            with open(cache_path, "w+") as f:
                json.dump(data, f)

            return data
        else:
            print(
                f"{url}{qstr} is not in cache while cache_requests_only is T!"
            )


def get_all_cached_artist_ids():
    artist_path = Path("cache/artists/")
    ids = [
        item.stem
        for item in artist_path.iterdir()
        if item.is_file() and item.suffix == ".json"
    ]

    return ids
