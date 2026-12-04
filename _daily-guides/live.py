#!/usr/bin/env python3
"""Which apps are actually on the App Store right now (Apple's public iTunes lookup API).

The daily task writes guides only for apps that are enabled in their profile AND live on the store,
and uses only live apps as companions — so an app still in review is skipped until it launches.

    python3 -I _daily-guides/live.py              # table: key, enabled, live, store name
    python3 -I _daily-guides/live.py --keys       # just the keys to write for today (enabled + live)
    python3 -I _daily-guides/live.py --fix-robots # add missing Sitemap lines to /robots.txt for live apps
    python3 -I _daily-guides/live.py --sync-names # copy current App Store names (US/TR/ES storefronts) into profiles
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SITE = "https://guledaaydemir.github.io"


def lookup(store_id: str) -> dict | None:
    for cc in ("us", "tr", "gb"):
        url = f"https://itunes.apple.com/lookup?id={store_id}&country={cc}"
        for attempt in range(2):
            try:
                with urllib.request.urlopen(url, timeout=15) as r:
                    res = json.loads(r.read()).get("results", [])
                if res:
                    return res[0]
                break
            except Exception:
                time.sleep(2)
    return None


def status() -> list[tuple[dict, bool, str]]:
    out = []
    for p in sorted((HERE / "apps").glob("*.json")):
        a = json.loads(p.read_text("utf-8"))
        r = lookup(a["store_id"])
        out.append((a, r is not None, (r or {}).get("trackName", "")))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--keys", action="store_true")
    ap.add_argument("--fix-robots", action="store_true")
    ap.add_argument("--sync-names", action="store_true")
    a = ap.parse_args()
    rows = status()
    if a.keys:
        print(" ".join(x["key"] for x, live, _ in rows if live and x.get("enabled", True)))
        return 0
    for x, live, name in rows:
        print(f"{x['key']:<11} enabled={str(x.get('enabled', True)).lower():<5} live={str(live).lower():<5} {name}")
    if a.sync_names:
        for x, live, _ in rows:
            if not live:
                continue
            names = {}
            for lang, cc in (("en", "us"), ("tr", "tr"), ("es", "es")):
                try:
                    with urllib.request.urlopen(f"https://itunes.apple.com/lookup?id={x['store_id']}&country={cc}", timeout=15) as r:
                        res = json.loads(r.read()).get("results", [])
                    if res:
                        names[lang] = res[0]["trackName"]
                except Exception:
                    pass
            if names and names != x.get("store_name"):
                x["store_name"] = names
                p = HERE / "apps" / f"{x['key']}.json"
                p.write_text(json.dumps(x, ensure_ascii=False, indent=2) + "\n", "utf-8")
                print(f"store_name updated: {x['key']} {names}")
    if a.fix_robots:
        robots = REPO / "robots.txt"
        s = robots.read_text("utf-8")
        add = [f"Sitemap: {SITE}{x['site']}sitemap.xml" for x, live, _ in rows
               if live and x.get("enabled", True) and (REPO / x["site"].strip("/") / "sitemap.xml").exists()
               and f"{SITE}{x['site']}sitemap.xml" not in s]
        if add:
            robots.write_text(s.rstrip("\n") + "\n" + "\n".join(add) + "\n", "utf-8")
            print("robots.txt += " + ", ".join(add))
    return 0


if __name__ == "__main__":
    sys.exit(main())
