#!/usr/bin/env python3
"""Split a monolithic XPGN file into one shard per match (Event + year).

    python shard_xpgn.py assets/pgn/wc.xpgn.json assets/xpgn

Writes  <out>/index.json   engine info + each shard's id and games' headers
        <out>/m001.json    {"games": [...]} for one match, in original order

List the output folder once in pubspec (`- assets/xpgn/`); Flutter does not
recurse into subfolders, so the shards all live directly in it.
"""
import json
import os
import sys
from collections import OrderedDict


def shard_key(headers):
    # Event alone may be reused by every championship, and a match can span
    # New Year, so use Event + year; check the printed summary.
    event = str(headers.get("Event", "?")).strip()
    year = str(headers.get("Date", "????"))[:4]
    return f"{event} ({year})"


def main(src, out):
    with open(src, encoding="utf-8") as f:
        data = json.load(f)
    games = data["games"] if isinstance(data.get("games"), list) else [data]

    groups = OrderedDict()
    for g in games:
        groups.setdefault(shard_key(g.get("headers", {})), []).append(g)

    os.makedirs(out, exist_ok=True)
    index = {"engine": data.get("engine"), "shards": []}
    sizes = []
    for n, (key, gs) in enumerate(groups.items(), 1):
        sid = f"m{n:03d}"
        path = os.path.join(out, f"{sid}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump({"games": gs}, f, separators=(",", ":"))
        sizes.append((os.path.getsize(path), len(gs), key))
        index["shards"].append(
            {"id": sid, "event": key, "games": [g.get("headers", {}) for g in gs]}
        )
    with open(os.path.join(out, "index.json"), "w", encoding="utf-8") as f:
        json.dump(index, f, separators=(",", ":"))

    print(f"{len(games)} games -> {len(groups)} shards")
    print(f"index.json: {os.path.getsize(os.path.join(out, 'index.json')) / 1024:.0f} KB")
    print("largest shards:")
    for size, count, key in sorted(sizes, reverse=True)[:5]:
        print(f"  {size / 1024:7.0f} KB  {count:3d} games  {key}")
    odd = [(c, k) for _, c, k in sizes if c > 40 or c < 4]
    if odd:
        print("check these (unusually many/few games):")
        for c, k in odd:
            print(f"  {c:3d}  {k}")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])