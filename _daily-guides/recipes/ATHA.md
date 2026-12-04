# Recipe: publish ONE new ATHA guide (EN + TR pair)

Site `https://guledaaydemir.github.io/ATHA/` is **hand-written HTML** (no page generator). You copy a model page,
rewrite it, then register it by hand in 6 places. Run every command from the repo root; edit only `ATHA/`.
ATHA is a wellness app: never say it treats, cures, prevents or diagnoses anything (see `rules`/`forbidden`).

## 1. Read first
- Facts (the only truth about the app): `ATHA/llms.txt`, `ATHA/llms-full.txt`, `ATHA/about.html`. Turkish UI names
  are in the "## Türkçe" section of `ATHA/llms.txt` (Kutu Nefesi, Uzun Nefes Verme, "Şimdi nefes al"…).
- `_daily-guides/apps/ATHA.json`: `rules`, `forbidden`, `companions`, `shots`, `seed_questions`.
- Avoid repeats: `python3 -I _daily-guides/inventory.py ATHA`; demand: `python3 -I _daily-guides/suggest.py "<seed>"`.
- Do NOT use `ATHA/guides/_template.html` (old JS-driven layout, no sign-off). Do not run `ATHA/tools/build-box-timer.py`.

## 2. Files you create
| File | Model to copy (then rewrite all text) |
| --- | --- |
| `ATHA/guides/<slug>.html` | `ATHA/guides/pursed-lip-breathing.html` (newest layout, `atha.css?v=6`) |
| `ATHA/tr/rehber/<tr-slug>.html` | `ATHA/tr/rehber/kutu-nefesi.html` (TR header/footer, /tr/ links) |
| `ATHA/assets/img/og/og-<slug>.jpg`, `og-tr-<tr-slug>.jpg` | step 6 script (1200x630) |

Slugs: lowercase ASCII, hyphens; TR slug in Turkish, transliterated (ı→i ş→s ğ→g ç→c ö→o ü→u), e.g. `uyuyamiyorum`.
For an EN-only guide skip every TR item and the hreflang/switcher lines (as pursed-lip-breathing does).

## 3. Head (both pages)
- `<title>` ≤ 60 chars, `meta description` 140–160, canonical = own absolute URL (`/ATHA/` upper case).
- Pair links, identical on both pages (pattern: `ATHA/guides/cant-sleep-at-night.html` lines 8–11, 21–22):
  `<link rel="alternate" hreflang="en|tr|x-default" …>` (x-default → EN URL) and `og:locale` `en_US` + `og:locale:alternate`
  `tr_TR` (TR page: `tr_TR` + alternate `en_US`). `og:image` = `/ATHA/assets/img/og/og-<slug>.jpg` (TR `og-tr-<tr-slug>.jpg`).
- CSS: `/ATHA/assets/css/atha.css?v=6` on BOTH pages (the TR model still has `?v=3`: change it).
- JSON-LD `@graph` (keep the model's nodes): Article (headline, description, datePublished, dateModified = today,
  inLanguage `en`/`tr`, image = OG, author/publisher `{"@id":"https://guledaaydemir.github.io/#person"}`), WebPage,
  BreadcrumbList (EN: ATHA › Guides › title; TR: ATHA `/ATHA/tr/` › Rehberler `/ATHA/tr/rehber/` › title; TR
  `isPartOf` = `/ATHA/tr/#website`), FAQPage (= the visible FAQ), Person. Replace every model URL/`@id`.
- `mentions` becomes a list: `[{"@id": "https://guledaaydemir.github.io/ATHA/#app"}, …]` + every object printed by
  `python3 -I _daily-guides/xapp.py jsonld <KEY…>` for the companion apps you card in the body.

