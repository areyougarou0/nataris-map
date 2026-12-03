# Nataris Tracker

Fetch [the current player and village snapshot](https://areyougarou0.github.io/nataris-map/data/world.json) with a single HTTP GET. The same UTF-8 JSON is checked in at [`data/world.json`](data/world.json).

```sh
curl -fsS https://areyougarou0.github.io/nataris-map/data/world.json
```

Each object in `players` contains `id` (the Nataris player ID), `name`, `alliance` (the dashboard alliance label, or `null`), `tribe`, `population`, and `villages`. Each village contains `name`, signed integer `x` and `y`, `population`, and boolean `is_capital`. Its containing player is its recorded owner.

The snapshot covers players with active villages mapped by the tracker. Coordinates reflect the latest profiles the tracker has recorded. `schema_version` identifies the format and `last_successful_scan_utc` gives the latest successful rankings scan in ISO 8601 UTC, or `null` before the first successful scan.

## Pull a player or coordinate

[`pull.py`](pull.py) uses the Python standard library and returns the same JSON structure. With no flags it returns the full snapshot. `--player` matches the full name case-insensitively. `--coords X Y` keeps only the requested village and its owner. Combine the flags to check whether a player owns a specific village. A lookup with no match returns an empty `players` array.

```sh
python pull.py --player "Player Name"
python pull.py --coords -12 47
```

The [dashboard](https://areyougarou0.github.io/nataris-map/) also uses the data files for [alliances](data/alliances.js), [leaderboards](data/top10.js), [recent changes](data/events.js), [artifacts](data/artifacts.js), and [daily population history](data/history/). Those files contain JavaScript assignments consumed by the dashboard.

The tracker's publishing checkout enables the [pre-commit hook](.githooks/pre-commit). It runs [`build_world.py`](build_world.py) against the dashboard files and stages the snapshot with the same commit, so the JSON and map use the same scan.
