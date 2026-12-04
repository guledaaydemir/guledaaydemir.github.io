# Recipe: publish ONE new DUMP guide (EN + TR pair)

Site `https://guledaaydemir.github.io/DUMP/` guides are **hand-written HTML**. You copy a model page, rewrite it,
render its cover with the covers tool, then register it by hand in 4 files. Run every command from the repo root;
edit only `DUMP/`. Never edit between `<!-- ideas:start -->` and `<!-- ideas:end -->` (owned by `DUMP/tools/ideas/build.py`).

## 1. Read first
- Facts (the only truth about the app): `DUMP/llms.txt` (DUMP 3.0.1), `DUMP/faq.html`, `DUMP/index.html`.
  Turkish UI names: the line "The app's Turkish UI names" in `DUMP/llms.txt`.
- `_daily-guides/apps/DUMP.json`: `rules`, `forbidden`, `companions`, `shots`, `seed_questions`.
- Avoid repeats: `python3 -I _daily-guides/inventory.py DUMP`; demand: `python3 -I _daily-guides/suggest.py "<seed>"`.

## 2. Files you create
| File | Model to copy (then rewrite all text) |
| --- | --- |
| `DUMP/guides/<slug>.html` | `DUMP/guides/what-is-a-carousel-post.html` (relative `../` paths) |
| `DUMP/tr/rehber/<tr-slug>.html` | `DUMP/tr/rehber/instagram-kaydirmali-post.html` (`../../` paths) |
| `DUMP/assets/covers/<slug>.jpg`, `-1200.webp`, `-600.webp` | made by the covers tool (step 6); TR page reuses them |

Slugs: lowercase ASCII, hyphens; TR slug in Turkish, transliterated (ı→i ş→s ğ→g ç→c ö→o ü→u), e.g. `kaydirmali-birlesik-post`.
Pairing reference (an EN guide that has a twin): `DUMP/guides/how-to-pick-photos-for-a-photo-dump.html`
(hreflang lines 13–15, og:locale 30–31, switcher line 204). For an EN-only guide skip all TR items.

## 3. Head (both pages)
- `<title>` ≤ 60 chars, description 140–160, canonical = own absolute URL (`/DUMP/` upper case).
- `<link rel="alternate" hreflang="en|tr|x-default">` (x-default → EN), `og:locale` en_US + `og:locale:alternate` tr_TR
  (TR page: tr_TR + en_US); identical URLs on both pages.
- `og:image`/`twitter:image` = `https://guledaaydemir.github.io/DUMP/assets/covers/<slug>.jpg` (1200x630) on BOTH pages,
  `og:image:alt`/`twitter:image:alt` = the cover's `alt`.
- CSS: EN `../assets/dump.css?v=20261103`, TR `../../assets/dump.css?v=20261103` (the TR model has no `?v`: add it).
- JSON-LD, three separate `<script type="application/ld+json">` blocks as in the model:
  Article (headline, description, `image` [cover jpg, a `/DUMP/shots/…-1206.webp`], datePublished = dateModified = today,
  inLanguage, author/publisher `{"@id":"https://guledaaydemir.github.io/#person"}`, wordCount, `about` Things),
  BreadcrumbList (EN: DUMP › Guides › title; TR: DUMP `/DUMP/tr/` › title) and FAQPage (= the visible FAQ).
- `mentions` becomes a list: `[<the model's MobileApplication object unchanged (EN @id …/DUMP/#app; TR @id …/DUMP/tr/#app,
  TRY)>, …]` + every object printed by `python3 -I _daily-guides/xapp.py jsonld <KEY…>` for the companions you card.

## 4. Body (keep the model's order and classes)
1. Header/drawer from the model. Language switcher inside `.navlinks`, before the nav toggle; EN page:
   `<div class="langsw" role="group" aria-label="Language / Dil"><a href="<slug>.html" hreflang="en" lang="en" title="English" aria-current="true">EN</a><a href="../tr/rehber/<tr-slug>.html" hreflang="tr" lang="tr" title="Türkçe">TR</a></div>`
   TR page: `aria-label="Dil / Language"`, links `../../guides/<slug>.html` and `<tr-slug>.html`, `aria-current` on TR.
