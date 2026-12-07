"""
postcards.py: download your postcards from the postcard service.

    python3 postcards.py http://localhost:8085 letmein [state.json]

With a state file, only postcards that are new since last time.
"""

import json
import sys
import time
import urllib.error
import urllib.request

TRIES = 3


class ApiError(Exception):
    """The service said no, or couldn't be reached."""


def get_json(url, token):
    """GET a URL with the token and return its JSON. Raises ApiError on failure.

    A 429 (too many requests) is tried again after Retry-After seconds, up
    to TRIES times in all.
    """
    request = urllib.request.Request(url, headers={"Authorization": f"Bearer {token}"})
    for _ in range(TRIES):
        try:
            with urllib.request.urlopen(request, timeout=10) as response:
                return json.load(response)
        except urllib.error.HTTPError as error:
            if error.code == 429:
                time.sleep(float(error.headers.get("Retry-After") or 1))
                continue
            try:
                message = json.load(error).get("error", "")
            except ValueError:
                message = ""
            raise ApiError(f"{error.code}: {message}") from None
        except urllib.error.URLError as error:
            raise ApiError(f"can't reach the service ({error.reason})") from None
    raise ApiError("429: too many requests, try again later")


def fetch_page(base, token, page, after=0):
    """One page of postcards (a list, empty after the last page)."""
    url = f"{base}/api/postcards?page={page}"
    if after > 0:
        url += f"&after={after}"
    return get_json(url, token)


def fetch_all(base, token, after=0):
    """Every postcard (after the id `after`)."""
    cards, page = [], 1
    while True:
        batch = fetch_page(base, token, page, after)
        if not batch:
            return cards
        cards += batch
        page += 1


def read_state(state_file):
    try:
        with open(state_file, encoding="utf-8") as file:
            return int(json.load(file)["last_id"])
    except (OSError, ValueError, KeyError, TypeError):
        return 0


def sync(base, token, state_file):
    """Only the postcards that are new since the last sync; remembers where it got to."""
    last_id = read_state(state_file)
    cards = fetch_all(base, token, last_id)
    newest = max([last_id] + [card["id"] for card in cards])
    with open(state_file, "w", encoding="utf-8") as file:
        json.dump({"last_id": newest}, file)
    return cards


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
