"""
postcards.py: download your postcards from the postcard service.

    python3 postcards.py http://localhost:8085 letmein [state.json]

With a state file, only postcards that are new since last time.
"""

import json
import sys
import time  # noqa: F401  (you'll need it)
import urllib.error
import urllib.request


class ApiError(Exception):
    """The service said no, or couldn't be reached."""


def get_json(url, token):
    """GET a URL with the token and return its JSON. Raises ApiError on failure."""
    request = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            return json.load(response)
    except urllib.error.HTTPError as error:
        try:
            message = json.load(error).get("error", "")
        except ValueError:
            message = ""
        raise ApiError(f"{error.code}: {message}") from None
    except urllib.error.URLError as error:
        raise ApiError(f"can't reach the service ({error.reason})") from None


def fetch_page(base, token, page):
    """One page of postcards (a list, empty after the last page)."""
    return get_json(f"{base}/api/postcards?page={page}", token)


def fetch_all(base, token):
    """Every postcard."""
    return fetch_page(base, token, 1)


def sync(base, token, state_file):
    """Only the postcards that are new since the last sync; remembers where it got to."""
    # TODO
    return fetch_all(base, token)


def main():
    if len(sys.argv) not in (3, 4):
        sys.exit("usage: python3 postcards.py URL TOKEN [STATE_FILE]")
    base, token = sys.argv[1].rstrip("/"), sys.argv[2]
    try:
        cards = sync(base, token, sys.argv[3]) if len(sys.argv) == 4 else fetch_all(base, token)
    except ApiError as error:
        sys.exit(f"postcards: {error}")
    for card in cards:
        print(f"#{card['id']} from {card['from']} in {card['place']}: {card['text']}")
    print(f"{len(cards)} postcard(s)")


if __name__ == "__main__":
    main()
