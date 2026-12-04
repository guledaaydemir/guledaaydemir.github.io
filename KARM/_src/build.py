#!/usr/bin/env python3
"""Builds the KARM website (EN / TR / ES) as static HTML for GitHub Pages, under /KARM/.

    python3 -I KARM/_src/assets.py     # first, when the game's art or the screenshots changed
    python3 -I KARM/_src/build.py      # pages, social cards, sitemap.xml, llms.txt, llms-full.txt, css/js

Copy lives in _src/content/{en,tr,es}.py, guides in _src/guides/*.py (see guides/FORMAT.md), app facts in
_src/FACTS.md, demo card texts in _src/content/cards.json. Never hand-edit the generated HTML. Cross-app cards
([[app:KEY]] tokens) come from _daily-guides/xapp.py and the profiles in _daily-guides/apps/.

The site is NOT linked from the main guledaaydemir.github.io pages yet (no entry in the root sitemap/llms.txt).
Note: the public repo guledaaydemir/KARM currently serves /KARM/privacypolicy.html as a GitHub Pages project site,
which takes precedence over this folder. Disable Pages on that repo (or delete it) when this site goes live;
/KARM/privacypolicy.html is generated here too, so the App Store privacy URL keeps working.
"""
import glob, hashlib, html, json, os, re, runpy, shutil, sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

SRC = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(SRC)
sys.dont_write_bytecode = True   # no __pycache__ left in _daily-guides
sys.path.insert(0, os.path.join(os.path.dirname(SITE), "_daily-guides"))
import xapp  # cross-app cards: [[app:KEY]], [[app:KEY|shot]], [[appshot:KEY|shot|caption]]
ORIGIN = "https://guledaaydemir.github.io"
BASE = "/KARM/"
A = BASE + "assets/"
APP_ID = "6839622757"     # KARM: Tarot Spreads (App Store Connect Apple ID)
PT = "128720446"          # provider token used on the other app sites
EMAIL = "solostaseraofficial@gmail.com"
AUTHOR = "Gül Eda Aydemir"
TODAY = "2026-11-28"
LANGS = ["en", "tr", "es"]
APP_LANGS = ["en", "tr"]
LOCALE = {"en": "en_US", "tr": "tr_TR", "es": "es_ES"}

PATHS = {
    "home": {"en": "", "tr": "tr/", "es": "es/"},
    "about": {"en": "about/", "tr": "tr/hakkinda/", "es": "es/acerca-de/"},
    "guides": {"en": "guides/", "tr": "tr/rehber/", "es": "es/guias/"},
    "faq": {"en": "faq/", "tr": "tr/sss/", "es": "es/preguntas-frecuentes/"},
    "support": {"en": "support/", "tr": "tr/destek/", "es": "es/soporte/"},
    "privacy": {"en": "privacy/", "tr": "tr/gizlilik/", "es": "es/privacidad/"},
    "terms": {"en": "terms/", "tr": "tr/kosullar/", "es": "es/terminos/"},
}
GUIDE_DIR = {"en": "guides/", "tr": "tr/rehber/", "es": "es/guias/"}
HINT = {"en": "This site is also in English", "tr": "Bu site Türkçe de var", "es": "Esta web también está en español"}

C = {l: runpy.run_path(os.path.join(SRC, "content", l + ".py"))["T"] for l in LANGS}
CARDS = json.load(open(os.path.join(SRC, "content", "cards.json"), encoding="utf-8"))
GUIDES = sorted((runpy.run_path(p)["GUIDE"] for p in glob.glob(os.path.join(SRC, "guides", "*.py"))), key=lambda g: g["order"])
for g in GUIDES:
    PATHS[g["id"]] = {l: GUIDE_DIR[l] + g[l]["slug"] + "/" for l in LANGS}
GUIDE_IDS = {g["id"] for g in GUIDES}

e = lambda s: html.escape(str(s), quote=True)
strip = lambda s: re.sub(r"\s+", " ", re.sub("<[^>]+>", " ", s)).strip()
LINK = re.compile(r"\{\{link:([a-z0-9-]+)\}\}")


def url(page, lang, absolute=False):
    if page == "demo":
        return url("home", lang, absolute) + "#demo"
    u = BASE + PATHS[page][lang]
    return ORIGIN + u if absolute else u


def store(lang, place):
    return f"https://apps.apple.com/app/apple-store/id{APP_ID}?pt={PT}&ct=web-karm-{lang}-{place}&mt=8"


STORE_CANON = f"https://apps.apple.com/app/id{APP_ID}"

# ---------------------------------------------------------------- icons (inline SVG, gold line art)
ICONS = {
    "moon": '<path d="M15.5 3.5a8.5 8.5 0 1 0 5 13.7A7 7 0 0 1 15.5 3.5z"/>',
    "star": '<path d="M12 2.5l2.2 6.8h7.1l-5.7 4.2 2.2 6.8-5.8-4.2-5.8 4.2 2.2-6.8-5.7-4.2h7.1z"/>',
    "eye": '<path d="M2 12s3.6-6.5 10-6.5S22 12 22 12s-3.6 6.5-10 6.5S2 12 2 12z"/><circle cx="12" cy="12" r="3.2"/><path d="M12 2v1.6M12 20.4V22"/>',
    "candle": '<path d="M12 2.5c1.6 2 2 3.3 0 5-2-1.7-1.6-3 0-5z"/><rect x="8.5" y="9.5" width="7" height="11" rx="1"/><path d="M6 21h12"/>',
    "cards": '<rect x="3.5" y="5" width="9.5" height="15" rx="1.4" transform="rotate(-8 8 12)"/><rect x="11" y="4" width="9.5" height="15" rx="1.4" transform="rotate(8 16 11)"/><path d="M15.8 9.5l.9 1.9 2 .3-1.5 1.4.4 2-1.8-1-1.8 1 .4-2-1.5-1.4 2-.3z"/>',
    "book": '<path d="M3 5.5c3-1 6-1 9 1 3-2 6-2 9-1v13c-3-1-6-1-9 1-3-2-6-2-9-1z"/><path d="M12 6.5v13"/>',
    "crystal": '<circle cx="12" cy="10" r="6.5"/><path d="M8 19.5h8l-1.2-3h-5.6z"/><path d="M9.5 8.2a3 3 0 0 1 2.5-1.7"/>',
    "sun": '<circle cx="12" cy="12" r="4"/><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9l2.1 2.1M17 17l2.1 2.1M4.9 19.1L7 17M17 7l2.1-2.1"/>',
    "cross": '<rect x="9.5" y="3" width="5" height="8" rx=".8"/><rect x="9.5" y="13" width="5" height="8" rx=".8"/><rect x="2.5" y="9.5" width="6" height="5" rx=".8"/><rect x="15.5" y="9.5" width="6" height="5" rx=".8"/>',
    "key": '<circle cx="7.5" cy="12" r="4"/><path d="M11.5 12H21M17.5 12v3.5M20 12v2.5"/>',
    "mail": '<rect x="3" y="5.5" width="18" height="13" rx="1.5"/><path d="M3.5 6.5l8.5 7 8.5-7"/>',
}


def icon(name, size=28, cls="ico"):
    return (f'<svg class="{cls}" width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
            f'stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>')


APPLE = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="currentColor"><path d="M16.37 12.76c-.02-2.3 1.88-3.4 1.96-3.46-1.07-1.56-2.73-1.77-3.32-1.8-1.41-.14-2.76.84-3.47.84-.72 0-1.82-.82-3-.8-1.54.02-2.96.9-3.76 2.27-1.6 2.78-.41 6.9 1.15 9.16.76 1.1 1.67 2.34 2.86 2.3 1.15-.05 1.58-.74 2.97-.74 1.38 0 1.77.74 2.98.72 1.23-.02 2.01-1.12 2.76-2.23.87-1.28 1.23-2.52 1.25-2.58-.03-.01-2.4-.92-2.42-3.65zM14.1 6.02c.63-.77 1.06-1.83.94-2.89-.91.04-2.01.61-2.66 1.37-.58.67-1.09 1.75-.96 2.79 1.02.08 2.05-.52 2.68-1.27z"/></svg>')
ORN = '<svg class="orn" viewBox="0 0 240 20" aria-hidden="true"><path d="M0 10h96M144 10h96" stroke="currentColor" stroke-width=".8"/><path d="M120 1.5l2.2 6.3 6.3 2.2-6.3 2.2-2.2 6.3-2.2-6.3-6.3-2.2 6.3-2.2z" fill="currentColor"/><circle cx="102" cy="10" r="1.6" fill="currentColor"/><circle cx="138" cy="10" r="1.6" fill="currentColor"/><path d="M108 10a4 4 0 0 1 4-4M132 10a4 4 0 0 0-4-4" stroke="currentColor" fill="none" stroke-width=".8"/></svg>'


