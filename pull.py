"""Download the published Nataris player and village snapshot as UTF-8 JSON."""

import argparse
import json
import sys
from urllib.error import URLError
from urllib.request import urlopen


WORLD_URL = "https://areyougarou0.github.io/nataris-map/data/world.json"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--player", help="exact player name, case-insensitive")
    parser.add_argument("--coords", nargs=2, type=int, metavar=("X", "Y"), help="signed village coordinates")
    parser.add_argument("--url", default=WORLD_URL, help="snapshot URL (defaults to Nataris Tracker)")
    args = parser.parse_args()

    try:
        with urlopen(args.url, timeout=20) as response:
            snapshot = json.load(response)
        if not isinstance(snapshot, dict) or snapshot.get("schema_version") != 1:
            raise ValueError("unsupported snapshot schema")

        players = snapshot["players"]
        if args.player is not None:
            name = args.player.casefold()
            players = [player for player in players if player["name"].casefold() == name]
        if args.coords is not None:
            x, y = args.coords
            matches = []
            for player in players:
                villages = [v for v in player["villages"] if (v["x"], v["y"]) == (x, y)]
                if villages:
                    matches.append({**player, "villages": villages})
            players = matches
    except (URLError, TimeoutError, ValueError, KeyError, TypeError) as error:
        parser.exit(1, f"Could not pull Nataris data: {error}\n")

    snapshot["players"] = players
    sys.stdout.buffer.write((json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