2. Hero: `p.crumb` (EN `DUMP / Guides / <topic>`; TR `DUMP / <a href="../../tr/#rehberler">Rehberler</a> / …`: there is
   no /DUMP/tr/rehber/ index page), `span.eyebrow` "Guide · <topic>" / "Rehber · …", `h1.h1` with `<span class="g">`
   second line, `p.guide-meta`, byline "By Gül Eda Aydemir, indie iOS developer · Published <time>" (TR model's
   "Yazan: … bağımsız iOS geliştiricisi · Güncelleme: <time>"), `figure.guide-cover` (copy the EN model's line, swap slug
   and alt; the TR model has no cover: add it with `../../assets/covers/…` and a Turkish alt).
3. `.answer` ("Quick answer:" / "Kısa cevap:", 40–70 words, names "DUMP: Carousel & Collage" as a free iPhone app) →
   `nav.toc` → h2s phrased as real questions (ids), each opened by a `p.lead-answer` one-sentence answer.
4. At least ONE real screenshot per page. ALWAYS absolute `/DUMP/shots/` paths (check.py ignores relative `../shots/`,
   which is why the models themselves fail it):
   ```
   <figure class="g-fig">
     <div class="device"><img src="/DUMP/shots/<f>-600.webp" srcset="/DUMP/shots/<f>-600.webp 600w, /DUMP/shots/<f>-1206.webp 1206w" sizes="(max-width: 640px) 47vw, 220px" width="600" height="1304" loading="lazy" decoding="async" alt="<what is visible>"></div>
     <figcaption><b>Lead.</b> One line.</figcaption>
   </figure>
   ```
   Two side by side: `<figure class="g-figs"><div class="pair2">` + two `.device` divs + one figcaption (see
   `guides/best-photo-dump-apps.html` line 383). Files (all 600x1304, English UI): `carousel-preview-in-order`,
   `random-dump-setup`, `swipe-carousel-editor`, `grid-filled`, `grid-layouts`, `template-dump-it`, `canvas-preview`,
   `caption-generator`, `stickers`, `frames-polaroids`, `canvas-sticker`. Alt texts per id: `shots` in DUMP.json; on TR
   pages say "(İngilizce arayüz)" where UI text is visible.