# ---------------------------------------------------------------- images
_dims = {}


def dims(rel):
    if rel not in _dims:
        with Image.open(os.path.join(SITE, rel.replace(BASE, "", 1))) as im:
            _dims[rel] = im.size
    return _dims[rel]


def shot_src(key, lang, w=720):
    rel = f"{A}img/shots/{lang}/{key}-{w}.webp"   # this language's capture when one exists; English otherwise
    if lang != "es" and os.path.exists(os.path.join(SITE, rel.replace(BASE, "", 1))):
        return rel
    return f"{A}img/shots/en/{key}-{w}.webp"


def shot_img(key, lang, alt, lazy=True, sizes="(max-width: 700px) 64vw, 300px"):
    s, b = shot_src(key, lang, 360), shot_src(key, lang, 720)
    w, h = dims(b)
    load = ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high"'
    return f'<img src="{b}" srcset="{s} 360w, {b} 720w" sizes="{sizes}" width="{w}" height="{h}" alt="{e(alt)}"{load}>'


def phone(key, lang, alt, cls="", lazy=True):
    return f'<div class="phone {cls}"><div class="screen">{shot_img(key, lang, alt, lazy)}</div></div>'


def card_img(name, alt="", cls="tcard", lazy=True, big=False):
    src = f"{A}img/cards/{name}{'-600' if big else ''}.webp"
    w, h = dims(src)
    load = ' loading="lazy" decoding="async"' if lazy else ""
    return f'<img class="{cls}" src="{src}" width="{w}" height="{h}" alt="{e(alt)}"{load}>'


def card_name(name, lang):
    return CARDS[lang][name]["name"] if name in CARDS[lang] else name.split("_", 2)[-1].replace("_", " ").title()


def store_badge(lang, place, cls="store"):
    t = C[lang]["badge"]
    return (f'<a class="{cls}" href="{e(store(lang, place))}" aria-label="{e(t["aria"])}">{APPLE}'
            f'<span>{e(t["top"])}<b>{e(t["big"])}</b></span></a>')


# ---------------------------------------------------------------- page frame
def head(lang, page, title, desc, og, og_alt, ld, og_type="website", canon_page=None):
    t = C[lang]
    canon = url(canon_page or page, lang, True)
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{url(page, l, True)}">' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{url(page, "en", True)}">'
    locs = "".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in LANGS if l != lang)
    og_url = ORIGIN + og
    return f"""<!DOCTYPE html>
<html lang="{lang}" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
{alts}
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">
<meta name="author" content="{AUTHOR}">
<meta name="theme-color" content="#100d18">
<meta name="color-scheme" content="dark">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="KARM">
<meta property="og:locale" content="{LOCALE[lang]}">{locs}
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_url}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(og_alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{og_url}">
<link rel="icon" type="image/png" sizes="32x32" href="{A}favicon-32.png">
<link rel="icon" type="image/png" sizes="48x48" href="{A}favicon-48.png">
<link rel="apple-touch-icon" href="{A}apple-touch-icon.png">
<link rel="preload" href="{A}fonts/cinzel.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{A}fonts/cormorant.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{A}karm.css?v={VER['css']}">
<link rel="alternate" type="text/plain" href="{BASE}llms.txt" title="{e(t['llms_title'])}">
<script>document.documentElement.className="js"</script>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>
</head>"""


NAV = ["about", "guides", "faq", "support"]


def header(lang, page):
    t = C[lang]
    cur = "guides" if page in GUIDE_IDS else page
    nav = "".join(f'<a href="{url(p, lang)}"{" aria-current=page" if cur == p else ""}>{e(t["nav"][p])}</a>' for p in NAV)
    langs = "".join(f'<a href="{url(page, l)}" hreflang="{l}" lang="{l}"{" aria-current=true" if l == lang else ""} title="{e(C[l]["lang_name"])}">{l.upper()}</a>' for l in LANGS)
    return f"""<body data-page="{e(page)}">
<a class="skip" href="#main">{e(t['skip'])}</a>
<div class="sky" aria-hidden="true"><i class="stars s1"></i><i class="stars s2"></i></div>
<header class="bar"><div class="wrap">
<a class="brand" href="{url('home', lang)}" aria-label="{e(t['home_label'])}"><img src="{A}img/app-icon-256.webp" width="36" height="36" alt=""><span>KARM</span></a>
<nav class="topnav" id="topnav" aria-label="KARM">{nav}</nav>
<div class="langs" role="group" aria-label="{e(t['language'])}">{langs}</div>
<a class="btn sm get" href="{e(store(lang, 'nav'))}">{e(t['get'])}</a>
<button class="burger" type="button" aria-expanded="false" aria-controls="topnav" aria-label="{e(t['menu'])}"><i></i><i></i><i></i></button>
</div></header>
<main id="main">"""


def footer(lang, page, extra_js=""):
    t, f = C[lang], C[lang]["foot"]
    gl = "".join(f'<li><a href="{url(g["id"], lang)}">{e(g[lang]["h1"])}</a></li>' for g in GUIDES[:6])
    hint = "".join(f'<a data-lang="{l}" lang="{l}" href="{url(page, l)}" hidden>{e(HINT[l])} →</a>' for l in LANGS if l != lang)
    return f"""</main>
<footer class="foot"><div class="wrap">
<div class="cols">
<div class="fbrand"><a href="{url('home', lang)}"><img class="logo-img" src="{A}img/logo-480.webp" width="240" height="180" alt="KARM — Tarot &amp; Rituals" loading="lazy"></a><p>{e(f['tagline'])}</p>{store_badge(lang, 'footer')}</div>
<div><h2 class="h4">{e(f['app'])}</h2><ul><li><a href="{url('home', lang)}">{e(t['nav']['home'])}</a></li><li><a href="{url('about', lang)}">{e(t['nav']['about'])}</a></li><li><a href="{url('demo', lang)}">{e(f['demo'])}</a></li><li><a href="{url('faq', lang)}">{e(t['nav']['faq'])}</a></li></ul></div>
<div><h2 class="h4">{e(f['learn'])}</h2><ul>{gl}<li><a href="{url('guides', lang)}">{e(f['all_guides'])}</a></li></ul></div>
<div><h2 class="h4">{e(f['help'])}</h2><ul><li><a href="{url('support', lang)}">{e(t['nav']['support'])}</a></li><li><a href="{url('privacy', lang)}">{e(f['privacy'])}</a></li><li><a href="{url('terms', lang)}">{e(f['terms'])}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{BASE}llms.txt">llms.txt</a></li></ul></div>
</div>
<p class="disclaimer">{e(t['disclaimer'])}</p>
<div class="foot-bar">{ORN}<small>{e(f['made'])} © 2026 {AUTHOR}. {e(f['apple'])}</small></div>
</div></footer>
<div class="lang-hint" role="region" aria-label="{e(t['language'])}">{hint}<button type="button" aria-label="{e(t['close'])}">×</button></div>
<script src="{A}karm.js?v={VER['js']}" defer></script>{extra_js}
</body>
</html>
"""


def write(page, lang, body, filename="index.html"):
    path = os.path.join(SITE, PATHS[page][lang], filename)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(body)


def kick(text):
    return f'<p class="kicker">{e(text)}</p>'


def section_head(kicker, h2, lead=None):
    lead_html = f'<p class="lead">{lead}</p>' if lead else ""
    return f'<div class="section-head reveal">{kick(kicker)}<h2>{e(h2)}</h2>{ORN}{lead_html}</div>'


