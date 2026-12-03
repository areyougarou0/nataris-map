"""Build the public JSON snapshot from the same data files as the dashboard."""

import json
from datetime import datetime, timezone
from pathlib import Path


DATA = Path(__file__).resolve().parent / "data"


def read_assignment(path, name):
    text = path.read_text(encoding="utf-8").strip()
    prefix = f"window.{name} = "
    if not text.startswith(prefix) or not text.endswith(";"):
        raise ValueError(f"{path.name} must assign JSON to window.{name}")
    return json.loads(text[len(prefix):-1])


def main():
    rows = read_assignment(DATA / "players.js", "PLAYERS")
    alliances = read_assignment(DATA / "alliances.js", "ALLIANCES")
    last_ok = read_assignment(DATA / "meta.js", "META")["last_ok"]

    alliance_tags = {alliance["id"]: alliance["tag"] for alliance in alliances}
    alliance_tags["none"] = None
    players = []
    for name, alliance_id, tribe, villages, tag, pid, _, population in rows:
        players.append({
            "id": pid,
            "name": name,
            "alliance": tag if alliance_id == "other" else alliance_tags.get(alliance_id),
            "tribe": tribe or None,
            "population": population,
            "villages": [
                {"name": village_name, "x": x, "y": y, "population": pop, "is_capital": bool(capital)}
                for village_name, x, y, pop, capital in villages
            ],
        })

    scan = datetime.fromtimestamp(last_ok, timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if last_ok is not None else None
    snapshot = {"schema_version": 1, "last_successful_scan_utc": scan, "players": players}
    (DATA / "world.json").write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
