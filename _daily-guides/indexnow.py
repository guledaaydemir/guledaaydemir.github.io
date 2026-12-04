#!/usr/bin/env python3
"""Tell Bing (which feeds ChatGPT search and Copilot), Yandex, Seznam, Naver and Yep about new or changed
URLs right away, via the IndexNow protocol (https://www.indexnow.org/documentation).

The key file lives at the site root: /<KEY>.txt (its content is the key). Never delete or rename it.
Google does not use IndexNow; it reads the sitemaps listed in /robots.txt.

    python3 -I _daily-guides/indexnow.py URL [URL ...]          # waits until each URL is live, then submits
    python3 -I _daily-guides/indexnow.py --from-ledger 2026-12-05  # every URL of that day's ledger rows + hubs
    python3 -I _daily-guides/indexnow.py --dry-run ...

Only URLs on guledaaydemir.github.io are sent. Waits up to --wait seconds for GitHub Pages to deploy.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
HOST = "guledaaydemir.github.io"
SITE = f"https://{HOST}"
ENDPOINT = "https://api.indexnow.org/indexnow"
UA = "stasera-daily-guides/1.0 (+https://guledaaydemir.github.io/)"


def key() -> str:
    for p in REPO.glob("*.txt"):
        name = p.stem
        if len(name) == 32 and all(c in "0123456789abcdef" for c in name) and p.read_text().strip() == name:
            return name
    sys.exit("IndexNow key file (/<32 hex>.txt) not found at the repo root")


def status(url: str) -> int:
    req = urllib.request.Request(url, method="GET", headers={"User-Agent": UA, "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(req, timeout=15) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return 0


def wait_live(urls: list[str], wait: int) -> list[str]:
    deadline = time.time() + wait
    pending = list(urls)
    live: list[str] = []
    while pending and time.time() < deadline:
        for u in list(pending):
            if status(u) == 200:
                live.append(u)
                pending.remove(u)
        if pending:
            time.sleep(20)
    for u in pending:
        print(f"  not live after {wait}s, skipped: {u}")
    return live


def from_ledger(day: str) -> list[str]:
    urls: list[str] = []
    p = HERE / "ledger.jsonl"
    for line in (p.read_text("utf-8").splitlines() if p.exists() else []):
        if not line.strip():
            continue
        r = json.loads(line)
        if r.get("date") == day:
            urls += list((r.get("urls") or {}).values())
            urls += r.get("also_changed", [])
    if urls:
        urls += [f"{SITE}/guides/", f"{SITE}/tr/rehber/", f"{SITE}/guides/latest.xml", f"{SITE}/llms.txt"]
    return list(dict.fromkeys(urls))


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="*")
    ap.add_argument("--from-ledger", metavar="YYYY-MM-DD")
    ap.add_argument("--wait", type=int, default=600)
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    urls = list(a.urls) + (from_ledger(a.from_ledger) if a.from_ledger else [])
    urls = [u for u in dict.fromkeys(urls) if u.startswith(SITE + "/")]
    if not urls:
        print("nothing to submit")
        return 0
    k = key()
    if a.dry_run:
        print(json.dumps({"host": HOST, "key": k, "keyLocation": f"{SITE}/{k}.txt", "urlList": urls}, indent=1))
        return 0
    if wait_live([f"{SITE}/{k}.txt"], a.wait) == []:
        print("key file is not live yet; not submitting")
        return 1
    live = wait_live(urls, a.wait)
    if not live:
        return 1
    body = json.dumps({"host": HOST, "key": k, "keyLocation": f"{SITE}/{k}.txt", "urlList": live}).encode()
    req = urllib.request.Request(ENDPOINT, data=body, method="POST",
                                 headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            print(f"IndexNow: HTTP {r.status} for {len(live)} URL(s)")
            return 0
    except urllib.error.HTTPError as e:
        print(f"IndexNow: HTTP {e.code} {e.read()[:300]!r}")
        return 0 if e.code in (200, 202) else 1


if __name__ == "__main__":
    sys.exit(main())