# ---------------------------------------------------------------- structured data
PERSON = {"@type": "Person", "@id": ORIGIN + "/#person", "name": AUTHOR, "alternateName": "Gul Eda Aydemir",
          "jobTitle": "Independent iOS developer", "url": ORIGIN + "/", "email": "mailto:" + EMAIL}


def app_ld(lang):
    t, h = C[lang], C[lang]["home"]
    return {"@type": ["MobileApplication", "SoftwareApplication"], "@id": ORIGIN + BASE + "#app", "name": "KARM",
            "alternateName": t["store_name"], "description": h["description"], "url": url("home", lang, True),
            "image": ORIGIN + A + "icon-512.png", "applicationCategory": "EntertainmentApplication",
            "applicationSubCategory": "Tarot", "operatingSystem": "iOS 17 or later", "availableOnDevice": "iPhone",
            "inLanguage": APP_LANGS, "author": {"@id": PERSON["@id"]}, "publisher": {"@id": PERSON["@id"]},
            "offers": [{"@type": "Offer", "price": "0", "priceCurrency": "USD", "category": "Free to download"},
                       {"@type": "Offer", "name": "KARM Premium (monthly)", "price": "1.99", "priceCurrency": "USD"},
                       {"@type": "Offer", "name": "KARM Premium (yearly)", "price": "12.99", "priceCurrency": "USD"}],
            "featureList": h["ld_features"], "keywords": h["ld_keywords"],
            "installUrl": STORE_CANON, "downloadUrl": STORE_CANON, "sameAs": [STORE_CANON],
            "screenshot": [ORIGIN + shot_src(k, lang) for k in ("menu", "shuffle", "reveal", "overview", "summary", "academy_path")]}


def crumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def crumbs_html(items):
    return '<nav class="crumbs" aria-label="Breadcrumb">' + ' <span aria-hidden="true">✦</span> '.join(f'<a href="{u.replace(ORIGIN, "")}">{e(n)}</a>' for n, u in items[:-1]) + "</nav>"


def links(s, lang):
    def link(m):
        if m.group(1) not in PATHS and m.group(1) != "demo":
            raise SystemExit(f"unknown link target {m.group(1)!r}")
        return url(m.group(1), lang)
    return LINK.sub(link, s)


def faq_ld(pairs, lang):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip(links(a, lang))}} for q, a in pairs]}


def faq_html(pairs, lang):
    return '<div class="faq">' + "".join(f'<details><summary><span>{e(q)}</span>{icon("star", 16, "fstar")}</summary><div><p>{links(a, lang)}</p></div></details>' for q, a in pairs) + "</div>"


def cta_box(lang, place):
    t = C[lang]["cta_box"]
    return (f'<aside class="cta-box"><img class="icon" src="{A}img/app-icon-256.webp" width="96" height="96" alt="" loading="lazy">'
            f'<div><h3>{e(t["h"])}</h3><p>{e(t["p"])}</p>{store_badge(lang, place)}</div></aside>')


def page_hero(items, kicker, h1, lead, extra=""):
    return (f'<section class="page-hero"><div class="wrap narrow">{crumbs_html(items)}{kick(kicker)}<h1>{e(h1)}</h1>{ORN}'
            f'<p class="lead">{lead}</p>{extra}</div></section>')


