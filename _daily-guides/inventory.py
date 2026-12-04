#!/usr/bin/env python3
"""What already exists, so a new guide never repeats a topic.

Reads every app's sitemap.xml (plus the hub's) and each listed page's <title>, and the daily ledger
(_daily-guides/ledger.jsonl: topics, target queries and companions of automated guides).

    python3 -I _daily-guides/inventory.py MULA            # one app: existing guide-like pages + ledger rows
    python3 -I _daily-guides/inventory.py --all --brief   # every app, titles only
    python3 -I _daily-guides/inventory.py --ledger        # automated guides so far (newest first)
    python3 -I _daily-guides/inventory.py --companions    # how often each app was featured as a companion
"""
from __future__ import annotations

import argparse
import collections
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SITE = "https://guledaaydemir.github.io"
LEDGER = HERE / "ledger.jsonl"
GUIDE_HINTS = ("/guides/", "/guide/", "/rehber/", "/guias/", "/compare/", "/for/", "/journal/", "/recipes/",
               "-ideas/", "-captions/", "/big-3-method/", "/role-based-planning/", "/camera-roll-reset/",
               "box-breathing-timer", "/practices/", "/meditations/", "/story/")


def apps() -> list[dict]:
    return [json.loads(p.read_text("utf-8")) for p in sorted((HERE / "apps").glob("*.json"))]


def ledger() -> list[dict]:
    if not LEDGER.exists():
        return []
    rows = []
    for line in LEDGER.read_text("utf-8").splitlines():
        line = line.strip()
        if line:
            rows.append(json.loads(line))
    return rows


def url_to_file(url: str) -> Path | None:
    if not url.startswith(SITE):
        return None
    path = url[len(SITE):]
    p = REPO / path.lstrip("/")
    if path.endswith("/"):
        p = p / "index.html"
    return p if p.exists() else None


def title_of(p: Path) -> str:
    try:
        m = re.search(r"<title>(.*?)</title>", p.read_text("utf-8", "replace"), re.S | re.I)
        return html.unescape(m.group(1).strip()) if m else ""
    except Exception:
        return ""


def sitemap_urls(sitemap: Path) -> list[str]:
    if not sitemap.exists():
        return []
    return re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", sitemap.read_text("utf-8", "replace"))


def pages_for(app: dict) -> list[tuple[str, str]]:
    site = app["site"].strip("/")
    out = []
    for url in sitemap_urls(REPO / site / "sitemap.xml"):
        if not any(h in url for h in GUIDE_HINTS):
            continue
        f = url_to_file(url)
        out.append((url, title_of(f) if f else "(file not found)"))
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("app", nargs="?")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--brief", action="store_true")
    ap.add_argument("--ledger", action="store_true")
    ap.add_argument("--companions", action="store_true")
    a = ap.parse_args()
    rows = ledger()
    if a.ledger:
        for r in reversed(rows):
            print(f"{r.get('date')}  {r.get('app'):<10} {r.get('lang', 'en')}  {r.get('title')}\n"
                  f"    {r.get('url')}\n    queries: {', '.join(r.get('queries', []))}"
                  f"  | companions: {', '.join(r.get('companions', [])) or '-'}  | format: {r.get('format', '-')}")
        return 0
    if a.companions:
        c = collections.Counter(x for r in rows for x in r.get("companions", []))
        p = collections.Counter(r.get("app") for r in rows)
        for k in sorted({*c, *p}):
            print(f"{k:<11} primary {p.get(k, 0):>3}   companion {c.get(k, 0):>3}")
        return 0
    chosen = apps() if a.all or not a.app else [x for x in apps() if x["key"].lower() == a.app.lower()]
    if not chosen:
        print(f"unknown app {a.app}", file=sys.stderr)
        return 2
    for app in chosen:
        pages = pages_for(app)
        print(f"## {app['key']}  ({len(pages)} guide-like pages in sitemap)")
        for url, title in pages:
            print(f"  {title}" if a.brief else f"  {title}\n    {url}")
        mine = [r for r in rows if r.get("app") == app["key"]]
        if mine:
            print(f"  -- automated guides for {app['key']} ({len(mine)}):")
            for r in mine:
                print(f"  {r.get('date')} {r.get('title')}  [queries: {', '.join(r.get('queries', []))}]")
        feat = [r for r in rows if app["key"] in r.get("companions", [])]
        if feat and not a.brief:
            print(f"  -- featured as companion in {len(feat)} guides (last: {feat[-1].get('date')})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
