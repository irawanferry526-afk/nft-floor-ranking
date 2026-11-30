#!/usr/bin/env python3
"""Penyaring kohort: ambil kandidat ber-volume, saring dengan kriteria KOHORT.md.

Keluaran: kohort.csv (dengan metrik) dan kohort.txt (50 slug siap dipakai pull.args).
Semua kriteria dicatat agar bisa diaudit.
"""
import csv
import json
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
KEY = open(os.path.join(ROOT, "oskey.txt")).read().strip()
PACE = 1.6
TARGET = 50
PAGES = 25                      # 25 x 100 kandidat
ORDER = sys.argv[1] if len(sys.argv) > 1 else "thirty_day_volume"
OUT_CSV = f"kohort-{ORDER}.csv"
OUT_TXT = f"kohort-{ORDER}.txt"
OK_CATEGORIES = {"pfps", "art", "collectibles", "photography"}  # dibandingkan lowercase
MIN_FLOOR = 0.08                # ETH (~Rp 9 jt) — dilonggarkan sekali, dicatat di KOHORT.md
MIN_SALES_30D = 25              # ~180 per 90 hari
MIN_OWNERS = 50
STATS = {"calls": 0, "429": 0}


def get(url, tries=3):
    for a in range(tries):
        req = urllib.request.Request(url, headers={
            "x-api-key": KEY, "accept": "application/json", "User-Agent": "curl/8.5.0"})
        STATS["calls"] += 1
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                d = json.load(r)
            time.sleep(PACE)
            return d
        except urllib.error.HTTPError as e:
            if e.code == 429:
                STATS["429"] += 1
                wait = min(int(e.headers.get("Retry-After") or 15), 25)
                print(f"   429 tunggu {wait}s", flush=True)
                time.sleep(wait)
                continue
            time.sleep(PACE)
            return {}
        except Exception:
            time.sleep(PACE * 2)
    return {}


def normalise(name):
    return name.lower().split()[0].strip(".,'-") if name else ""


def main():
    cands, seen = [], set()
    for cat in ("pfps", "art", "collectibles", "photography"):
        nxt = None
        prev = None
        for p in range(PAGES):
            url = (f"https://api.opensea.io/api/v2/collections?limit=100&category={cat}"
                   f"&order_by={ORDER}&chain=ethereum")
            if nxt:
                url += "&next=" + urllib.parse.quote(nxt)
            d = get(url)
            rows = d.get("collections", [])
            nxt = d.get("next")
            for c in rows:
                if c["collection"] in seen:
                    continue
                seen.add(c["collection"])
                cands.append(c)
            print(f"kandidat: {len(cands)} ({cat} hal {p+1})", flush=True)
            if not rows or not nxt or nxt == prev:
                break
            prev = nxt

    accepted, rejected, families = [], [], set()
    for c in cands:
        if len(accepted) >= TARGET:
            break
        slug = c["collection"]
        if c.get("is_disabled") or c.get("is_nsfw"):
            rejected.append((slug, "disable/nsfw")); continue
        if (c.get("category") or "").lower() not in OK_CATEGORIES:
            rejected.append((slug, f"kategori {c.get('category')}")); continue
        fam = normalise(c.get("name"))
        if fam in families:
            rejected.append((slug, "derivatif")); continue

        stats = get(f"https://api.opensea.io/api/v2/collections/{slug}/stats")
        tot = stats.get("total", {})
        floor = tot.get("floor_price") or 0
        owners = tot.get("num_owners") or 0
        s30 = 0
        for iv in stats.get("intervals", []):
            if iv.get("interval") == "thirty_day":
                s30 = iv.get("sales", 0)
        print(f"  cek {slug} floor={floor} sales30={s30} cat={c.get('category')}", flush=True)
        if floor < MIN_FLOOR:
            rejected.append((slug, f"floor {floor}"))
            continue
        if s30 < MIN_SALES_30D:
            rejected.append((slug, f"sales30 {s30}")); continue
        if owners < MIN_OWNERS:
            rejected.append((slug, f"owner {owners}")); continue

        families.add(fam)
        accepted.append({"slug": slug, "name": c.get("name"), "category": c.get("category"),
                         "floor_eth": floor, "sales_30d": s30, "owners": owners,
                         "volume_total": tot.get("volume")})
        print(f"  DITERIMA {slug} floor={floor} sales30={s30} owners={owners}", flush=True)

    with open(os.path.join(ROOT, OUT_CSV), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(accepted[0].keys()) if accepted else ["slug"])
        w.writeheader(); w.writerows(accepted)
    with open(os.path.join(ROOT, OUT_TXT), "w") as f:
        f.write(",".join(a["slug"] for a in accepted))
    with open(os.path.join(ROOT, "kohort-ditolak.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["slug", "alasan"]); w.writerows(rejected)
    print(f"SELESAI: {len(accepted)} diterima, {len(rejected)} ditolak, calls={STATS['calls']} 429={STATS['429']}")


if __name__ == "__main__":
    main()