# ---------------------------------------------------------------- home
def home(lang):
    t, h = C[lang], C[lang]["home"]
    ld = {"@context": "https://schema.org", "@graph": [
        PERSON, {"@type": "WebSite", "@id": ORIGIN + BASE + "#site", "name": "KARM", "url": ORIGIN + BASE, "inLanguage": LANGS, "publisher": {"@id": PERSON["@id"]}},
        {"@type": "WebPage", "@id": url("home", lang, True) + "#page", "url": url("home", lang, True), "name": h["title"], "description": h["description"], "inLanguage": lang,
         "isPartOf": {"@id": ORIGIN + BASE + "#site"}, "about": {"@id": ORIGIN + BASE + "#app"}, "primaryImageOfPage": ORIGIN + A + f"og/home-{lang}.jpg"},
        app_ld(lang), faq_ld(h["faq"], lang)]}
    out = [head(lang, "home", h["title"], h["description"], A + f"og/home-{lang}.jpg", h["og_alt"], ld), header(lang, "home")]

    slides = "".join(f'<div class="slide">{shot_img(k, lang, h["og_alt"] if i == 0 else "", lazy=i > 0, sizes="(max-width: 900px) 60vw, 290px")}</div>'
                     for i, k in enumerate(("menu", "reveal", "overview", "academy_path")))
    badges = "".join(f"<li>{icon('star', 12)}{e(b)}</li>" for b in h["badges"])
    floating = "".join(card_img(c, "", f"float-card fc{i}", lazy=False) for i, c in enumerate(("major_17_star", "major_18_moon", "major_19_sun")))
    out.append(f"""
<section class="hero" id="top">
<div class="hero-bg" aria-hidden="true"><img src="{A}img/chamber-bg.webp" width="1179" height="2556" alt="" fetchpriority="high"></div>
<div class="motes" aria-hidden="true">{''.join('<i></i>' for _ in range(14))}</div>
<div class="wrap hero-grid">
<div class="hero-copy">
<h1 class="logo"><img src="{A}img/logo.webp" width="900" height="684" alt="KARM — {e(h['eyebrow'])}" fetchpriority="high"></h1>
<p class="tagline">{e(h['tagline'])}</p>
<p class="lead">{e(h['lead'])}</p>
<div class="hero-ctas">{store_badge(lang, 'hero', 'store big')}<a class="btn ghost" href="#demo">{icon('cards', 22)}<span>{e(h['menu_demo'])}</span></a></div>
<ul class="badges">{badges}</ul>
</div>
<div class="hero-art">
<div class="halo" aria-hidden="true"></div>
<div class="float-cards" aria-hidden="true">{floating}</div>
<div class="phone hero-phone"><div class="screen slides">{slides}</div></div>
</div>
</div>
<a class="scroll-cue" href="#ritual"><span>{e(h['scroll'])}</span><i aria-hidden="true"></i></a>
</section>
<div class="marquee" aria-hidden="true"><div class="track">{''.join(f'<span>{e(p)}</span>' for p in h['marquee'] * 2)}</div></div>
""")

    steps = "".join(f'<li class="step reveal"><span class="num">{rn}</span>{phone(k, lang, s_t, "sm")}<div><h3>{e(s_t)}</h3><p>{e(s_p)}</p></div></li>'
                    for rn, (k, s_t, s_p) in zip(("I", "II", "III", "IV", "V", "VI", "VII"), h["ritual"]))
    out.append(f"""
<section class="section" id="ritual"><div class="wrap">
{section_head(h['ritual_kicker'], h['ritual_h2'], e(h['ritual_lead']))}
<ol class="ritual">{steps}</ol>
</div></section>
""")

    d = C[lang]["demo"]
    demo_data = dict(d, storeUrl=store(lang, "demo"), img=A + "img/cards/", cards=CARDS[lang])
    out.append(f"""
<section class="section band" id="demo-section"><div class="wrap">
{section_head(h['demo_kicker'], h['demo_h2'], e(h['demo_lead']))}
<div class="demo" id="demo" role="application" aria-label="{e(h['demo_aria'])}"><noscript><p>{e(h['demo_note'])}</p></noscript></div>
<p class="demo-note">{e(h['demo_note'])}</p>
</div></section>
""")

    tabs = "".join(f'<button type="button" class="feat-tab" role="tab" id="ft{i}" aria-controls="fp{i}" aria-selected="{"true" if i == 0 else "false"}">{icon(ic, 26)}<span>{e(ti)}</span></button>'
                   for i, (ic, ti, _, _) in enumerate(h["features"]))
    panels = "".join(f'<div class="feat-panel" role="tabpanel" id="fp{i}" aria-labelledby="ft{i}"{"" if i == 0 else " hidden"}>{phone(k, lang, ti, "md")}<div class="feat-text">{icon(ic, 40, "ico big")}<h3>{e(ti)}</h3><p>{e(tx)}</p></div></div>'
                     for i, (ic, ti, tx, k) in enumerate(h["features"]))
    out.append(f"""
<section class="section" id="features"><div class="wrap">
{section_head(h['feat_kicker'], h['feat_h2'], e(h['feat_lead']))}
<div class="features reveal"><div class="feat-tabs" role="tablist">{tabs}</div><div class="feat-panels">{panels}</div></div>
</div></section>
""")

    pts = "".join(f'<li>{icon("candle", 26)}<div><h3>{e(a)}</h3><p>{e(b)}</p></div></li>' for a, b in h["academy_points"])
    ash = "".join(f'<figure>{phone(k, lang, cap, "sm")}<figcaption>{e(cap)}</figcaption></figure>' for k, cap in h["academy_shots"])
    out.append(f"""
<section class="section band academy" id="academy"><div class="wrap">
{section_head(h['academy_kicker'], h['academy_h2'], e(h['academy_lead']))}
<div class="academy-grid"><ul class="points reveal">{pts}</ul>
<div class="candles reveal" aria-hidden="true"><i></i><i></i><i></i></div></div>
<div class="shots" tabindex="0" role="region" aria-label="{e(h['academy_kicker'])}">{ash}</div>
<p class="center more-cta"><a class="btn ghost" href="{url('learn-tarot-card-meanings', lang) if 'learn-tarot-card-meanings' in PATHS else url('guides', lang)}">{icon('book', 22)}<span>{e(C[lang]['cats']['learn'])}</span></a></p>
</div></section>
""")

    # Card explorer: pick any Major Arcana and read it upright or reversed (static/demo.js makes it live).
    dm = C[lang]["demo"]
    ids = sorted(CARDS[lang])
    c0 = CARDS[lang][ids[0]]
    picks = "".join(
        f'<li><button type="button" class="xp-pick" data-id="{i}" aria-pressed="{"true" if n == 0 else "false"}">'
        f'{card_img(i, "", "xp-thumb")}<span class="rn" aria-hidden="true">{e(CARDS[lang][i]["roman"])}</span>'
        f'<span class="vh">{e(CARDS[lang][i]["name"])}</span></button></li>'
        for n, i in enumerate(ids))
    kw0 = "".join(f"<li>{e(k)}</li>" for k in c0["up"])
    out.append(f"""
<section class="section" id="explore"><div class="wrap">
{section_head(h['explore_kicker'], h['explore_h2'], e(h['explore_lead']))}
<div class="xp reveal" id="xp" role="region" aria-label="{e(h['explore_aria'])}">
<ul class="xp-grid">{picks}</ul>
<div class="xp-detail">
<div class="xp-card"><div class="in">{card_img(ids[0], c0['name'], 'xp-big', big=True)}</div></div>
<div class="xp-text" aria-live="polite">
<p class="rn">{e(c0['roman'])} · {e(dm['major'])} · {e(dm['elements'].get(c0['element'], ''))}</p>
<h3>{e(c0['name'])}</h3>
<p class="arch">{e(c0['archetype'])}</p>
<div class="xp-seg" role="group" aria-label="{e(h['explore_orient'])}"><button type="button" data-o="up" aria-pressed="true">{e(dm['upright'])}</button><button type="button" data-o="rev" aria-pressed="false">{e(dm['reversed'])}</button></div>
<p class="lbl">{e(dm['keywords'])}</p><ul class="kw">{kw0}</ul>
<p class="lbl">{e(dm['today'])}</p><p class="xp-daily">{e(c0['daily'])}</p>
<p class="lbl">{e(dm['reflect'])}</p><p class="q">{e(c0['q'])}</p>
<a class="btn sm" href="{e(store(lang, 'explore'))}">{icon('book', 20)}<span>{e(h['explore_cta'])}</span></a>
</div></div></div>
</div></section>
""")

    shots = "".join(f'<figure>{phone(k, lang, cap, "sm")}<figcaption>{e(cap)}</figcaption></figure>' for k, cap in h["shots"])
    out.append(f"""
<section class="section band" id="screens"><div class="wrap">
{section_head(h['shots_kicker'], h['shots_h2'], e(h['shots_lead']))}
<div class="shots" tabindex="0" role="region" aria-label="{e(h['shots_h2'])}">{shots}</div>
</div></section>
""")

    sf = "".join(f"<li>{e(x)}</li>" for x in h["spreads_free"])
    sp_ = "".join(f"<li>{e(x)}</li>" for x in h["spreads_premium"])
    spread_link = url("choose-a-tarot-spread", lang) if "choose-a-tarot-spread" in PATHS else url("guides", lang)
    out.append(f"""
<section class="section" id="spreads"><div class="wrap">
{section_head(h['spreads_kicker'], h['spreads_h2'], e(h['spreads_lead']))}
<div class="spreads reveal">
<div class="spread-col panel"><h3>{icon('sun', 24)} {e(h['spreads_free_h'])}</h3><ul class="spread-list">{sf}</ul>{phone('spreads', lang, h['spreads_h2'], 'sm')}</div>
<div class="spread-col panel gold"><h3>{icon('crystal', 24)} {e(h['spreads_premium_h'])}</h3><ul class="spread-list two">{sp_}</ul></div>
</div>
<p class="center more-cta"><a class="btn ghost" href="{spread_link}">{icon('cross', 22)}<span>{e(h['spreads_link'])}</span></a></p>
</div></section>
""")

    why = "".join(f'<div class="why-card panel reveal">{icon(ic, 34, "ico big")}<h3>{e(a)}</h3><p>{e(b)}</p></div>' for ic, a, b in h["why"])
    out.append(f"""
<section class="section band" id="why"><div class="wrap">
{section_head(h['why_kicker'], h['why_h2'], e(h['why_lead']))}
<div class="why-grid">{why}</div>
<p class="center more-cta"><a class="btn ghost" href="{url('about', lang)}">{icon('moon', 22)}<span>{e(t['nav']['about'])}</span></a></p>
</div></section>
""")

    fl = "".join(f"<li>{e(x)}</li>" for x in h["free_list"])
    pl = "".join(f"<li>{e(x)}</li>" for x in h["premium_list"])
    out.append(f"""
<section class="section" id="plans"><div class="wrap">
{section_head(h['plans_kicker'], h['plans_h2'], e(h['plans_lead']))}
<div class="plans reveal">
<div class="plan panel"><h3>{icon('candle', 28)} {e(h['free_h'])}</h3><ul class="ticks">{fl}</ul></div>
<div class="plan panel gold"><h3>{icon('crystal', 28)} {e(h['premium_h'])}</h3><ul class="ticks">{pl}</ul>{store_badge(lang, 'plans')}</div>
</div>
<p class="note center">{e(h['plans_note'])}</p>
</div></section>
""")

    out.append(f"""
<section class="section band" id="guides"><div class="wrap">
{section_head(h['guides_kicker'], h['guides_h2'], e(h['guides_lead']))}
<div class="gcards">{''.join(guide_card(g, lang) for g in GUIDES[:6])}</div>
<p class="center more-cta"><a class="btn ghost" href="{url('guides', lang)}">{icon('book', 22)}<span>{e(h['guides_all'])}</span></a></p>
</div></section>
<section class="section tight"><div class="wrap narrow">
<div class="section-head reveal"><h2>{e(h['faq_h2'])}</h2>{ORN}</div>
{faq_html(h['faq'], lang)}
<p class="center"><a href="{url('faq', lang)}">{e(h['faq_all'])} →</a></p>
</div></section>
<section class="section final" id="get"><div class="wrap center">
<div class="final-cards" aria-hidden="true">{card_img('back', '', 'tcard f1')}{card_img('major_21_world', '', 'tcard f2')}{card_img('back', '', 'tcard f3')}</div>
<h2>{e(h['final_h2'])}</h2><p class="lead">{e(h['final_p'])}</p>
{store_badge(lang, 'final', 'store big glow')}
</div></section>
""")
    out.append(footer(lang, "home", f'\n<script type="application/json" id="demo-data">{json.dumps(demo_data, ensure_ascii=False)}</script>\n<script src="{A}demo.js?v={VER["demo"]}" defer></script>'))
    write("home", lang, "".join(out))


