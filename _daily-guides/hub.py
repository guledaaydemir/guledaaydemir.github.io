#!/usr/bin/env python3
"""Refresh the hub from the ledger: 'New guides' cards on /guides/ (EN) and /tr/rehber/ (TR),
a 'Latest guides' list in the root /llms.txt, and the Atom feed /guides/latest.xml.

Each block sits between <!-- daily-guides:latest:start --> and <!-- daily-guides:latest:end --> markers;
everything outside the markers is left alone. Safe to run any number of times.

    python3 -I _daily-guides/hub.py            # rewrite the blocks + feed
    python3 -I _daily-guides/hub.py --check    # exit 1 if a marker is missing
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SITE = "https://guledaaydemir.github.io"
START, END = "<!-- daily-guides:latest:start -->", "<!-- daily-guides:latest:end -->"
CARDS = 9          # cards per hub page
LLMS_ITEMS = 40    # entries in /llms.txt
FEED_ITEMS = 60


def rows() -> list[dict]:
    p = HERE / "ledger.jsonl"
    if not p.exists():
        return []
    out = [json.loads(x) for x in p.read_text("utf-8").splitlines() if x.strip()]
    return sorted(out, key=lambda r: (r.get("date", ""), r.get("app", "")), reverse=True)


def apps() -> dict[str, dict]:
    return {json.loads(p.read_text("utf-8"))["key"]: json.loads(p.read_text("utf-8"))
            for p in (HERE / "apps").glob("*.json")}


def rel(url: str) -> str:
    return url[len(SITE):] if url.startswith(SITE) else url


def esc(s: str) -> str:
    return html.escape(s or "", quote=True)


def card(r: dict, lang: str, A: dict) -> str | None:
    url = (r.get("urls") or {}).get(lang)
    if not url:
        return None
    a = A.get(r["app"], {})
    title = (r.get("titles") or {}).get(lang) or r.get("title", "")
    desc = (r.get("descriptions") or {}).get(lang) or ""
    icon = a.get("icon", "/apple-touch-icon.png")
    return (f'        <a class="link-card" href="{esc(rel(url))}"><img src="{esc(icon)}" width="40" height="40" alt="" '
            f'loading="lazy"><div><strong>{esc(title)}</strong><span>{esc(desc)}</span></div></a>')


def section(lang: str, R: list[dict], A: dict) -> str:
    cards = [c for c in (card(r, lang, A) for r in R) if c][:CARDS]
    if not cards:
        return f"{START}\n{END}"
    if lang == "tr":
        sid, h2, p = "yeni", "Yeni rehberler", "Her gün yeni, uygulamalar arası pratik rehberler."
    else:
        sid, h2, p = "new", "New guides", "Fresh, practical guides, added every day across the apps."
    return (f'{START}\n    <section id="{sid}" aria-labelledby="{sid}-title" style="padding-top:20px">\n'
            f'      <h2 id="{sid}-title">{h2}</h2>\n      <p class="muted">{p}</p>\n'
            f'      <div class="grid three">\n' + "\n".join(cards) + "\n      </div>\n    </section>\n    " + END)


def llms_block(R: list[dict], A: dict) -> str:
    lines = [START, "## Latest guides (newest first)", ""]
    n = 0
    for r in R:
        for lang in ("en", "tr", "es"):
            url = (r.get("urls") or {}).get(lang)
            if not url or n >= LLMS_ITEMS:
                continue
            title = (r.get("titles") or {}).get(lang) or r.get("title", "")
            desc = (r.get("descriptions") or {}).get(lang) or ""
            apps_ = ", ".join([A.get(r["app"], {}).get("name", r["app"])] +
                              [A.get(c, {}).get("name", c) for c in r.get("companions", [])])
            lines.append(f"- [{title}]({url}) ({lang}, {r.get('date')}; apps: {apps_}): {desc}")
            n += 1
    lines.append(END)
    return "\n".join(lines)


def replace_block(path: Path, block: str) -> bool:
    s = path.read_text("utf-8")
    if START not in s or END not in s:
        print(f"! markers missing in {path.relative_to(REPO)}", file=sys.stderr)
        return False
    new = re.sub(re.escape(START) + r".*?" + re.escape(END), lambda m: block, s, count=1, flags=re.S)
    if new != s:
        path.write_text(new, "utf-8")
        print(f"updated {path.relative_to(REPO)}")
    return True


def feed(R: list[dict], A: dict) -> str:
    now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0).isoformat()
    entries = []
    for r in R:
        for lang in ("en", "tr", "es"):
            url = (r.get("urls") or {}).get(lang)
            if not url or len(entries) >= FEED_ITEMS:
                continue
            title = (r.get("titles") or {}).get(lang) or r.get("title", "")
            desc = (r.get("descriptions") or {}).get(lang) or ""
            d = r.get("date", now[:10])
            cats = "".join(f'<category term="{esc(A.get(k, {}).get("name", k))}"/>'
                           for k in [r["app"], *r.get("companions", [])])
            entries.append(
                f"  <entry>\n    <title>{esc(title)}</title>\n    <link rel=\"alternate\" hreflang=\"{lang}\" href=\"{esc(url)}\"/>\n"
                f"    <id>{esc(url)}</id>\n    <published>{d}T07:00:00Z</published>\n    <updated>{d}T07:00:00Z</updated>\n"
                f"    <summary>{esc(desc)}</summary>\n    {cats}\n  </entry>")
    return ('<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
            '  <title>New guides from Gül Eda Aydemir\'s iPhone apps</title>\n'
            f'  <link rel="alternate" href="{SITE}/guides/"/>\n  <link rel="self" href="{SITE}/guides/latest.xml"/>\n'
            f'  <id>{SITE}/guides/latest.xml</id>\n  <updated>{now}</updated>\n'
            '  <author><name>Gül Eda Aydemir</name></author>\n' + "\n".join(entries) + "\n</feed>\n")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args()
    R, A = rows(), apps()
    targets = [(REPO / "guides/index.html", section("en", R, A)),
               (REPO / "tr/rehber/index.html", section("tr", R, A)),
               (REPO / "llms.txt", llms_block(R, A))]
    if a.check:
        ok = all(START in p.read_text("utf-8") and END in p.read_text("utf-8") for p, _ in targets)
        print("markers ok" if ok else "markers missing")
        return 0 if ok else 1
    ok = all([replace_block(p, b) for p, b in targets])
    (REPO / "guides/latest.xml").write_text(feed(R, A), "utf-8")
    print("wrote guides/latest.xml")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
