#!/usr/bin/env python3
"""Real search demand, for free: autocomplete suggestions from Google and DuckDuckGo.

Autocomplete only shows phrases many people actually type, so a topic whose wording appears here has real
demand. Use it to pick and phrase the title, the h2s and the FAQ questions.

    python3 -I _daily-guides/suggest.py "how to remember to water"            # English (US)
    python3 -I _daily-guides/suggest.py --lang tr "telefonum doldu"            # Turkish (TR)
    python3 -I _daily-guides/suggest.py --expand "plant care app"              # also "<seed> a…z" and question prefixes

Sends only the seed phrase (no personal data). Waits ~1 s between requests; stop if you get errors.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.parse
import urllib.request

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Safari/605.1.15"
QWORDS = {
    "en": ["how to", "why", "what", "best", "can i", "is it", "app to", "how often"],
    "tr": ["nasıl", "neden", "ne", "en iyi", "nedir", "uygulama", "ne yapmalıyım"],
    "es": ["cómo", "por qué", "qué", "mejor", "app para"],
}
GL = {"en": "us", "tr": "tr", "es": "es"}


def _get(url: str) -> object:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=10) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def google(q: str, lang: str) -> list[str]:
    url = ("https://suggestqueries.google.com/complete/search?client=firefox&hl=%s&gl=%s&q=%s"
           % (lang, GL.get(lang, "us"), urllib.parse.quote(q)))
    try:
        data = _get(url)
        return [s for s in data[1]] if isinstance(data, list) and len(data) > 1 else []
    except Exception as e:  # network or format issue: report and continue
        print(f"  ! google: {e}", file=sys.stderr)
        return []


def ddg(q: str, lang: str) -> list[str]:
    url = "https://duckduckgo.com/ac/?type=list&kl=%s&q=%s" % (
        {"en": "us-en", "tr": "tr-tr", "es": "es-es"}.get(lang, "wt-wt"), urllib.parse.quote(q))
    try:
        data = _get(url)
        return [s for s in data[1]] if isinstance(data, list) and len(data) > 1 else []
    except Exception as e:
        print(f"  ! duckduckgo: {e}", file=sys.stderr)
        return []


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("seeds", nargs="+")
    ap.add_argument("--lang", default="en", choices=["en", "tr", "es"])
    ap.add_argument("--expand", action="store_true", help="also query question prefixes and seed + a..z")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    out: dict[str, list[str]] = {}
    for seed in a.seeds:
        queries = [seed]
        if a.expand:
            queries += [f"{w} {seed}" for w in QWORDS[a.lang]] + [f"{seed} {c}" for c in "abcdefghiklmnoprstw"]
        found: list[str] = []
        for q in queries:
            for s in google(q, a.lang) + ddg(q, a.lang):
                s = s.strip()
                if s and s not in found:
                    found.append(s)
            time.sleep(1.0)
        out[seed] = found
    if a.json:
        print(json.dumps(out, ensure_ascii=False, indent=1))
    else:
        for seed, found in out.items():
            print(f"# {seed}  ({len(found)} suggestions)")
            for s in found:
                print(f"  {s}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