def guide_card(g, lang):
    gl = g[lang]
    return (f'<a class="gcard reveal" data-cat="{g["category"]}" href="{url(g["id"], lang)}">'
            f'<div class="gc-art">{card_img(g["cards"][0], "", "tcard")}<span class="gc-ico">{icon(g["icon"], 26)}</span></div>'
            f'<div class="gc-body"><span class="cat">{e(C[lang]["cats"][g["category"]])}</span>'
            f'<h3>{e(gl["h1"])}</h3><p>{e(gl["description"])}</p><span class="go">{e(C[lang]["article"]["read"].format(n=read_minutes(gl)))} →</span></div></a>')


def read_minutes(gl):
    return max(3, round(len(strip(gl["body"]).split()) / 220))


# ---------------------------------------------------------------- about
def about(lang):
    t, a = C[lang], C[lang]["about"]
    items = [(t["nav"]["home"], url("home", lang, True)), (a["h1"], url("about", lang, True))]
    ld = {"@context": "https://schema.org", "@graph": [PERSON, app_ld(lang),
          {"@type": "AboutPage", "name": a["h1"], "headline": a["title"], "description": a["description"], "inLanguage": lang,
           "url": url("about", lang, True), "about": {"@id": ORIGIN + BASE + "#app"}, "author": {"@id": PERSON["@id"]},
           "image": ORIGIN + A + f"og/about-{lang}.jpg", "dateModified": TODAY}, crumbs_ld(items)]}
    out = [head(lang, "about", a["title"], a["description"], A + f"og/about-{lang}.jpg", a["h1"], ld), header(lang, "about")]
    art = ["chamber", "shuffle", "zoom", "summary", "academy_path", "grimoire"]
    cards = ["major_09_hermit", "major_17_star", "major_05_hierophant", "major_02_high_priestess", "major_01_magician", "major_18_moon"]
    secs = "".join(f'<section class="story reveal{" flip" if i % 2 else ""}"><div class="story-art">{phone(art[i % 6], lang, hh, "sm")}{card_img(cards[i % 6], "", "tcard story-card")}</div><div class="story-text"><span class="roman">{["I", "II", "III", "IV", "V", "VI", "VII", "VIII"][i]}</span><h2>{e(hh)}</h2>{links(b, lang)}</div></section>'
                   for i, (hh, b) in enumerate(a["sections"]))
    pr = "".join(f'<div class="principle panel">{icon(ic, 34, "ico big")}<h3>{e(n)}</h3><p>{e(x)}</p></div>'
                 for ic, (n, x) in zip(("candle", "key", "cards", "star"), a["principles"]))
    out.append(f"""
{page_hero(items, a['kicker'], a['h1'], e(a['lead']), f'<img class="about-logo" src="{A}img/logo-480.webp" width="480" height="365" alt="KARM">')}
<div class="wrap">{secs}
<h2 class="center principles-h">{e(a['principles_h'])}</h2>{ORN}<div class="principles">{pr}</div>
<div class="narrow">{cta_box(lang, 'about')}</div></div>
""")
    out.append(footer(lang, "about"))
    write("about", lang, "".join(out))


# ---------------------------------------------------------------- guides
SHOT = re.compile(r"\[\[shot:([a-z_]+)\|(.*?)\]\]")
CARD = re.compile(r"\[\[card:([a-z0-9_]+)\|(.*?)\]\]")
TIP = re.compile(r"\[\[tip\|(.*?)\]\]", re.S)
CHECK = re.compile(r"\[\[checklist\|(.*?)\]\]", re.S)


def render_body(body, lang, gid="x"):
    n = {"check": 0}

    def shot(m):
        return f'<figure class="shot">{phone(m.group(1), lang, strip(m.group(2)), "sm")}<figcaption>{m.group(2)}</figcaption></figure>'

    def card(m):
        return f'<figure class="cardfig">{card_img(m.group(1), card_name(m.group(1), lang), "tcard", big=True)}<figcaption>{m.group(2)}</figcaption></figure>'

    def tip(m):
        return f'<div class="tip">{icon("candle", 34, "ico big")}<div><b class="t">{e(C[lang]["article"]["tip"])}</b><p>{m.group(1)}</p></div></div>'

    def check(m):
        n["check"] += 1
        items = [x.strip() for x in m.group(1).split(";;") if x.strip()]
        lis = "".join(f'<li><label><input type="checkbox" data-key="{gid}-{n["check"]}-{i}"><span>{x}</span></label></li>' for i, x in enumerate(items))
        return f'<div class="checklist panel"><p class="cl-h">{icon("star", 20)}{e(C[lang]["article"]["checklist"])}</p><ul>{lis}</ul></div>'

    body = SHOT.sub(shot, body)
    body = CARD.sub(card, body)
    body = TIP.sub(tip, body)
    body = CHECK.sub(check, body)
    body = body.replace("[[cta]]", cta_box(lang, "guide"))
    body = xapp.expand(body, lang, source="KARM")
    body = links(body, lang)
    body = re.sub(r"<p>\s*(<figure|<div class=\"(?:tip|checklist)|<aside)", r"\1", body)
    body = re.sub(r"(</figure>|</aside>|</ul></div>|</p></div></div>)\s*</p>", r"\1", body)
    body = re.sub(r"<table>", '<div class="table"><table>', body)
    body = re.sub(r"</table>", "</table></div>", body)
    body = re.sub(r"<h2>(.*?)</h2>", lambda m: f'<h2 id="{slugify(m.group(1))}">{m.group(1)}</h2>', body)
    return body


def slugify(s):
    s = strip(s).lower()
    for a, b in (("ç", "c"), ("ğ", "g"), ("ı", "i"), ("ö", "o"), ("ş", "s"), ("ü", "u"), ("á", "a"), ("é", "e"), ("í", "i"), ("ó", "o"), ("ú", "u"), ("ñ", "n"), ("â", "a"), ("î", "i"), ("û", "u")):
        s = s.replace(a, b)
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:60]


def aside(lang, current):
    t = C[lang]["article"]
    more = "".join(f'<li><a href="{url(g["id"], lang)}">{icon(g["icon"], 20)}<span>{e(g[lang]["h1"])}</span></a></li>' for g in GUIDES if g["id"] != current)
    return (f'<aside class="aside"><div class="panel"><h2 class="h4">{e(t["more"])}</h2><ul class="more">{more}</ul></div>'
            f'<div class="panel center">{card_img("back", "", "tcard aside-card")}<h2 class="h4">{e(t["demo_h"])}</h2><p>{e(t["demo_p"])}</p><a class="btn sm" href="{url("demo", lang)}">{e(t["demo_btn"])}</a></div></aside>')


def date_text(iso, lang):
    y, m, d = map(int, iso.split("-"))
    months = C[lang]["months"]
    return {"en": f"{months[m - 1]} {d}, {y}", "tr": f"{d} {months[m - 1]} {y}", "es": f"{d} de {months[m - 1]} de {y}"}[lang]


