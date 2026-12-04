#!/usr/bin/env python3
"""Cross-app cards: show another app (icon, name, one line, App Store link, optional real screenshot)
inside any guide on this site, whatever generator or hand-written layout the guide uses.

Data comes from _daily-guides/apps/<KEY>.json (one profile per app). Markup uses inline styles only,
so it renders on every app site (light or dark) without touching that site's CSS.

Tokens (usable in generator bodies and in hand-written HTML, each on its own line):
    [[app:MULA]]                         card: icon, name, one line, App Store + guides links
    [[app:MULA|today]]                   card plus the screenshot with id "today" from MULA's profile
    [[app:MULA|today|Custom caption]]    same, with your caption
    [[appshot:MULA|today|Caption]]       just the screenshot figure (with a small icon + name line)

Python use (generators):
    sys.path.insert(0, <repo>/_daily-guides); import xapp
    html = xapp.expand(html, lang="en", source="PETO")
    mentions = xapp.mentions_jsonld(xapp.keys_in(body))   # for Article JSON-LD "mentions"

CLI (hand-written pages):
    python3 -I _daily-guides/xapp.py card MULA --lang en --shot today --source PETO
    python3 -I _daily-guides/xapp.py expand path/to/page.html --lang tr --source ATHA   (in place)
    python3 -I _daily-guides/xapp.py jsonld MULA solora
    python3 -I _daily-guides/xapp.py list            (apps and their screenshot ids)
"""
from __future__ import annotations

import argparse
import html as _html
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
APPS_DIR = HERE / "apps"
SITE = "https://guledaaydemir.github.io"
PT = "128720446"  # App Store provider token, same for all of the developer's apps

TOKEN_RE = re.compile(r"\[\[(app|appshot):([A-Za-z0-9._-]+)(?:\|([^|\]]*))?(?:\|([^\]]*))?\]\]")

LABELS = {
    "en": {"store": "Download on the App Store", "guides": "{name} guides", "icon": "{name} app icon",
           "aria": "App: {name}"},
    "tr": {"store": "App Store'dan indir", "guides": "{name} rehberleri", "icon": "{name} uygulama simgesi",
           "aria": "Uygulama: {name}"},
    "es": {"store": "Descargar en el App Store", "guides": "Guías de {name}", "icon": "Icono de la app {name}",
           "aria": "App: {name}"},
}

_cache: dict[str, dict] = {}


def _norm(key: str) -> str:
    return key.strip().lower()


def load_all() -> dict[str, dict]:
    if not _cache:
        for p in sorted(APPS_DIR.glob("*.json")):
            try:
                data = json.loads(p.read_text(encoding="utf-8"))
                _cache[_norm(data["key"])] = data
            except (json.JSONDecodeError, KeyError) as e:
                raise SystemExit(f"xapp: bad app profile {p.name}: {e}")
    return _cache


def app(key: str) -> dict:
    apps = load_all()
    k = _norm(key)
    if k not in apps:
        raise KeyError(f"unknown app '{key}'. Known: {', '.join(a['key'] for a in apps.values())}")
    return apps[k]


def _pick(d, lang: str, fallback: str = "en"):
    if isinstance(d, dict):
        return d.get(lang) or d.get(fallback) or next(iter(d.values()), "")
    return d or ""


def store_url(a: dict, lang: str, source: str | None = None) -> str:
    # Apple's campaign-link form; no storefront, so every visitor lands in their own country's store
    ct = f"dg-{_norm(source or 'hub')}-{_norm(a['key'])}".replace(".", "")[:30]
    return f"https://apps.apple.com/app/apple-store/id{a['store_id']}?pt={PT}&ct={ct}&mt=8"


