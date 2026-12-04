#!/usr/bin/env python3
"""Quality gate for new and changed pages. Exit code 1 if any ERROR.

    python3 -I _daily-guides/check.py --since origin/main          # every .html added/changed since that ref
    python3 -I _daily-guides/check.py MULA/guides/<slug>/index.html  # specific files (full checks)

Added pages get the full guide checks; modified pages (indexes, hubs) get link/image/token checks only.
Paths are checked with exact case, because GitHub Pages is case-sensitive and macOS is not.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
SITE = "https://guledaaydemir.github.io"
BEACON = "0d4a3a7a679a46d1b1ff35a88bd52782"


def load_apps() -> list[dict]:
    return [json.loads(p.read_text("utf-8")) for p in sorted((HERE / "apps").glob("*.json"))]


def exists_exact(rel: str) -> bool:
    """True if repo-relative path exists with exactly this case."""
    p = REPO
    parts = [x for x in rel.split("/") if x not in ("", ".")]
    for part in parts:
        try:
            names = os.listdir(p)
        except (NotADirectoryError, FileNotFoundError):
            return False
        if part not in names:
            return False
        p = p / part
    return True


def resolve_local(href: str, page_rel: str) -> str | None:
    """Repo-relative file path a local href points to, or None if it is external/anchor/etc."""
    if not href or href.startswith(("#", "mailto:", "tel:", "javascript:", "data:", "sms:")):
        return None
    u = urlparse(href)
    if u.scheme in ("http", "https"):
        if not href.startswith(SITE + "/"):
            return None
        path = u.path
    elif u.scheme:
        return None
    else:
        path = u.path
        if not path:
            return None
        if not path.startswith("/"):
            base = "/" + page_rel.rsplit("/", 1)[0] + "/" if "/" in page_rel else "/"
            path = os.path.normpath(base + path) + ("/" if path.endswith("/") else "")
    path = unquote(path)
    if path.endswith("/"):
        path += "index.html"
    rel = path.lstrip("/")
    if not exists_exact(rel) and "." not in rel.rsplit("/", 1)[-1] and exists_exact(rel + "/index.html"):
        rel += "/index.html"   # GitHub Pages serves /dir as /dir/
    return rel


class Page(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.tags: list[tuple[str, dict]] = []
        self.title = ""
        self._in_title = False
        self._skip = 0
        self.h1 = 0
        self.text: list[str] = []
        self.jsonld: list[str] = []
        self._in_jsonld = False
        self._buf = ""

    def handle_starttag(self, tag, attrs):
        a = {k: (v or "") for k, v in attrs}
        self.tags.append((tag, a))
        if tag == "title":
            self._in_title = True
        elif tag == "h1":
            self.h1 += 1
        elif tag == "script" and a.get("type") == "application/ld+json":
            self._in_jsonld, self._buf = True, ""
        elif tag in ("script", "style", "noscript"):
            self._skip += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "script" and self._in_jsonld:
            self.jsonld.append(self._buf)
            self._in_jsonld = False
        elif tag in ("script", "style", "noscript") and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        elif self._in_jsonld:
            self._buf += data
        elif not self._skip:
            self.text.append(data)


def page_url(rel: str) -> str:
    if rel.endswith("/index.html"):
        return f"{SITE}/{rel[:-len('index.html')]}"
    if rel == "index.html":
        return SITE + "/"
    return f"{SITE}/{rel}"


def app_for(rel: str, apps: list[dict]) -> dict | None:
    first = rel.split("/", 1)[0]
    for a in apps:
        if a["site"].strip("/") == first:
            return a
    return None


def walk_types(node, found: list[dict]):
    if isinstance(node, dict):
        if "@type" in node:
            found.append(node)
        for v in node.values():
            walk_types(v, found)
    elif isinstance(node, list):
        for v in node:
            walk_types(v, found)


def check(rel: str, full: bool, apps: list[dict]) -> tuple[list[str], list[str]]:
    errs: list[str] = []
    warns: list[str] = []
    src = (REPO / rel).read_text("utf-8", "replace")
    p = Page()
    p.feed(src)
    text = re.sub(r"\s+", " ", " ".join(p.text)).strip()
    # text without companion cards, for the per-app forbidden-phrase scan
    own_src = re.sub(r'<aside class="xapp".*?</aside>|<div class="xapp xapp-only-shot".*?</figure></div>', " ", src, flags=re.S)
    q = Page(); q.feed(own_src)
    own_text = re.sub(r"\s+", " ", " ".join(q.text)).strip()

    # links, images, leftovers — for every page
    for tag, a in p.tags:
        refs = []
        if tag == "a" and "href" in a:
            refs.append(("link", a["href"]))
        if tag in ("img", "source"):
            if a.get("src"):
                refs.append(("img", a["src"]))
            for part in (a.get("srcset") or "").split(","):
                if part.strip():
                    refs.append(("img", part.strip().split()[0]))
            if tag == "img" and "alt" not in a:
                errs.append(f"<img> without alt: {a.get('src', '')[:80]}")
        if tag == "link" and a.get("rel") in ("alternate", "canonical", "stylesheet") and a.get("href"):
            refs.append((a["rel"], a["href"]))
        for kind, href in refs:
            target = resolve_local(href, rel)
            if target is not None and not exists_exact(target):
                (errs if kind != "canonical" or full else warns).append(f"broken {kind}: {href}")
    for leftover in ("[[", "]]", "{{", "}}"):
        if leftover in text:
            errs.append(f"leftover token characters '{leftover}' in visible text")
            break

    if not full:
        return errs, warns

    app = app_for(rel, apps)
    url = page_url(rel)
    if not re.search(r"<html[^>]*\blang=\"[a-z]{2}", src):
        errs.append("<html> has no lang attribute")
    t = p.title.strip()
    if not t:
        errs.append("no <title>")
    elif len(t) > 65:
        warns.append(f"title is {len(t)} chars (aim <= 60-65)")
    md = next((a.get("content", "") for tag, a in p.tags if tag == "meta" and a.get("name") == "description"), "")
    if not md:
        errs.append("no meta description")
    elif not 115 <= len(md) <= 170:
        warns.append(f"meta description is {len(md)} chars (aim 140-160)")
    canon = next((a.get("href", "") for tag, a in p.tags if tag == "link" and a.get("rel") == "canonical"), "")
    if not canon:
        errs.append("no canonical link")
    elif canon != url:
        errs.append(f"canonical {canon} != page URL {url}")
    if p.h1 != 1:
        errs.append(f"{p.h1} <h1> elements (need exactly 1)")
    if not any(tag == "meta" and a.get("property") == "og:image" for tag, a in p.tags):
        warns.append("no og:image")

    types: list[dict] = []
    for raw in p.jsonld:
        try:
            walk_types(json.loads(raw), types)
        except json.JSONDecodeError as e:
            errs.append(f"JSON-LD does not parse: {e}")
    names = {t if isinstance(t, str) else "/".join(t) for n in types for t in [n.get("@type")]}
    article = next((n for n in types if str(n.get("@type")) in ("Article", "BlogPosting", "TechArticle", "NewsArticle")), None)
    if not article:
        errs.append(f"no Article/BlogPosting JSON-LD (found: {', '.join(sorted(names)) or 'none'})")
    else:
        for k in ("headline", "datePublished", "dateModified", "author"):
            if not article.get(k):
                warns.append(f"Article JSON-LD has no {k}")
    if "FAQPage" not in names:
        warns.append("no FAQPage JSON-LD")
    if "BreadcrumbList" not in names:
        warns.append("no BreadcrumbList JSON-LD")

    words = len(text.split())
    if words < 600:
        warns.append(f"only ~{words} words of visible text")

    if app:
        if f"id{app['store_id']}" not in src:
            errs.append(f"no App Store link to {app['key']} (id{app['store_id']})")
        site = app["site"]
        # a real screenshot = an image from one of the folders the app profile's screenshots live in
        shot_dirs = {s_["src"].rsplit("/", 1)[0] + "/" for s_ in app.get("shots", {}).values()}
        shot_dirs |= {v.rsplit("/", 1)[0] + "/" for s_ in app.get("shots", {}).values()
                      for v in (s_.get("lang_src") or {}).values()}
        shot_dirs |= set(app.get("extra_shot_dirs", []))   # e.g. real widget / Apple Watch renders
        imgs = [a.get("src", "") for tag, a in p.tags if tag == "img"]
        imgs += [part.strip().split()[0] for tag, a in p.tags if tag in ("img", "source")
                 for part in (a.get("srcset") or "").split(",") if part.strip()]
        resolved = ["/" + (resolve_local(s_, rel) or "") for s_ in imgs]   # relative paths like ../shots/ too
        own_shots = [s_ for s_ in resolved if any(s_.startswith(d) for d in shot_dirs)]
        if not own_shots:
            errs.append(f"no real {app['key']} screenshot on the page (expected an image from {', '.join(sorted(shot_dirs))})")
        if app.get("beacon") and BEACON not in src:
            errs.append("Cloudflare beacon missing (this site carries it on every page)")
        for rx in app.get("forbidden", []):
            m = re.search(rx, own_text)
            if m:
                errs.append(f"forbidden phrase for {app['key']}: '{m.group(0)}' (rule {rx})")
        sm = REPO / site.strip("/") / "sitemap.xml"
        if sm.exists() and url not in sm.read_text("utf-8", "replace"):
            errs.append(f"{url} is not in {site}sitemap.xml")
        llms = REPO / site.strip("/") / "llms.txt"
        if llms.exists() and url not in llms.read_text("utf-8", "replace"):
            lang = re.search(r"<html[^>]*\blang=\"([a-z]{2})", src)
            (warns if lang and lang.group(1) != "en" else errs).append(f"{url} is not listed in {site}llms.txt")
    else:
        warns.append("page is not inside a known app folder")
    return errs, warns


HUB_RE = re.compile(r"^(?:[^/]+/)?(?:(?:tr|es)/)?index\.html$|(^|/)404\.html$|"
                    r"/(?:guides|rehber|guias|compare|for|journal|recipes|ideas|fikirler|blog)/index\.html$|"
                    r"(^|/)_|(^|/)tools/")


def is_hub(rel: str) -> bool:
    """Home pages, section indexes, 404s and tool files get the links-only check."""
    return bool(HUB_RE.search(rel))


def changed_since(ref: str) -> tuple[list[str], list[str]]:
    def names(flt: str) -> list[str]:
        out = subprocess.run(["git", "-C", str(REPO), "diff", "--name-only", f"--diff-filter={flt}", ref, "--", "*.html"],
                             capture_output=True, text=True, check=True).stdout.split()
        unt = subprocess.run(["git", "-C", str(REPO), "ls-files", "--others", "--exclude-standard", "--", "*.html"],
                             capture_output=True, text=True, check=True).stdout.split() if flt == "A" else []
        return sorted(set(out + unt))
    return names("A"), names("M")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="*")
    ap.add_argument("--since", help="git ref; check pages added/modified since it")
    a = ap.parse_args()
    apps = load_apps()
    jobs: list[tuple[str, bool]] = []
    if a.since:
        added, modified = changed_since(a.since)
        jobs += [(f, not is_hub(f)) for f in added]
        jobs += [(f, False) for f in modified]
    for f in a.files:
        rel = str(Path(f).resolve().relative_to(REPO)) if Path(f).is_absolute() or Path(f).exists() else f
        jobs.append((rel, True))
    # guide index pages (".../guides/index.html") are hubs, not guides
    jobs = [(f, full and not re.search(r"/(guides|rehber|guias)/index\.html$", f)) for f, full in jobs]
    total_err = 0
    for rel, full in jobs:
        if not (REPO / rel).exists():
            continue
        errs, warns = check(rel, full, apps)
        status = "FAIL" if errs else "ok"
        print(f"[{status}] {rel}{'' if full else '  (links only)'}")
        for e in errs:
            print(f"    ERROR {e}")
        for w in warns:
            print(f"    warn  {w}")
        total_err += len(errs)
    print(f"\n{len(jobs)} page(s) checked, {total_err} error(s).")
    return 1 if total_err else 0


if __name__ == "__main__":
    sys.exit(main())