def guide_page(g, lang):
    t, a, gl = C[lang], C[lang]["article"], g[lang]
    items = [(t["nav"]["home"], url("home", lang, True)), (t["nav"]["guides"], url("guides", lang, True)), (gl["h1"], url(g["id"], lang, True))]
    words = len(strip(gl["body"]).split())
    upd = g.get("updated", TODAY)
    art = {"@type": "Article", "headline": gl["h1"], "alternativeHeadline": gl["title"], "description": gl["description"], "inLanguage": lang,
           "image": ORIGIN + A + f"og/{g['id']}-{lang}.jpg", "author": {"@id": PERSON["@id"]}, "publisher": {"@id": PERSON["@id"]},
           "datePublished": upd, "dateModified": upd, "mainEntityOfPage": url(g["id"], lang, True),
           "wordCount": words, "about": [gl["kicker"], {"@id": ORIGIN + BASE + "#app"}], "abstract": gl["answer"]}
    if gl["sources"]:
        art["citation"] = [{"@type": "CreativeWork", "name": n, "url": u} for n, u in gl["sources"]]
    keys = xapp.keys_in(gl["body"])
    if keys:
        art["mentions"] = xapp.mentions_jsonld(keys)
    ld = {"@context": "https://schema.org", "@graph": [PERSON, art, faq_ld(gl["faq"], lang), crumbs_ld(items)]}
    out = [head(lang, g["id"], gl["title"], gl["description"], A + f"og/{g['id']}-{lang}.jpg", gl["h1"], ld, "article"), header(lang, g["id"])]
    take = "".join(f"<li>{e(x)}</li>" for x in gl["takeaways"])
    body = render_body(gl["body"], lang, g["id"])
    toc = "".join(f'<li><a href="#{i}">{hh}</a></li>' for i, hh in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', body))
    src = ""
    if gl["sources"]:
        src = f'<h2 id="sources">{e(a["sources"])}</h2><ol class="sources">' + "".join(f'<li>{e(n)} <a href="{e(u)}" rel="noopener">{e(u)}</a></li>' for n, u in gl["sources"]) + "</ol>"
    fan = "".join(card_img(c, "", f"tcard h{i}", lazy=False) for i, c in enumerate(g["cards"][:3]))
    out.append(f"""
<section class="page-hero guide-hero"><div class="wrap hero2">
<div>{crumbs_html(items)}{kick(gl['kicker'])}<h1>{e(gl['h1'])}</h1>
<p class="meta">{e(a['by'])} <a href="{url('about', lang)}">{AUTHOR}</a> · {e(a['updated'])} <time datetime="{upd}">{date_text(upd, lang)}</time> · {e(a['read'].format(n=read_minutes(gl)))}</p></div>
<div class="hero-fan" aria-hidden="true">{fan}</div>
</div></section>
<div class="wrap"><div class="article"><article class="prose">
<div class="answer panel"><span class="lbl">{icon('eye', 18)} {e(a['answer'])}</span><p>{e(gl['answer'])}</p></div>
<h2 id="key-points">{e(a['takeaways'])}</h2><ul class="takeaways">{take}</ul>
<nav class="toc panel" aria-label="{e(a['toc'])}"><b>{e(a['toc'])}</b><ol>{toc}</ol></nav>
{body}
<h2 id="faq">{e(a['faq'])}</h2>{faq_html([(q, e(x)) for q, x in gl['faq']], lang)}
{src}
<p class="disclaimer">{e(t['disclaimer'])}</p>
</article>
{aside(lang, g['id'])}
</div></div>
""")
    out.append(footer(lang, g["id"]))
    write(g["id"], lang, "".join(out))


def guides_index(lang):
    t, gp = C[lang], C[lang]["guides_page"]
    items = [(t["nav"]["home"], url("home", lang, True)), (gp["h1"], url("guides", lang, True))]
    ld = {"@context": "https://schema.org", "@graph": [PERSON,
          {"@type": "CollectionPage", "name": gp["h1"], "description": gp["description"], "url": url("guides", lang, True), "inLanguage": lang,
           "hasPart": [{"@type": "Article", "headline": g[lang]["h1"], "url": url(g["id"], lang, True)} for g in GUIDES]},
          crumbs_ld(items)]}
    out = [head(lang, "guides", gp["title"], gp["description"], A + f"og/guides-{lang}.jpg", gp["h1"], ld), header(lang, "guides")]
    cats = [c for c in t["cats"] if any(g["category"] == c for g in GUIDES)]
    filt = "".join(f'<button type="button" data-cat="{k}" aria-pressed="{"true" if k == "all" else "false"}">{e(v)}</button>'
                   for k, v in [("all", gp["all"])] + [(c, t["cats"][c]) for c in cats])
    out.append(f"""
{page_hero(items, gp['kicker'], gp['h1'], e(gp['lead']))}
<section class="section tight"><div class="wrap">
<div class="filters" role="group" aria-label="{e(gp['filter'])}">{filt}</div>
<div class="gcards">{''.join(guide_card(g, lang) for g in GUIDES)}</div>
</div></section>
""")
    out.append(footer(lang, "guides"))
    write("guides", lang, "".join(out))


# ---------------------------------------------------------------- faq, support, privacy, terms
def faq_page(lang):
    t, f = C[lang], C[lang]["faq"]
    items = [(t["nav"]["home"], url("home", lang, True)), (f["h1"], url("faq", lang, True))]
    pairs = [p for _, ps in f["groups"] for p in ps]
    ld = {"@context": "https://schema.org", "@graph": [PERSON, faq_ld(pairs, lang), crumbs_ld(items)]}
    out = [head(lang, "faq", f["title"], f["description"], A + f"og/faq-{lang}.jpg", f["h1"], ld), header(lang, "faq")]
    icons = ["crystal", "cards", "star", "key", "candle"]
    groups = "".join(f'<h2 class="faq-group">{icon(icons[i % 5], 28)}{e(gt)}</h2>{faq_html(ps, lang)}' for i, (gt, ps) in enumerate(f["groups"]))
    out.append(f"""
{page_hero(items, f['kicker'], f['h1'], links(f['lead'], lang))}
<section class="section tight"><div class="wrap narrow">{groups}
<div class="spacer"></div>{cta_box(lang, 'faq')}</div></section>
""")
    out.append(footer(lang, "faq"))
    write("faq", lang, "".join(out))


def support_page(lang):
    t, s = C[lang], C[lang]["support"]
    items = [(t["nav"]["home"], url("home", lang, True)), (s["h1"], url("support", lang, True))]
    ld = {"@context": "https://schema.org", "@graph": [PERSON,
          {"@type": "ContactPage", "name": s["h1"], "description": s["description"], "url": url("support", lang, True), "inLanguage": lang,
           "mainEntity": {"@type": "ContactPoint", "contactType": "customer support", "email": EMAIL, "availableLanguage": ["English", "Turkish", "Spanish"]}},
          faq_ld(s["quick"], lang), crumbs_ld(items)]}
    mail = f"mailto:{EMAIL}?subject={s['mail_subject'].replace(' ', '%20')}"
    out = [head(lang, "support", s["title"], s["description"], A + f"og/support-{lang}.jpg", s["h1"], ld), header(lang, "support")]
    checklist = "".join(f"<li>{e(x)}</li>" for x in s["include"])
    quick_id = "quick-start" if "quick-start" in PATHS else "guides"
    out.append(f"""
{page_hero(items, s['kicker'], s['h1'], e(s['lead']))}
<section class="section tight"><div class="wrap">
<div class="support-grid">
<div class="panel mailbox">{icon('mail', 44, 'ico big')}<h2>{e(s['contact_h'])}</h2><p>{e(s['contact_p'])}</p><p><a class="btn" href="{e(mail)}">{icon('candle', 22)}<span>{e(s['mail_btn'])}</span></a></p><p class="muted">{EMAIL}</p></div>
<div class="panel"><h2>{e(s['include_h'])}</h2><ul class="ticks">{checklist}</ul></div>
</div>
<div class="narrow"><h2 class="faq-group">{icon('key', 28)}{e(s['quick_h'])}</h2>{faq_html(s['quick'], lang)}
<h2 class="faq-group">{icon('book', 28)}{e(s['more_h'])}</h2>
<p>{s['more_p'].format(faq=url('faq', lang), guide=url(quick_id, lang), privacy=url('privacy', lang))}</p></div>
</div></section>
""")
    out.append(footer(lang, "support"))
    write("support", lang, "".join(out))


def legal_page(lang, key, filename="index.html", target_page=None):
    t, p = C[lang], C[lang][key]
    items = [(t["nav"]["home"], url("home", lang, True)), (p["h1"], url(key, lang, True))]
    ld = {"@context": "https://schema.org", "@graph": [PERSON, {"@type": "WebPage", "name": p["h1"], "description": p["description"], "url": url(key, lang, True),
          "inLanguage": lang, "dateModified": TODAY, "about": {"@id": ORIGIN + BASE + "#app"}}, crumbs_ld(items)]}
    out = [head(lang, key, p["title"], p["description"], A + f"og/{key}-{lang}.jpg", p["h1"], ld), header(lang, key)]
    secs = "".join(f"<h2>{e(h)}</h2>{links(b, lang)}" for h, b in p["sections"])
    badges = '<ul class="badges">' + "".join(f"<li>{icon('key', 12)}{e(b)}</li>" for b in p["badges"]) + "</ul>" if "badges" in p else ""
    out.append(f"""
{page_hero(items, p['kicker'], p['h1'], e(p['lead']), f'<p class="meta">{e(p["effective"])} <time datetime="{TODAY}">{date_text(TODAY, lang)}</time></p>')}
<div class="wrap narrow"><div class="legal panel prose">{badges}{secs}<p class="disclaimer">{e(t['disclaimer'])}</p></div></div>
""")
    out.append(footer(lang, key))
    html_ = "".join(out)
    write(key, lang, html_)
    if key == "privacy" and lang == "en":
        # the URL already registered in App Store Connect; same content, canonical to /privacy/
        with open(os.path.join(SITE, "privacypolicy.html"), "w", encoding="utf-8") as fh:
            fh.write(html_)


# ---------------------------------------------------------------- social cards (1200x630)
FONT_T = os.path.join(SITE, "assets", "fonts", "cinzel.woff2")
GAME_FONTS = os.path.expanduser("~/KARM/SourceAssets/fonts")


def _font(name, size, wght=None):
    f = ImageFont.truetype(os.path.join(GAME_FONTS, name), size)
    if wght:
        try:
            f.set_variation_by_axes([wght])
        except Exception:
            pass
    return f


def og_card(name, title, kicker, shot_key, lang, cards):
    path = os.path.join(SITE, "assets", "og", f"{name}.jpg")
    sig = hashlib.sha1(json.dumps([title, kicker, shot_key, lang, cards, 4]).encode()).hexdigest()[:10]
    stamp = os.path.join(SRC, ".og-cache", f"{name}.sig")
    os.makedirs(os.path.dirname(stamp), exist_ok=True)
    if os.path.exists(path) and os.path.exists(stamp) and open(stamp).read() == sig:
        return
    os.makedirs(os.path.dirname(path), exist_ok=True)
    W, H = 1200, 630
    bg = Image.open(os.path.join(SITE, "assets", "img", "chamber-bg.webp")).convert("RGB")
    bw = W
    bh = round(bg.height * bw / bg.width)
    bg = bg.resize((bw, bh), Image.LANCZOS).crop((0, round(bh * 0.08), W, round(bh * 0.08) + H)).filter(ImageFilter.GaussianBlur(5))
    im = Image.blend(bg, Image.new("RGB", (W, H), "#100d18"), 0.55)
    d = ImageDraw.Draw(im)
    gold, ivory = "#C7A46B", "#E9DFCE"
    d.rectangle([22, 22, W - 23, H - 23], outline=gold, width=2)
    d.rectangle([32, 32, W - 33, H - 33], outline="#6b5536", width=1)
    # cards on the right, fanned
    x0 = W - 420
    for i, c in enumerate(cards[:3]):
        ci = Image.open(os.path.join(SITE, "assets", "img", "cards", c + ".webp")).convert("RGBA")
        ch = 360
        ci = ci.resize((round(ci.width * ch / ci.height), ch), Image.LANCZOS)
        border = Image.new("RGBA", (ci.width + 8, ci.height + 8), gold)
        border.paste(ci, (4, 4))
        rot = border.rotate((1 - i) * 10, expand=True, resample=Image.BICUBIC)
        im.paste(rot, (x0 + i * 95 - 20, 120 + abs(1 - i) * 22), rot)
    logo = Image.open(os.path.join(SITE, "assets", "img", "logo-480.webp")).convert("RGB").resize((240, 182), Image.LANCZOS)
    from PIL import ImageChops
    region = im.crop((60, 50, 300, 232))
    im.paste(ImageChops.screen(region, logo), (60, 50))
    f_k = _font("Cinzel[wght].ttf", 24, 600)
    d.text((66, 262), kicker.upper(), font=f_k, fill=gold)
    maxw = x0 - 120
    size = 58
    while True:
        f_t = _font("Cinzel[wght].ttf", size, 600)
        words, lines, cur = title.split(), [], ""
        for w_ in words:
            test = (cur + " " + w_).strip()
            if d.textlength(test, font=f_t) <= maxw:
                cur = test
            else:
                lines.append(cur); cur = w_
        lines.append(cur)
        if len(lines) * size * 1.2 <= 260 or size <= 30:
            break
        size -= 4
    y = 306
    for line in lines:
        d.text((66, y), line, font=f_t, fill=ivory)
        y += round(size * 1.2)
    f_s = _font("CormorantGaramond-Italic[wght].ttf", 28, 500)
    d.text((66, H - 86), "guledaaydemir.github.io/KARM", font=f_s, fill=gold)
    im.save(path, quality=86, optimize=True, progressive=True)
    open(stamp, "w").write(sig)


def og_all():
    for lang in LANGS:
        t = C[lang]
        og_card(f"home-{lang}", t["home"]["tagline"], t["home"]["eyebrow"], "menu", lang, ["major_17_star", "major_18_moon", "major_19_sun"])
        og_card(f"about-{lang}", t["about"]["h1"], t["about"]["kicker"], "chamber", lang, ["major_09_hermit", "major_02_high_priestess", "major_01_magician"])
        og_card(f"guides-{lang}", t["guides_page"]["h1"], t["guides_page"]["kicker"], "library", lang, ["major_00_fool", "major_03_empress", "major_21_world"])
        og_card(f"faq-{lang}", t["faq"]["h1"], t["faq"]["kicker"], "menu", lang, ["major_14_temperance", "major_11_justice"])
        og_card(f"support-{lang}", t["support"]["h1"], t["support"]["kicker"], "menu", lang, ["major_08_strength", "major_06_lovers"])
        og_card(f"privacy-{lang}", t["privacy"]["h1"], t["privacy"]["kicker"], "menu", lang, ["major_09_hermit"])
        og_card(f"terms-{lang}", t["terms"]["h1"], t["terms"]["kicker"], "menu", lang, ["major_11_justice"])
        for g in GUIDES:
            og_card(f"{g['id']}-{lang}", g[lang]["h1"], g[lang]["kicker"], g["shot"], lang, g["cards"])


# ---------------------------------------------------------------- sitemap, llms.txt, static files
def sitemap():
    rows = []
    newest = max([TODAY] + [g.get("updated", TODAY) for g in GUIDES])   # a new guide's date, not the site's TODAY
    for page in PATHS:
        mod = next((g.get("updated", TODAY) for g in GUIDES if g["id"] == page), newest if page == "guides" else TODAY)
        for l in LANGS:
            alts = "".join(f'<xhtml:link rel="alternate" hreflang="{x}" href="{url(page, x, True)}"/>' for x in LANGS)
            alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{url(page, "en", True)}"/>'
            prio = "1.0" if page == "home" else "0.8" if page in GUIDE_IDS or page in ("about", "guides") else "0.5"
            rows.append(f"<url><loc>{url(page, l, True)}</loc><lastmod>{mod}</lastmod><priority>{prio}</priority>{alts}</url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
           + "\n".join(rows) + "\n</urlset>\n")
    open(os.path.join(SITE, "sitemap.xml"), "w", encoding="utf-8").write(xml)


def md(s):
    s = re.sub(r"\[\[shot:[a-z_]+\|(.*?)\]\]", r"(Screenshot: \1)", s)
    s = re.sub(r"\[\[card:[a-z0-9_]+\|(.*?)\]\]", r"(Card: \1)", s)
    s = re.sub(r"\[\[tip\|(.*?)\]\]", r"> Tip: \1", s, flags=re.S)
    s = re.sub(r"\[\[checklist\|(.*?)\]\]", lambda m: "\n".join("- [ ] " + x.strip() for x in m.group(1).split(";;") if x.strip()), s, flags=re.S)
    s = s.replace("[[cta]]", "")
    s = xapp.TOKEN_RE.sub(app_md, s)
    s = re.sub(r"<h2[^>]*>(.*?)</h2>", r"\n## \1\n", s)
    s = re.sub(r"<h3[^>]*>(.*?)</h3>", r"\n### \1\n", s)
    s = re.sub(r"<li>(.*?)</li>", r"- \1\n", s, flags=re.S)
    s = re.sub(r"<t[hd]>(.*?)</t[hd]>", r"| \1 ", s)
    s = re.sub(r"</tr>", "|\n", s)
    s = re.sub(r"</p>", "\n\n", s)
    s = re.sub(r'<a href="([^"]+)">(.*?)</a>', r"\2", s)
    s = re.sub(r"</?(strong|b)>", "**", s)
    s = re.sub(r"</?em>", "*", s)
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s)
    return re.sub(r"\n{3,}", "\n\n", s).strip()