def _shot(a: dict, shot_id: str, lang: str) -> dict:
    shots = a.get("shots", {})
    if shot_id not in shots:
        raise KeyError(f"{a['key']} has no screenshot '{shot_id}'. Ids: {', '.join(shots)}")
    s = dict(shots[shot_id])
    s["src"] = (s.get("lang_src") or {}).get(lang, s["src"])
    s["alt_text"] = _pick(s.get("alt", ""), lang)
    s["caption_text"] = _pick(s.get("caption", ""), lang)  # optional short caption; none = no figcaption
    return s


def _esc(s: str) -> str:
    return _html.escape(s, quote=True)


def _figure(a: dict, s: dict, caption: str | None, lang: str, standalone: bool) -> str:
    w, h = s.get("w"), s.get("h")
    disp_w = 240
    disp_h = round(disp_w * h / w) if w and h else None
    size = f' width="{disp_w}" height="{disp_h}"' if disp_h else ""
    cap = caption if caption else s["caption_text"]
    head = ""
    if standalone:
        name = _esc(a["name"])
        head = (f'<span style="display:flex;align-items:center;gap:8px;margin:0 0 8px;font-weight:600;font-size:.95em">'
                f'<img src="{_esc(a["icon"])}" alt="{_esc(LABELS[lang]["icon"].format(name=a["name"]))}" width="24" height="24" '
                f'loading="lazy" style="width:24px;height:24px;border-radius:6px;margin:0">{name}</span>')
    return (f'<figure class="xapp-shot" style="margin:0;flex:0 1 240px;max-width:240px">{head}'
            f'<img src="{_esc(s["src"])}" alt="{_esc(s["alt_text"])}"{size} loading="lazy" decoding="async" '
            f'style="display:block;width:100%;height:auto;border-radius:22px;border:1px solid rgba(127,127,127,.25);margin:0">'
            + (f'<figcaption style="margin-top:8px;font-size:.85em;line-height:1.4;opacity:.8">{_esc(cap)}</figcaption>'
               if cap else "") + '</figure>')


def card(key: str, lang: str = "en", shot: str | None = None, caption: str | None = None,
         source: str | None = None) -> str:
    lang = lang if lang in LABELS else "en"
    a = app(key)
    L = LABELS[lang]
    name = a["name"]
    store_name = _pick(a.get("store_name", name), lang)
    tagline = _pick(a.get("tagline", ""), lang)
    guides = _pick(a.get("guides", {}), lang) or a.get("site", "/")
    info = (
        f'<div style="display:flex;gap:14px;align-items:flex-start;flex:1 1 260px;min-width:0">'
        f'<img src="{_esc(a["icon"])}" alt="{_esc(L["icon"].format(name=name))}" width="64" height="64" loading="lazy" decoding="async" '
        f'style="width:64px;height:64px;border-radius:15px;flex:none;margin:0;box-shadow:0 1px 3px rgba(0,0,0,.18)">'
        f'<div style="min-width:0">'
        f'<p style="margin:0 0 2px;font-weight:700;line-height:1.3">{_esc(store_name)}</p>'
        f'<p style="margin:0 0 8px;font-size:.93em;line-height:1.45;opacity:.85">{_esc(tagline)}</p>'
        f'<p style="margin:0;font-size:.93em;line-height:1.5">'
        f'<a href="{_esc(store_url(a, lang, source))}" rel="noopener">{_esc(L["store"])}</a>'
        f' · <a href="{_esc(guides)}">{_esc(L["guides"].format(name=name))}</a></p>'
        f'</div></div>'
    )
    fig = _figure(a, _shot(a, shot, lang), caption, lang, standalone=False) if shot else ""
    return (f'<aside class="xapp" data-app="{_esc(a["key"])}" aria-label="{_esc(L["aria"].format(name=name))}" '
            f'style="display:flex;flex-wrap:wrap;gap:18px;align-items:center;margin:28px 0;padding:16px 18px;'
            f'border:1px solid rgba(127,127,127,.3);border-radius:20px;max-width:680px">'
            f'{info}{fig}</aside>')