5. `aside.try-card` mid-page (`data-ct="guide-<short>-mid"`; TR `tr-rehber-<short>-orta`).
6. Optional companion card (0–2): `[[app:KEY|shotId|Short caption.]]` alone on its own line inside a section that
   explains the fit (use the `angle` from `companions`; claim only what that app's profile says). Always give a short
   caption. Ids: `python3 -I _daily-guides/xapp.py list`.
7. FAQ `h2#faq` + `.faq-list` details (3–5) → `.guide-cta` (`data-ct="guide-<short>"`; TR `tr-rehber-<short>-son`) →
   `.signoff` (copy the model's block: one warm line, `&#8212; Gül Eda, @solo.stasera`, small line; add it to the TR
   page too, the TR model lacks it; TR icon path `../../appicon-128.webp`) → `h2#sources` + `ul.sources` (2–4 sources you
   opened; drop the model's "checked against the source code" line, you did not do that) → `h2#related` +
   `.related` with 3 existing guides of the same language.
8. Footer, stickybar and the Cloudflare beacon line before `</body>`, unchanged from the model.
- Store links: EN `https://apps.apple.com/app/id6798248086`, TR `https://apps.apple.com/tr/app/id6798248086`, each with a
  unique `data-ct`; never add `pt`/`ct` yourself (motion.js does). TR: native Turkish ("sen").

## 5. Expand cross-app tokens (after the body is final)
```
python3 -I _daily-guides/xapp.py expand DUMP/guides/<slug>.html --lang en --source DUMP
python3 -I _daily-guides/xapp.py expand DUMP/tr/rehber/<tr-slug>.html --lang tr --source DUMP
grep -c '\[\[app' DUMP/guides/<slug>.html DUMP/tr/rehber/<tr-slug>.html   # must print 0 for both
```
Never put a token in a comment, the head or JSON-LD.

## 6. Cover (1200x630, headless Chrome + Pillow, ~2 s)
Add one object to the `covers` list in `DUMP/tools/covers/covers.json` (read its `_help`), e.g.
`{"slug": "<slug>", "bg": "cafe-orange-drink", "art": {"type": "fan", "photos": ["flowers-hat", "cafe-croissant-smile", "nice-sunset-beach"]}, "screen": {"type": "preview", "title": "Calm Dump", "count": 8, "photo": "flowers-hat"}, "alt": "<what the cover shows>"}`.
art.type fan|grid|pick|seamless|ratios|zoom; screen.type preview|editor|grid|caption. For `editor`, `grid`, `caption`
copy the fields of an existing entry of that type (`caption` lines must be real app strings: reuse existing ones).
Photos: names in `DUMP/tools/covers/photos/` without `.jpg`; pick ones not used by the neighbouring covers.
```
python3 DUMP/tools/covers/build.py --only <slug>
```
Look at `DUMP/assets/covers/<slug>.jpg`. Expected changes: `covers.json`, `cache.json`, 3 new cover files.

## 7. Register by hand (all inside DUMP/)
1. `DUMP/guides/index.html`: a `post-card` (copy a neighbour: cover `-600/-1200` webp, `tag`, h3, one line,
   "N min read · <time>") in the fitting section (`g-start`, `g-habits`, `g-sizes`, `g-collage`, `g-apps`, or a seasonal
   one); a new last `ListItem` in the ItemList (`position` = last + 1, name, url); hero line "<N+1> guides · … · Last
   updated <time datetime="today">"; CollectionPage `dateModified` = today; with a TR twin, add its link to the
   "Türkçe rehberler" paragraph (`#g-tr`) before "DUMP Türkçe".
2. `DUMP/tr/index.html`: in `#rehberler`'s `grid grid-3`, a `<a class="guide-card rv" data-d="1|2|3" href="rehber/<tr-slug>.html">`
   with `span.tag`, h3, p, `span.rt` "N dk okuma".
3. `DUMP/sitemap.xml`: EN `<url>` (loc, lastmod today, changefreq monthly, priority 0.7, the 3 `xhtml:link` alternates if
   paired, optional `<image:image>`) after the last `/DUMP/guides/` entry, before `privacypolicy.html`. TR `<url>` with the
   same alternates after the last `/DUMP/tr/rehber/` entry, just before `<!-- ideas:start`.
4. `DUMP/llms.txt`: EN line `- [Title](URL): what it covers` as the last item of "## Guides (answer-first…)" (before
   "## Turkish pages"); TR line `- [Başlık](URL): … Pairs with the English <x> guide.` before "- The app's Turkish UI names".
5. Optional: link the new guide from the `.related` block of 1–2 closely related guides.

## 8. Check
```
python3 -I _daily-guides/check.py DUMP/guides/<slug>.html DUMP/tr/rehber/<tr-slug>.html DUMP/guides/index.html
python3 -I _daily-guides/check.py --since HEAD | awk '/^\[/{p=($2 ~ /^DUMP\//)} p'   # DUMP/tr/index.html etc., links only
python3 -I -c "import re,json,sys;[json.loads(b) for f in sys.argv[1:] for b in re.findall(r'<script type=\"application/ld\+json\">(.*?)</script>',open(f).read(),re.S)];print('json-ld ok')" DUMP/guides/<slug>.html DUMP/tr/rehber/<tr-slug>.html DUMP/guides/index.html
python3 -I -c "import xml.dom.minidom as m;m.parse('DUMP/sitemap.xml');print('sitemap ok')"
git status --short DUMP
```
Never pass `DUMP/tr/index.html` to check.py by name (it is the TR home, not a guide: it would get guide checks and fail).
All lines must be `[ok]` (check.py runs the `forbidden` regexes, App Store link, screenshot, beacon, sitemap/llms presence
and exact-case paths). Keep temp files outside the repo.

## 9. Final checklist
- [ ] New: `DUMP/guides/<slug>.html`, `DUMP/tr/rehber/<tr-slug>.html`, `DUMP/assets/covers/<slug>.jpg|-1200.webp|-600.webp`.
- [ ] Changed only: `tools/covers/covers.json`, `tools/covers/cache.json`, `guides/index.html`, `tr/index.html`,
      `sitemap.xml`, `llms.txt` (+ optional related links). Nothing inside the ideas markers.
- [ ] hreflang trio + switcher identical on both pages; canonical self; css `?v=20261103`; beacon; no `[[` left.
- [ ] Answer box, ≥ 1 real `/DUMP/shots/` screenshot per page, FAQ = FAQPage, sign-off, 2–4 opened sources.
- [ ] No Premium price, Caption Generator never "AI"; DUMP never posts, uploads, asks for location or identifies faces;
      iPhone/iPad iOS 18.6+ only; free vs Premium limits as in DUMP.json; cover/example photos only the developer's own;
      never "the best"; comparisons dated and disclose the developer made DUMP.