def app_md(m):  # [[app:...]] / [[appshot:...]] tokens as plain text for llms-full.txt
    kind, key, shot, cap = m.groups()
    a = xapp.mentions_jsonld([key])[0]
    if kind == "appshot":
        return f"(Screenshot of {a['name']} — {(cap or '').strip() or xapp.app(key)['shots'][shot.strip()]['alt']['en']})\n"
    return f"(App: {a['name']} — {xapp.app(key)['tagline']['en']} {a['sameAs']})\n"


INTRO = ("> KARM (App Store name: \"KARM: Tarot Spreads\") is an immersive 3D tarot app for iPhone by independent developer "
         "Gül Eda Aydemir. You enter a real-time, candle-lit witch's chamber (gothic window with a crescent moon, wisteria, "
         "candles, amethyst crystals, a glowing crystal ball on a gold stand), set an intention, watch the full 78-card "
         "Rider–Waite–Smith deck (Pamela Colman Smith's 1909 art) shuffle into a vortex, choose cards by touch and see each "
         "one revealed, then read an interpretation that combines card, position, upright/reversed orientation and your "
         "intention, plus a whole-spread summary. 23 spreads (Celtic Cross, Modified Celtic Cross, moon rituals, shadow work, "
         "decision, love, career, Wheel of the Year, Soul Circle…), a Daily Card, a Card Library with symbolism hotspots and "
         "correspondences, a Duolingo-style Tarot Academy that teaches all 78 cards, and a private grimoire journal. No account, "
         "no server, no analytics; readings stay on the device. Free to download (Daily Card, 4 free spreads, Library, Academy); "
         "optional KARM Premium monthly or yearly (US $1.99 / $12.99) for unlimited readings and all spreads; optional reward "
         "videos (Google AdMob) only by choice. For entertainment and personal reflection — not prediction. iOS 17+, app in "
         "English and Turkish; website in English, Turkish and Spanish.")