def shot_figure(key: str, shot: str, caption: str | None = None, lang: str = "en") -> str:
    lang = lang if lang in LABELS else "en"
    a = app(key)
    return (f'<div class="xapp xapp-only-shot" data-app="{_esc(a["key"])}" style="margin:28px 0;display:flex">'
            f'{_figure(a, _shot(a, shot, lang), caption, lang, standalone=True)}</div>')


def expand(text: str, lang: str = "en", source: str | None = None) -> str:
    """Replace every [[app:...]] / [[appshot:...]] token. A token alone inside <p>…</p> loses the <p>."""
    def repl(m: re.Match) -> str:
        kind, key, a3, a4 = m.group(1), m.group(2), m.group(3), m.group(4)
        a3 = (a3 or "").strip() or None
        a4 = (a4 or "").strip() or None
        if kind == "app":
            return card(key, lang=lang, shot=a3, caption=a4, source=source)
        if not a3:
            raise ValueError(f"[[appshot:{key}]] needs a screenshot id")
        return shot_figure(key, a3, a4, lang=lang)

    # never touch comments, scripts (JSON-LD), styles or <head>; unwrap a <p …> that holds only a token
    parts = re.split(r"(<!--.*?-->|<script\b.*?</script>|<style\b.*?</style>|<head\b.*?</head>)", text, flags=re.S | re.I)
    for i in range(0, len(parts), 2):
        seg = re.sub(r"<p\b[^>]*>\s*(\[\[(?:app|appshot):[^\]]+\]\])\s*</p>", r"\1", parts[i])
        parts[i] = TOKEN_RE.sub(repl, seg)
    return "".join(parts)


def keys_in(text: str) -> list[str]:
    seen: list[str] = []
    for m in TOKEN_RE.finditer(text):
        k = app(m.group(2))["key"]
        if k not in seen:
            seen.append(k)
    return seen


def mentions_jsonld(keys: list[str]) -> list[dict]:
    out = []
    for k in keys:
        a = app(k)
        out.append({
            "@type": "MobileApplication",
            "name": _pick(a.get("store_name", a["name"]), "en"),
            "operatingSystem": a.get("os", "iOS"),
            "applicationCategory": a.get("schema_category", "LifestyleApplication"),
            "url": SITE + a["site"],
            "sameAs": f"https://apps.apple.com/app/id{a['store_id']}",
        })
    return out


def _cli() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("card"); c.add_argument("key"); c.add_argument("--lang", default="en")
    c.add_argument("--shot"); c.add_argument("--caption"); c.add_argument("--source")
    s = sub.add_parser("shot"); s.add_argument("key"); s.add_argument("shot"); s.add_argument("--caption")
    s.add_argument("--lang", default="en")
    e = sub.add_parser("expand"); e.add_argument("files", nargs="+"); e.add_argument("--lang", default="en")
    e.add_argument("--source")
    j = sub.add_parser("jsonld"); j.add_argument("keys", nargs="+")
    sub.add_parser("list")
    args = ap.parse_args()
    if args.cmd == "card":
        print(card(args.key, args.lang, args.shot, args.caption, args.source))
    elif args.cmd == "shot":
        print(shot_figure(args.key, args.shot, args.caption, args.lang))
    elif args.cmd == "expand":
        for f in args.files:
            p = Path(f)
            before = p.read_text(encoding="utf-8")
            after = expand(before, args.lang, args.source)
            if after != before:
                p.write_text(after, encoding="utf-8")
                print(f"expanded {f}")
    elif args.cmd == "jsonld":
        print(json.dumps(mentions_jsonld(args.keys), ensure_ascii=False, indent=2))
    elif args.cmd == "list":
        for a in load_all().values():
            print(f"{a['key']:<11} {a['store_id']}  shots: {', '.join(a.get('shots', {}))}")
    return 0


if __name__ == "__main__":
    sys.exit(_cli())
