#!/usr/bin/env python3
"""Feasibility probe: can historical NFT floor price be reconstructed from OpenSea events?

Pulls sale + listing events for N collections across a date window, day by day,
appends rows to CSV, and writes a manifest so runs are resumable.

Free-tier key: 600 reads/hour -> paced at ~1 req / 6.2s.
"""
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "data")
KEY = open(os.path.join(ROOT, "oskey.txt")).read().strip()
DAY = 86400
PACE = 7.5          # seconds between calls (~480/hour, under the 600/h bucket)
FIELDS = ["collection", "event_type", "ts_utc", "price_eth", "symbol",
          "token_id", "seller", "buyer", "tx", "order_hash"]

os.makedirs(OUT, exist_ok=True)
STATS = {"calls": 0, "rows": 0, "errors": 0, "empty_days": 0}


def call(url):
    req = urllib.request.Request(url, headers={"x-api-key": KEY,
                                               "accept": "application/json",
                                               "User-Agent": "curl/8.5.0"})
    STATS["calls"] += 1
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        STATS["errors"] += 1
        if e.code == 429:
            time.sleep(30)
            return call(url)
        print(f"  HTTP {e.code} {url}", flush=True)
        return {}
    except Exception as e:
        STATS["errors"] += 1
        print(f"  ERR {e} {url}", flush=True)
        return {}
    finally:
        time.sleep(PACE)


def norm(ev, slug):
    pay = ev.get("payment") or {}
    try:
        qty = int(pay.get("quantity", 0)) / 10 ** int(pay.get("decimals", 18))
    except (TypeError, ValueError):
        return None
    sym = pay.get("symbol")
    if sym not in ("ETH", "WETH"):
        return None
    return {
        "collection": slug,
        "event_type": ev.get("event_type"),
        "ts_utc": datetime.fromtimestamp(ev["event_timestamp"], timezone.utc).isoformat(),
        "price_eth": f"{qty:.6f}",
        "symbol": sym,
        "token_id": (ev.get("asset") or {}).get("identifier") or (ev.get("criteria") or {}).get("data", {}).get("token", {}).get("token_id"),
        "seller": ev.get("seller") or ev.get("maker"),
        "buyer": ev.get("buyer") or ev.get("taker"),
        "tx": ev.get("transaction"),
        "order_hash": ev.get("order_hash"),
    }


def pull(slug, etype, start, end, writer):
    cursor = None
    while True:
        url = (f"https://api.opensea.io/api/v2/events/collection/{slug}"
               f"?event_type={etype}&limit=100&after={start}&before={end}")
        if cursor:
            url += f"&next={urllib.parse.quote(cursor)}"
        data = call(url)
        evs = data.get("asset_events", [])
        for ev in evs:
            row = norm(ev, slug)
            if row:
                writer.writerow(row)
                STATS["rows"] += 1
        cursor = data.get("next")
        if not cursor or not evs:
            return bool(evs)


def main():
    slugs = sys.argv[1].split(",")
    days = int(sys.argv[2])
    end = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    start = end - timedelta(days=days)
    print(f"probe {len(slugs)} collections x {days} days", flush=True)

    for slug in slugs:
        path = os.path.join(OUT, f"{slug}.csv")
        have = set()
        if os.path.exists(path):
            with open(path) as f:
                have = {l.split(",")[0] + l.split(",")[2] for l in f.readlines()[1:]}
        mode = "a" if have else "w"
        with open(path, mode, newline="") as f:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if mode == "w":
                w.writeheader()
            t = start
            while t < end:
                nxt = t + timedelta(days=1)
                got = False
                for etype in ("sale", "listing"):
                    got |= pull(slug, etype, int(t.timestamp()), int(nxt.timestamp()), w)
                if not got:
                    STATS["empty_days"] += 1
                f.flush()
                t = nxt
                print(f"  {slug} {t.date()} rows={STATS['rows']} calls={STATS['calls']}", flush=True)

    json.dump(STATS, open(os.path.join(ROOT, "manifest.json"), "w"), indent=2)
    print("DONE", STATS, flush=True)


if __name__ == "__main__":
    import urllib.parse
    main()