def llms():
    facts = open(os.path.join(SRC, "FACTS.md"), encoding="utf-8").read()
    facts = re.sub(r"\s*<!--.*?-->", "", facts[facts.index("\n## "):], flags=re.S).strip().replace("## ", "### ")
    lines = ["# KARM — Immersive 3D Tarot Readings, Spreads & Tarot Academy for iPhone", "", INTRO, "",
             f"- App Store: {STORE_CANON}", f"- Website (EN): {url('home', 'en', True)}", f"- Türkçe: {url('home', 'tr', True)}",
             f"- Español: {url('home', 'es', True)}", f"- Full text of the guides: {ORIGIN}{BASE}llms-full.txt", f"- Developer contact: {EMAIL}", "",
             "## Pages", ""]
    for page, label in (("home", "Launch page"), ("about", "Why we made KARM"), ("guides", "Guides"), ("faq", "FAQ"), ("support", "Support"), ("privacy", "Privacy policy"), ("terms", "Terms of use")):
        lines.append(f"- {label}: " + " | ".join(f"[{l.upper()}]({url(page, l, True)})" for l in LANGS))
    lines += ["", "## Guides (with short answers)", ""]
    for g in GUIDES:
        lines += [f"### {g['en']['h1']}", " | ".join(f"[{l.upper()}]({url(g['id'], l, True)})" for l in LANGS), "", g["en"]["answer"], ""]
    lines += ["## Frequently asked", ""]
    for _, ps in C["en"]["faq"]["groups"]:
        for q, a in ps:
            lines.append(f"- **{q}** {strip(links(a, 'en'))}")
    lines += ["", "## Facts about the app", "", facts, ""]
    open(os.path.join(SITE, "llms.txt"), "w", encoding="utf-8").write("\n".join(lines))

    full = ["# KARM tarot guides — full text (English)", "", INTRO, ""]
    for g in GUIDES:
        gl = g["en"]
        full += [f"# {gl['h1']}", "", f"URL: {url(g['id'], 'en', True)}", "", f"**Quick answer:** {gl['answer']}", "",
                 "Key points:", *[f"- {x}" for x in gl["takeaways"]], "", md(links(gl["body"], "en")), "", "## Questions people ask", ""]
        full += [f"**{q}** {a}\n" for q, a in gl["faq"]]
        if gl["sources"]:
            full += ["Sources:", *[f"- {n} {u}" for n, u in gl["sources"]]]
        full += ["", "---", ""]
    open(os.path.join(SITE, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(full))


VER = {}


def static_files():
    for name, key in (("karm.css", "css"), ("karm.js", "js"), ("demo.js", "demo")):
        src = os.path.join(SRC, "static", name)
        data = open(src, "rb").read()
        VER[key] = hashlib.sha1(data).hexdigest()[:8]
        shutil.copyfile(src, os.path.join(SITE, "assets", name))


def check():
    def cmp(a, b, p):
        if isinstance(a, dict):
            if set(a) != set(b):
                raise SystemExit(f"content keys differ at {p}: {sorted(set(a) ^ set(b))}")
            for k in a:
                cmp(a[k], b[k], f"{p}.{k}")
        elif isinstance(a, (list, tuple)):
            if len(a) != len(b):
                raise SystemExit(f"content length differs at {p}: {len(a)} vs {len(b)}")
            for i, (x, y) in enumerate(zip(a, b)):
                cmp(x, y, f"{p}[{i}]")
    for l in LANGS[1:]:
        cmp(C["en"], C[l], l)
        if set(CARDS[l]) != set(CARDS["en"]):
            raise SystemExit(f"cards.json {l} incomplete")
    for g in GUIDES:
        for l in LANGS:
            gl = g[l]
            for key in ("slug", "title", "description", "h1", "kicker", "answer", "takeaways", "body", "faq", "sources"):
                if key not in gl:
                    raise SystemExit(f"guide {g['id']} {l} lacks {key}")
            if gl["body"].count("[[cta]]") != 1:
                print(f"note: {g['id']} {l} has {gl['body'].count('[[cta]]')} [[cta]] tokens")
            if len(gl["title"]) > 65:
                print(f"note: {g['id']} {l} title is {len(gl['title'])} chars")
            for k in SHOT.findall(gl["body"]):
                if not os.path.exists(os.path.join(SITE, shot_src(k[0], l).replace(BASE, "", 1))):
                    raise SystemExit(f"guide {g['id']} {l}: unknown screenshot {k[0]!r}")
            try:
                xapp.expand(gl["body"], l, source="KARM")
            except (KeyError, ValueError) as err:
                raise SystemExit(f"guide {g['id']} {l}: {err}")
            for k in CARD.findall(gl["body"]):
                if not os.path.exists(os.path.join(SITE, "assets", "img", "cards", k[0] + "-600.webp")):
                    raise SystemExit(f"guide {g['id']} {l}: unknown card {k[0]!r} (600px version needed)")
        for c in g["cards"]:
            if not os.path.exists(os.path.join(SITE, "assets", "img", "cards", c + ".webp")):
                raise SystemExit(f"guide {g['id']}: unknown card {c!r}")
        if g["icon"] not in ICONS:
            raise SystemExit(f"guide {g['id']}: unknown icon {g['icon']!r}")


if __name__ == "__main__":
    check()
    static_files()
    for lang in LANGS:
        home(lang); about(lang); guides_index(lang); faq_page(lang); support_page(lang)
        legal_page(lang, "privacy"); legal_page(lang, "terms")
        for g in GUIDES:
            guide_page(g, lang)
    og_all()
    sitemap()
    llms()
    print(f"built {len(PATHS) * len(LANGS)} pages ({len(GUIDES)} guides x {len(LANGS)} languages)")
