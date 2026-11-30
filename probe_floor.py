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
DONE = os.path.join(ROOT, "done")
KEY = open(os.path.join(ROOT, "oskey.txt")).read().strip()
DAY = 86400
PACE = 1.6          # key permanen: 120/menit (x-ratelimit-limit), pace 1,6 dtk aman jauh di bawahnya
                    # x-resource-ratelimit-limit 100 (per jam), terpisah dari ember akun 600.
REMAIN = None
RESET = None
CONSEC = 0
RES_REMAIN = None
RES_RESET = None
FIELDS = ["collection", "event_type", "ts_utc", "price_eth", "symbol",
          "token_id", "seller", "buyer", "tx", "order_hash"]

os.makedirs(OUT, exist_ok=True)
os.makedirs(DONE, exist_ok=True)
STATS = {"calls": 0, "rows": 0, "errors": 0, "empty_days": 0}


def call(url):
    global REMAIN, RESET, CONSEC, RES_REMAIN, RES_RESET
    req = urllib.request.Request(url, headers={"x-api-key": KEY,
                                               "accept": "application/json",
                                               "User-Agent": "curl/8.5.0"})
    STATS["calls"] += 1
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            try:
                REMAIN = int(r.headers.get("X-RateLimit-Remaining") or REMAIN)
                RESET = int(r.headers.get("X-RateLimit-Reset") or RESET)
                RES_REMAIN = int(r.headers.get("x-resource-ratelimit-remaining") or RES_REMAIN)
                RES_RESET = int(r.headers.get("x-resource-ratelimit-reset") or RES_RESET)
            except (TypeError, ValueError):
                pass
            CONSEC = 0
            return json.load(r)
    except urllib.error.HTTPError as e:
        STATS["errors"] += 1
        if e.code == 429:
            CONSEC += 1
            wait = int(e.headers.get("Retry-After") or 30) * (1 + min(CONSEC, 3))
            print(f"  429 ({CONSEC}x) -> backoff {wait}s", flush=True)
            time.sleep(wait)
            return call(url)
        print(f"  HTTP {e.code} {url}", flush=True)
        return {}
    except Exception as e:
        STATS["errors"] += 1
        print(f"  ERR {e} {url}", flush=True)
        return {}
    finally:
        # Ember RESOURCE (event endpoint) = 100/jam tapi terisi bertahap (~1 token/36 dtk).
        # Jadi cukup tunggu sampai reset bila resetnya dekat; kalau jauh, pakai PACE dan
        # biarkan Retry-After pada 429 yang menentukan.
        wait = max((RES_RESET or 0) - int(time.time()), 0) + 2 if RES_RESET else 0
        if RES_REMAIN is not None and RES_REMAIN < 8 and 0 < wait < 120:
            print(f"  ember resource tipis ({RES_REMAIN}) -> tunggu {wait}s", flush=True)
            time.sleep(wait)
        else:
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
        print(f"    {slug}/{etype} +{len(evs)} got={STATS['rows']} calls={STATS['calls']}", flush=True)
        cursor = data.get("next")
        if not cursor or not evs:
            return bool(evs)


def sync_done(path, done_path):
    """Tandai hari yang sudah ada di CSV sebagai selesai, kecuali 2 hari terbaru.

    Melindungi dari marker yang hilang karena proses terhenti di tengah hari.
    """
    if not os.path.exists(path) or os.path.getsize(path) == 0:
        return
    days = sorted({r["ts_utc"][:10] for r in csv.DictReader(open(path))
                   if r.get("ts_utc")})
    for d in days[:-2]:
        with open(done_path, "a") as df:
            df.write(d + "\n")


def main():
    slugs = sys.argv[1].split(",")
    days = int(sys.argv[2])
    end = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
    start = end - timedelta(days=days)
    print(f"probe {len(slugs)} collections x {days} days", flush=True)

    for slug in slugs:
        path = os.path.join(OUT, f"{slug}.csv")
        done_path = os.path.join(DONE, f"{slug}.txt")
        sync_done(path, done_path)
        done = set()
        if os.path.exists(done_path):
            done = {l.strip() for l in open(done_path) if l.strip()}
        mode = "a" if os.path.exists(path) and os.path.getsize(path) > 0 else "w"
        with open(path, mode, newline="") as f, open(done_path, "a") as df:
            w = csv.DictWriter(f, fieldnames=FIELDS)
            if mode == "w":
                w.writeheader()
            t = start
            while t < end:
                nxt = t + timedelta(days=1)
                if t.date().isoformat() in done:
                    t = nxt
                    continue
                got = False
                for etype in ("sale", "listing"):
                    got |= pull(slug, etype, int(t.timestamp()), int(nxt.timestamp()), w)
                if not got:
                    STATS["empty_days"] += 1
                f.flush()
                df.write(t.date().isoformat() + "\n")
                df.flush()
                t = nxt
                print(f"  {slug} {t.date()} rows={STATS['rows']} calls={STATS['calls']}", flush=True)

    json.dump(STATS, open(os.path.join(ROOT, "manifest.json"), "w"), indent=2)
    print("DONE", STATS, flush=True)


if __name__ == "__main__":
    import urllib.parse
    main()
