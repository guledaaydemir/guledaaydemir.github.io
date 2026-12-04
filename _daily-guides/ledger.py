#!/usr/bin/env python3
"""Append one validated row per published guide to _daily-guides/ledger.jsonl.

    python3 -I _daily-guides/ledger.py add '{"date":"2026-12-05","app":"MULA","format":"how-to",
        "queries":["how often to water a monstera"],"companions":["PETO","solora"],
        "urls":{"en":"https://guledaaydemir.github.io/MULA/guides/<slug>/","tr":"…","es":"…"},
        "titles":{"en":"…","tr":"…","es":"…"},"descriptions":{"en":"…","tr":"…","es":"…"},
        "also_changed":["https://guledaaydemir.github.io/MULA/guides/"]}'

Rejects rows whose URLs don't map to a file in this checkout, unknown apps, or duplicates (same URL).
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SITE = "https://guledaaydemir.github.io"
REQUIRED = ("date", "app", "format", "queries", "companions", "urls", "titles", "descriptions")


def file_for(url: str) -> Path:
    path = url[len(SITE):]
    return REPO / (path.lstrip("/") + ("index.html" if path.endswith("/") else ""))


def main() -> int:
    if len(sys.argv) != 3 or sys.argv[1] != "add":
        print(__doc__)
        return 2
    row = json.loads(sys.argv[2])
    missing = [k for k in REQUIRED if k not in row]
    if missing:
        sys.exit(f"missing keys: {missing}")
    keys = {json.loads(p.read_text('utf-8'))["key"] for p in (HERE / "apps").glob("*.json")}
    for k in [row["app"], *row["companions"]]:
        if k not in keys:
            sys.exit(f"unknown app key {k!r}; known: {sorted(keys)}")
    if "en" not in row["urls"] and not row["urls"]:
        sys.exit("urls is empty")
    for lang, url in row["urls"].items():
        if not url.startswith(SITE + "/"):
            sys.exit(f"{lang} url must start with {SITE}/")
        if not file_for(url).exists():
            sys.exit(f"no file for {url} (expected {file_for(url).relative_to(REPO)})")
        if lang not in row["titles"] or lang not in row["descriptions"]:
            sys.exit(f"titles/descriptions need a '{lang}' entry")
    ledger = HERE / "ledger.jsonl"
    existing = ledger.read_text("utf-8") if ledger.exists() else ""
    for url in row["urls"].values():
        if f'"{url}"' in existing:
            sys.exit(f"already in ledger: {url}")
    with ledger.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(f"ledger += {row['app']} {row['urls'].get('en') or next(iter(row['urls'].values()))}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
