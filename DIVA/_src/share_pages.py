#!/usr/bin/env python3
"""Builds the pages shared CDs link to: /DIVA/cd/<id>/ (DIVA 1.2+).

    python3 DIVA/_src/share_pages.py [--app /Users/guledaaydemir/DIVA]

For every catalog CD and daily ritual it writes
    cd/<id>/index.html   a small page with the CD's cover, title and an App Store button.
                         With DIVA installed, iOS opens the CD in the app instead (universal link).
    cd/<id>/cover.jpg    1200x1200 cover, for link previews (og:image) in WhatsApp, Messages, etc.
    cd/<id>/pin.jpg      1000x1500 image Pinterest's "Pin It" link uses.
and adds DIVA's entry (paths /DIVA/cd/*) to /.well-known/apple-app-site-association,
next to SHOOTS' existing one.

The app links here only once FeatureFlags.shareLandingPages is switched on, after these
files are published. Nothing personal is on these pages: just the CD and DIVA.
"""
import argparse, html, json, os, sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SITE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # .../DIVA
ROOT = os.path.dirname(SITE)                                         # the github.io repo
ORIGIN = "https://guledaaydemir.github.io"
APP_ID = "6834858888"
TEAM_APP_ID = "JCJKGT3W6Q.com.guleda.DIVA"
PROVIDER = "128720446"
DIDOT = ("/System/Library/Fonts/Supplemental/Didot.ttc", 2)
SCRIPT = ("/System/Library/Fonts/Supplemental/SnellRoundhand.ttc", 2)


def store_link(source):
    campaign = f"share_{source}"[:40]
    return f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt={PROVIDER}&ct={campaign}&mt=8"


def art_path(app, name):
    folder = os.path.join(app, "DIVA", "Assets.xcassets", "Art", f"{name}.imageset")
    if not os.path.isdir(folder):
        return None
    for f in sorted(os.listdir(folder)):
        if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".heic")):
            return os.path.join(folder, f)
    return None


def square(img, side):
    w, h = img.size
    s = min(w, h)
    return img.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((side, side), Image.LANCZOS)


def pin_image(cover, title):
    W, H = 1000, 1500
    bg = cover.resize((W, W), Image.LANCZOS).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(40))
    shade = Image.new("RGB", (W, H), (23, 11, 22))
    bg = Image.blend(bg, shade, 0.55)
    art = square(cover, 820)
    mask = Image.new("L", art.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 819, 819], radius=56, fill=255)
    bg.paste(art, (90, 170), mask)
    d = ImageDraw.Draw(bg)
    f_title = ImageFont.truetype(SCRIPT[0], 86, index=SCRIPT[1])
    f_logo = ImageFont.truetype(DIDOT[0], 64, index=DIDOT[1])
    f_small = ImageFont.truetype(DIDOT[0], 34, index=DIDOT[1])
    d.text((W / 2, 95), "DIVA", font=f_logo, fill=(255, 92, 176), anchor="mm")
    d.text((W / 2, 1120), title.title(), font=f_title, fill=(255, 232, 243), anchor="mm")
    d.text((W / 2, 1250), "Affirmations & Self Love", font=f_small, fill=(255, 199, 229), anchor="mm")
    d.text((W / 2, 1310), "on the App Store", font=f_small, fill=(255, 199, 229), anchor="mm")
    return bg


PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} · DIVA: Affirmations &amp; Self Love</title>
<meta name="description" content="{desc}">
<meta property="og:type" content="music.album">
<meta property="og:site_name" content="DIVA">
<meta property="og:title" content="{title} · DIVA">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{origin}/DIVA/cd/{id}/cover.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="1200">
<meta property="og:url" content="{origin}/DIVA/cd/{id}/">
<meta name="twitter:card" content="summary_large_image">
<meta name="apple-itunes-app" content="app-id={app_id}, app-argument=diva-affirmations://cd/{id}">
<meta name="robots" content="noindex">
<link rel="canonical" href="{origin}/DIVA/">
<link rel="icon" href="/DIVA/assets/favicon-32.png">
<style>
:root {{ color-scheme: dark; }}
* {{ box-sizing: border-box; }}
body {{ margin: 0; min-height: 100vh; display: grid; place-items: center; font: 17px/1.5 -apple-system, system-ui, sans-serif;
  color: #FFE8F3; background: radial-gradient(120% 80% at 50% 0%, #6b0f45 0%, #281529 45%, #0b050b 100%); }}
main {{ width: min(420px, 100% - 40px); text-align: center; padding: 40px 0 56px; }}
.logo {{ font: 700 44px/1 Didot, "Bodoni 72", serif; letter-spacing: .02em; color: #FF5CB0; text-shadow: 0 0 18px rgba(255,20,147,.6); }}
.pill {{ display: inline-block; margin: 14px 0 26px; padding: 6px 14px; border: 1px solid rgba(255,255,255,.5); border-radius: 99px;
  font: 800 11px/1 -apple-system, sans-serif; letter-spacing: .18em; text-transform: uppercase; }}
.cover {{ width: 100%; aspect-ratio: 1; border-radius: 22px; object-fit: cover; box-shadow: 0 0 0 2px rgba(255,255,255,.7), 0 26px 60px -14px rgba(255,20,147,.75); }}
h1 {{ margin: 26px 0 4px; font: 400 40px/1.1 "Snell Roundhand", cursive; font-weight: 900; }}
p {{ margin: 0 0 26px; color: #FFC7E5; }}
.btn {{ display: block; padding: 16px 22px; border-radius: 18px; text-decoration: none; font-weight: 700; color: #fff;
  background: linear-gradient(180deg, #FF4FA8, #E0117F); box-shadow: inset 0 1px 0 rgba(255,255,255,.5), 0 16px 34px -12px rgba(255,20,147,1); }}
.btn.ghost {{ margin-top: 12px; background: rgba(255,232,243,.07); box-shadow: inset 0 0 0 1px rgba(255,232,243,.25); color: #FFE8F3; }}
small {{ display: block; margin-top: 22px; color: rgba(255,232,243,.6); font-size: 13px; }}
</style>
</head>
<body>
<main>
  <div class="logo">DIVA</div>
  <div class="pill" data-t="listening">Listening on DIVA</div>
  <img class="cover" src="cover.jpg" alt="{title}" width="1200" height="1200">
  <h1>{script}</h1>
  <p>{sub}</p>
  <a class="btn" id="store" href="{store}" data-t="get">Listen free on the App Store</a>
  <a class="btn ghost" href="diva-affirmations://cd/{id}" data-t="open">I have DIVA: open this CD</a>
  <small data-t="note">DIVA: Affirmations &amp; Self Love · spoken affirmation CDs for confidence, self-love and sleep.</small>
</main>
<script>
// The App Store link remembers which app the CD was shared from (utm_source).
(function () {{
  var q = new URLSearchParams(location.search), src = (q.get("utm_source") || "page").replace(/[^a-z0-9_]/gi, "").slice(0, 30);
  var store = "https://apps.apple.com/app/apple-store/id{app_id}?pt={provider}&ct=share_" + src + "&mt=8";
  document.getElementById("store").href = store;
  var t = {{
    tr: {{ listening: "DIVA'da dinleniyor", get: "App Store'da ücretsiz dinle", open: "DIVA bende var: bu CD'yi aç", note: "DIVA: Olumlamalar ve Öz Sevgi · özgüven, öz sevgi ve uyku için sesli olumlama CD'leri." }},
    es: {{ listening: "Sonando en DIVA", get: "Escúchalo gratis en la App Store", open: "Tengo DIVA: abrir este CD", note: "DIVA: afirmaciones y amor propio · CD de afirmaciones habladas para la confianza, el amor propio y el sueño." }}
  }}[(navigator.language || "en").slice(0, 2)];
  if (t) document.querySelectorAll("[data-t]").forEach(function (el) {{ if (t[el.dataset.t]) el.textContent = t[el.dataset.t]; }});
}})();
</script>
</body>
</html>
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--app", default="/Users/guledaaydemir/DIVA")
    args = ap.parse_args()
    catalog = json.load(open(os.path.join(args.app, "DIVA/Resources/ContentCatalog/seed_catalog.json")))
    entries = [(c["id"], c["cover"].get("art"), c["localizations"]["en"]) for c in catalog["cds"]]
    for r in catalog.get("rituals", []):
        text = r["localizations"]["en"]
        entries.append((f"ritual_{r['kind']}", r["cover"].get("art"), {"title": text.get("title", ""), "subtitle": text.get("subtitle", "")}))

    written = 0
    for cid, art, text in entries:
        src = art and art_path(args.app, art)
        if not src:
            print(f"skip {cid}: no cover art", file=sys.stderr)
            continue
        out = os.path.join(SITE, "cd", cid)
        os.makedirs(out, exist_ok=True)
        cover = Image.open(src).convert("RGB")
        square(cover, 1200).save(os.path.join(out, "cover.jpg"), "JPEG", quality=86, optimize=True, progressive=True)
        title = text.get("title", cid)
        pin_image(cover, title).save(os.path.join(out, "pin.jpg"), "JPEG", quality=84, optimize=True, progressive=True)
        sub = text.get("subtitle", "")
        desc = (sub + " " if sub else "") + "Listen on DIVA: Affirmations & Self Love."
        page = PAGE.format(
            title=html.escape(title), script=html.escape(title.title()), sub=html.escape(sub), desc=html.escape(desc),
            id=cid, origin=ORIGIN, app_id=APP_ID, provider=PROVIDER, store=html.escape(store_link("page"))
        )
        with open(os.path.join(out, "index.html"), "w", encoding="utf-8") as fh:
            fh.write(page)
        written += 1

    # Universal links: DIVA's CD pages open the app when it's installed.
    aasa_path = os.path.join(ROOT, ".well-known", "apple-app-site-association")
    aasa = json.load(open(aasa_path))
    details = [d for d in aasa["applinks"]["details"] if TEAM_APP_ID not in d.get("appIDs", [])]
    details.append({
        "appIDs": [TEAM_APP_ID],
        "appID": TEAM_APP_ID,
        "components": [{"/": "/DIVA/cd/*", "comment": "A shared DIVA CD opens in the app"}],
        "paths": ["/DIVA/cd/*"]
    })
    aasa["applinks"]["details"] = details
    with open(aasa_path, "w") as fh:
        json.dump(aasa, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    print(f"{written} CD pages written; apple-app-site-association updated")


if __name__ == "__main__":
    main()
