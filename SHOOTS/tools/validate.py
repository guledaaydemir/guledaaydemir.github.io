#!/usr/bin/env python3
"""Checks the built SHOOTS site. build.py runs it after every build; run it alone with
`python3 SHOOTS/tools/validate.py` (it then re-reads the page sources for metadata).

ERRORs break something for readers or crawlers; WARNs are worth a look. Checks:
duplicate titles / descriptions / paths, missing metadata, one <h1>, heading order, images
(missing files, alt, width/height), internal links and #anchors, canonical URLs, hreflang
reciprocity, JSON-LD syntax, orphan pages, sitemap coverage, GitHub Pages base path,
drafts, and claims the app no longer supports (or that break site rules, like prices).
"""
import html, json, os, re, sys
from html.parser import HTMLParser
from urllib.parse import urlparse, unquote

SITE = "https://guledaaydemir.github.io"
BASE = "/SHOOTS/"

# Phrases that must never appear in page text: outdated product claims and site rules.
BANNED = [
    (r"\$\s?\d", "a price"), (r"\bfree trial\b", "a free trial"), (r"(billed|costs?|subscription|price)[^.]{0,40}\bper (month|year)\b", "a plan price"), (r"\d[.,]\d\d ?(/|per )(month|year)\b", "a plan price"),
    (r"\b(monthly|annual|yearly) (plan|subscription)\b", "a plan length"), (r"\b(monthly|annual|yearly) or (monthly|annual|yearly)\b", "a plan length"), (r"\bcoming soon\b", "an unreleased feature"),
    (r"\bin App Review\b", "outdated release status"), (r"\bnot (yet )?(available )?on the App Store\b", "outdated release status"),
    (r"SHOOTS[^.]{0,80}\bno filters\b|\bno filters, no (retouching|editing)\b", "outdated claim: SHOOTS has photo Styles"), (r"\bAndroid version\b", "a platform SHOOTS doesn't have"),
    (r"SHOOTS[^.]{0,60}\b\d\.\d stars?\b", "a rating for SHOOTS"), (r"\b\d[\d,.]*\+? (downloads|users)\b", "a download/user count"),
]
# Pages where those phrases are legitimate (policies describe billing; the facts list "No ...").
BANNED_EXEMPT = ("privacy/", "terms/", "tr/gizlilik/", "es/privacidad/")
# SHOOTS+ features: a paragraph naming one should say SHOOTS+ (warning only).
PLUS_WORDS = ["Pose Coach", "Pose coach", "G7X Look", "Random style each shot", "ProRAW", "burst interval", "Cinematic mode",
              "live viewfinder", "Talk to me"]


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.h = []            # heading levels in order
        self.h1 = 0
        self.links = []
        self.imgs = []
        self.ids = set()
        self.canonical = None
        self.alts = {}
        self.ld = []
        self._in_ld = False
        self._buf = []
        self.text = []
        self.blocks = []       # text of <p>/<li>/<td>
        self._block = None
        self._skip = 0
        self.robots = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.add(a["id"])
        if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self.h.append(int(tag[1]))
            if tag == "h1":
                self.h1 += 1
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "link" and a.get("rel") == "canonical":
            self.canonical = a.get("href")
        elif tag == "link" and a.get("rel") == "alternate" and a.get("hreflang"):
            self.alts[a["hreflang"]] = a.get("href")
        elif tag == "meta" and a.get("name") == "robots":
            self.robots = a.get("content", "")
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in_ld, self._buf = True, []
        elif tag in ("script", "style"):
            self._skip += 1
        if tag in ("p", "li", "td") and self._block is None:
            self._block = [tag, []]

    def handle_endtag(self, tag):
        if tag == "script" and self._in_ld:
            self._in_ld = False
            self.ld.append("".join(self._buf))
        elif tag in ("script", "style") and self._skip:
            self._skip -= 1
        if self._block and tag == self._block[0]:
            self.blocks.append(" ".join(self._block[1]))
            self._block = None

    def handle_data(self, d):
        if self._in_ld:
            self._buf.append(d)
        elif not self._skip:
            self.text.append(d)
            if self._block:
                self._block[1].append(d)