## 4. Body (keep the model's order and classes)
1. Header: copy the model's. Language switcher right after the logo (pages with a twin only); EN page marks EN current:
   `<nav class="atha-lang" aria-label="Language / Dil"><a href="/ATHA/guides/<slug>.html" hreflang="en" lang="en" aria-current="page"><span class="atha-visually-hidden">English </span>EN</a><a href="/ATHA/tr/rehber/<tr-slug>.html" hreflang="tr" lang="tr"><span class="atha-visually-hidden">Türkçe </span>TR</a></nav>`
   (TR page: same nav, `aria-current="page"` on the TR link).
2. Breadcrumb, h1, byline "By Gül Eda Aydemir, indie iOS developer · Updated `<time datetime="YYYY-MM-DD">` · N min read"
   (TR: keep the model's "Yazan: Gül Eda Aydemir, bağımsız iOS geliştirici · Güncellendi: … · N dk okuma").
3. `.atha-answer` Quick answer (40–70 words, names "ATHA: Breathing Exercises" as a free iPhone app) → `.atha-safety`
   (keep for any breathing-technique topic) → `.atha-toc` (one link per h2 id).
4. `.atha-article__body`: h2s with ids phrased as real questions; `.atha-steps`, `.atha-checklist`,
   `.atha-tablewrap > table.atha-pattern atha-pattern--fit` as needed. Optional browser pacer: copy the model's
   `<section class="atha-pacer" data-atha-pacer …>` and keep `pacer.js`. Exact preset timings only from llms.txt.
5. `.atha-trycard` (copy the model's `<aside>`) with ONE real screenshot on each page (the TR model's trycard already
   has `session-box`; swap it if another screen fits better). Markup, src always absolute `/ATHA/…`:
   `<figure class="atha-trycard__shot"><img src="/ATHA/assets/img/screens/<f>-600.webp" srcset="/ATHA/assets/img/screens/<f>-600.webp 600w, /ATHA/assets/img/screens/<f>-1206.webp 1206w" sizes="(max-width: 640px) 84px, 128px" width="600" height="<h>" alt="<what is visible>" loading="lazy" decoding="async" /></figure>`
   Files (all 600 wide; h=1304 unless noted): `home`/`how-daily` (Home), `how-daily-tr` (Home, Turkish UI),
   `explore` (h 931), `how-explore`, `how-explore-tr`, `session` (Slow Breathing), `session-box` (Box), `visuals`,
   `garden`, `insights` (h 979), `themes`. Apple Watch: `watch-300.webp` 300x283, srcset `watch-416.webp 416w`
   (copy from `guides/woke-up-at-3am.html`). On TR pages prefer the `-tr` files;
   other shots show English UI, so describe them honestly. Alt texts per id: `shots` in ATHA.json.
6. Optional companion card (0–2): a line `[[app:KEY|shotId|Short caption.]]` on its own line, inside a section that
   explains the link (use the `angle` from `companions`; say only what that app's profile says). Always give a short
   caption (without one the caption repeats the whole alt text). Ids: `python3 -I _daily-guides/xapp.py list`.
7. FAQ `<h2 id="faq">` + `.atha-faq` details (3–5, same text as FAQPage) → `<h2 id="atha">Where does ATHA fit in?</h2>`
   (TR "ATHA nerede devreye girer?") → `.atha-signoff` (copy the model's block: icon, one warm line, then
   `&#8212; Gül Eda, @solo.stasera` with its two links; add it on TR pages too, the TR model lacks it) →
   `<h2 id="sources">` + `.atha-sources ol` (2–4 sources you opened: NHS, Cleveland Clinic, Mayo Clinic, ALA…,
   "· Last updated <date>") → `.atha-disclaimer` → "Keep reading" `.atha-related` (3 existing guides, same language).
8. `.atha-ctaband` and footer from the model; scripts `atha.js`, `cta.js` (+ `pacer.js` if used); keep the Cloudflare
   beacon line just before `</body>` (copy it from the model, unchanged).
- Store links: EN `https://apps.apple.com/app/id6807887691`, TR `https://apps.apple.com/tr/app/id6807887691`, each with
  a unique `data-atha-store="guide-<short>-<place>"` (TR: end with `-tr`). Do not add `pt`/`ct` (atha.js does).
- TR: write natively ("sen"), Turkish UI names from llms.txt with the English in brackets once; emergency number 112.

## 5. Expand cross-app tokens (after the body is final)
```
python3 -I _daily-guides/xapp.py expand ATHA/guides/<slug>.html --lang en --source ATHA
python3 -I _daily-guides/xapp.py expand ATHA/tr/rehber/<tr-slug>.html --lang tr --source ATHA
grep -c '\[\[app' ATHA/guides/<slug>.html ATHA/tr/rehber/<tr-slug>.html   # must print 0 for both
```
Never put a token in a comment, the head or JSON-LD (it would be expanded there too).

## 6. OG images (no repo tool; needs Google Chrome + Pillow)
Save this as `$TMPDIR/atha_og.py` (outside the repo), then run from the repo root, e.g.
`python3 $TMPDIR/atha_og.py og-<slug>.jpg en "Guide · Calm" "<short h1>" "<one-line sub>" /ATHA/assets/img/screens/how-daily-600.webp`
and `… og-tr-<tr-slug>.jpg tr "Rehber · Sakinlik" "…" "…" /ATHA/assets/img/screens/how-daily-tr-600.webp`. Look at both jpgs.
```python
import sys, subprocess, tempfile, html, os
from PIL import Image
name, lang, eyebrow, title, sub, shot = sys.argv[1:7]
e, root = html.escape, os.getcwd()
pill = {"en": "ATHA · Free · No account · Data Not Collected", "tr": "ATHA · Ücretsiz · Hesap yok · Veriler Toplanmaz"}[lang]
doc = f"""<html lang="{lang}"><body style="margin:0;width:1200px;height:630px;overflow:hidden;font-family:-apple-system,'Helvetica Neue',sans-serif;color:#f7f4ff;background:radial-gradient(circle at 88% 18%,#3b2c7e 0,#16133a 40%,#070914 78%)">
<div style="position:absolute;left:72px;top:88px;width:660px"><p style="margin:0 0 20px;color:#f5a681;font-weight:700;font-size:22px;letter-spacing:.08em;text-transform:uppercase">{e(eyebrow)}</p>
<h1 style="margin:0 0 22px;font-size:56px;line-height:1.1;font-weight:800">{e(title)}</h1><p style="margin:0;color:#c7c3d0;font-size:26px;line-height:1.45">{e(sub)}</p></div>
<div style="position:absolute;left:72px;bottom:50px;border:1.5px solid rgba(146,122,255,.6);border-radius:30px;padding:12px 22px;font-size:20px">{e(pill)}</div>
<div style="position:absolute;right:80px;top:28px;width:272px;height:574px;border-radius:46px;border:5px solid #2c2850;overflow:hidden;background:#000"><img src="file://{root}{shot}" style="width:100%;display:block"></div></body></html>"""
t = tempfile.mkdtemp(); open(t + "/og.html", "w", encoding="utf-8").write(doc)
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--allow-file-access-from-files", f"--user-data-dir={t}/p", "--window-size=1200,630", "--virtual-time-budget=4000", f"--screenshot={t}/og.png", f"file://{t}/og.html"],
               check=True, capture_output=True, timeout=120)
Image.open(t + "/og.png").convert("RGB").crop((0, 0, 1200, 630)).save(f"ATHA/assets/img/og/{name}", "JPEG", quality=84, optimize=True, progressive=True)
print("wrote ATHA/assets/img/og/" + name)
```
Keep the title ≤ 3 lines at 56px (about 45 characters).

## 7. Register by hand (all inside ATHA/)
1. `ATHA/content/guides.json` → append to `items`: `{"slug","title","summary","category"` (sleep|stress|focus|habits|basics)
   `,"tags":[…],"intent","readMinutes","updated":"YYYY-MM-DD","featured":false,"order":<max+1>,"status":"published"}`
   (copy the `pursed-lip-breathing` item's shape; max order: `grep -o '"order": [0-9]*' ATHA/content/guides.json | sort -t' ' -k2 -n | tail -1`).
2. `ATHA/tools/build-sitemap.mjs` (pairs only): add `['tr/rehber/<tr-slug>.html', '<today>']` to `TR_PAGES`, add
   `['guides/<slug>.html', 'tr/rehber/<tr-slug>.html']` to `PAIRS`, set `'guides/'` (STATIC_PAGES) and `'tr/rehber/'`
   (TR_PAGES) to today. Then `cd ATHA && node tools/build-sitemap.mjs && cd ..` (prints the URL count; diff must
   show only your new URLs and the 2 dates).
3. `ATHA/guides/index.html`: one `<li><a class="atha-card" …>` (copy a neighbour: meta "Calm · N min read", title,
   one-line text, "Updated <time>") in the fitting section (`g-calm`, `g-sleep`, `g-work`, `g-resp`); add an Article
   entry (`@id` …#article, url, headline) to the CollectionPage `hasPart`; set its `dateModified` to today.
4. `ATHA/tr/rehber/index.html`: same card in Turkish ("Uyku · 7 dk okuma", "Güncellendi: <time>") in the
   `#tr-guides-title` grid, plus a `hasPart` entry with `"inLanguage": "tr"`.
5. `ATHA/llms.txt`: EN line `- [Title](URL): what it covers` in "## Pages" just before the "Breathing resets for
   creators" line; TR line at the end of the "## Türkçe" list (before "## Optional").
6. `ATHA/llms-full.txt`: one `Q:`/`A:` block (3-space indented, ends `   Guide: <EN URL>`) right before
   "Q: Does ATHA replace therapy or medication?"; TR URL with its title in the "Turkish pages" list.
7. Optional: link the new guide from the "Keep reading" list of 1–2 closely related existing guides.

## 8. Check
```
python3 -I _daily-guides/check.py ATHA/guides/<slug>.html ATHA/tr/rehber/<tr-slug>.html ATHA/guides/index.html ATHA/tr/rehber/index.html
python3 -I -c "import re,json,sys;[json.loads(b) for f in sys.argv[1:] for b in re.findall(r'<script type=\"application/ld\+json\">(.*?)</script>',open(f).read(),re.S)];print('json-ld ok')" ATHA/guides/<slug>.html ATHA/tr/rehber/<tr-slug>.html ATHA/guides/index.html ATHA/tr/rehber/index.html
python3 -I -c "import json;json.load(open('ATHA/content/guides.json'));print('guides.json ok')"
git status --short ATHA
```
check.py must say 0 errors (it runs the `forbidden` regexes, checks App Store link, screenshot, sitemap + llms.txt
presence, beacon and exact-case paths). Keep temp files (OG script, screenshots) outside the repo.

## 9. Final checklist
- [ ] New: `ATHA/guides/<slug>.html`, `ATHA/tr/rehber/<tr-slug>.html`, `ATHA/assets/img/og/og-<slug>.jpg`, `og-tr-<tr-slug>.jpg`.
- [ ] Changed only: `content/guides.json`, `tools/build-sitemap.mjs`, `sitemap.xml`, `guides/index.html`,
      `tr/rehber/index.html`, `llms.txt`, `llms-full.txt` (+ optional Keep-reading links).
- [ ] hreflang trio + switcher identical on both pages; canonical self; css `?v=6`; beacon present; no `[[` left.
- [ ] Answer box, safety note, ≥ 1 real screenshot per page, FAQ = FAQPage, sign-off, 2–4 opened sources, disclaimer.
- [ ] No treatment/cure claims, no measuring/tracking claims, no Premium/Android/iCloud claims, never "the best".