def strip_tags(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def target_file(repo, path):
    """The file GitHub Pages would serve for a site path, or None."""
    path = unquote(path.split("#")[0].split("?")[0])
    full = os.path.join(repo, path.lstrip("/"))
    if path.endswith("/"):
        return full + "index.html" if os.path.exists(full + "index.html") else None
    if os.path.isfile(full):
        return full
    if os.path.isfile(full + "/index.html"):
        return full + "/index.html"
    return None


def run(root, pages, drafts=()):
    repo = os.path.dirname(root.rstrip("/"))
    errors, warns = [], []
    E = lambda where, msg: errors.append(f"ERROR {where}: {msg}")
    W = lambda where, msg: warns.append(f"WARN  {where}: {msg}")

    # -------- metadata (from the sources)
    seen = {"title": {}, "description": {}, "path": {}}
    for p in pages:
        where = p["path"] or "(home)"
        for k in ("title", "description", "h1"):
            if not p.get(k):
                E(where, f"missing {k}")
        for k in ("title", "description", "path"):
            v = p.get(k)
            if v in seen[k]:
                E(where, f"duplicate {k} (also {seen[k][v]})")
            seen[k][v] = where
        d = p.get("description", "")
        if d and not (70 <= len(d) <= 170):
            W(where, f"description is {len(d)} characters (aim for 120–160)")
        if p.get("type") == "article" and p.get("lang") == "en" and p.get("section") == "guides":
            if not p.get("cluster"):
                W(where, "guide has no cluster (won't appear on a topic hub)")
            if not p.get("faq"):
                W(where, "guide has no FAQ")
            if p.get("words", 0) < 600:
                W(where, f"only {p.get('words', 0)} words")
            for rp in p.get("related", []):
                if rp not in {q["path"] for q in pages}:
                    E(where, f"related page {rp} doesn't exist")
        for m in re.finditer(r"\{\{(\w+)", p.get("body", "")):
            pass
    for d in drafts:
        built = os.path.join(root, d["path"], "index.html")
        if os.path.exists(built):
            E(d["path"], "draft still has a built index.html (delete it)")

    # -------- built HTML
    all_paths = {BASE + p["path"]: p for p in pages}
    inbound = {path: 0 for path in all_paths}
    sitemap = open(os.path.join(root, "sitemap.xml"), encoding="utf-8").read()
    sm_urls = set(re.findall(r"<loc>([^<]+)</loc>", sitemap))
    parsed = {}
    for path, p in all_paths.items():
        f = os.path.join(root, p["path"], "index.html")
        if not os.path.exists(f):
            E(p["path"], "not built")
            continue
        doc = Page()
        doc.feed(open(f, encoding="utf-8").read())
        parsed[path] = doc
    for path, doc in parsed.items():
        p = all_paths[path]
        where = p["path"] or "(home)"
        if doc.h1 != 1:
            E(where, f"{doc.h1} <h1> elements")
        prev = 1
        for lvl in doc.h:
            if lvl > prev + 1 and lvl > 2:
                W(where, f"heading jumps from h{prev} to h{lvl}")
                break
            prev = lvl
        if doc.canonical != SITE + path:
            E(where, f"canonical is {doc.canonical}")
        if doc.robots and "noindex" in doc.robots:
            E(where, "noindex")
        if SITE + path not in sm_urls:
            E(where, "missing from sitemap.xml")
        for lang, href in doc.alts.items():
            other = urlparse(href).path
            if other not in parsed:
                E(where, f"hreflang {lang} → {other} not built")
            elif lang != "x-default" and SITE + path not in parsed[other].alts.values():
                E(where, f"hreflang {lang} → {other} doesn't link back")
        for raw in doc.ld:
            try:
                data = json.loads(raw)
                for node in data.get("@graph", [data]):
                    if "@type" not in node:
                        E(where, "JSON-LD node without @type")
            except json.JSONDecodeError as e:
                E(where, f"invalid JSON-LD: {e}")
        for a in doc.imgs:
            src = a.get("src", "")
            if "alt" not in a:
                E(where, f"image without alt: {src}")
            if not (a.get("width") and a.get("height")) and not src.endswith(".svg"):
                W(where, f"image without width/height: {src}")
            if src.startswith("/") and not target_file(repo, src):
                E(where, f"missing image {src}")
            elif not src.startswith(("/", "http", "data:")):
                E(where, f"relative image path breaks under {BASE}: {src}")
        for href in doc.links:
            if href.startswith(("mailto:", "tel:", "javascript:")):
                continue
            u = urlparse(href)
            if u.netloc and u.netloc != "guledaaydemir.github.io":
                continue
            if not u.netloc and not href.startswith(("/", "#")):
                E(where, f"relative link breaks under {BASE}: {href}")
                continue
            tpath = u.path or path
            if href.startswith("#"):
                if href[1:] and href[1:] not in doc.ids:
                    E(where, f"anchor {href} not on the page")
                continue
            if not target_file(repo, tpath):
                E(where, f"broken link {href}")
                continue
            if tpath in inbound and tpath != path:
                inbound[tpath] += 1
            if u.fragment and tpath in parsed and u.fragment not in parsed[tpath].ids:
                E(where, f"anchor #{u.fragment} not on {tpath}")
        # Claims
        text = " ".join(doc.text)
        if not p["path"].startswith(BANNED_EXEMPT):
            for rx, why in BANNED:
                m = re.search(rx, text, re.I)
                if m:
                    E(where, f"{why}: “{text[max(0, m.start() - 40):m.end() + 40].strip()}”")
        if p.get("lang") == "en" and p.get("type") == "article":
            for b in doc.blocks:
                if any(w in b for w in PLUS_WORDS) and "SHOOTS+" not in b and "SHOOTS" in b:
                    W(where, f"names a SHOOTS+ feature without saying so: “{b[:110]}…”")
                    break
    for path, n in inbound.items():
        if n == 0 and path != BASE:
            E(all_paths[path]["path"], "orphan: no other page links to it")
    for u in sm_urls:
        if urlparse(u).path not in all_paths:
            E("sitemap.xml", f"{u} is not a built page")

    for line in errors + warns:
        print(line)
    print(f"validate: {len(parsed)} pages checked, {len(errors)} errors, {len(warns)} warnings")
    return len(errors)


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    sys.path.insert(0, here)
    import build
    pages = build.load_pages()
    pages += build.make_hubs(pages)
    for p in pages:
        if p["type"] == "article":
            p["words"] = build.words_of(p["body"])
    sys.exit(1 if run(build.ROOT, pages, build.DRAFTS) else 0)
