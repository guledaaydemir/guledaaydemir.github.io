# Recipe: publish one new Solora guide (hand-written HTML, EN + TR)

Solora's site is plain hand-written HTML with shared CSS. There is no generator and no build step. Run
commands from the repo (or worktree) root and change files only inside `solora/`. Paths are case-sensitive.

Facts come from `solora/llms.txt` (v3.2), `solora/index.html`, `solora/support.html` and
`solora/privacypolicy.html`, plus the profile `_daily-guides/apps/solora.json`; obey its `rules` and
`forbidden`. Site name: "Solora: AI Life Planner". The App Store lists it as "Solora: AI Daily Planner";
say so once, near the end CTA.

## 1. Files, URLs, languages
Write every guide twice, natively (Turkish uses "sen"), as one EN/TR pair. EN folder by format, as the site
does: `compare/` for comparisons and "best apps", `for/` for personas and use cases, `guides/` for everything
else (how-to, problem, checklist, explainer).
- EN `solora/<folder>/<slug>/index.html` → `https://guledaaydemir.github.io/solora/<folder>/<slug>/`
- TR `solora/tr/rehber/<tr-slug>/index.html` → `https://guledaaydemir.github.io/solora/tr/rehber/<tr-slug>/`

Slugs: lowercase ASCII words joined by hyphens, from the searched phrase (TR without diacritics: ç→c ğ→g
ı→i ö→o ş→s ü→u). Run `ls solora/guides solora/compare solora/for solora/tr/rehber` first.

## 2. Copy the models
```sh
mkdir -p solora/<folder>/<slug> solora/tr/rehber/<tr-slug>
cp solora/for/travel/index.html solora/<folder>/<slug>/index.html      # EN model (Nov 2026 style)
cp solora/tr/rehber/en-onemli-3-is/index.html solora/tr/rehber/<tr-slug>/index.html   # TR model
```
For a comparison, copy `solora/compare/todoist-alternatives/index.html` as the EN model instead.
Keep the site chrome: font links, `<link rel="stylesheet" href="/solora/assets/solora.css">` and
`/solora/assets/guide.css` (no version strings on this site), header, `.subnav`, `.g-aside` (TOC, mini CTA,
QR), footer, "More apps" and the Cloudflare beacon before `</body>`. Replace every trace of the model (slug,
URLs, ids, `ct=`, dates, title, texts, FAQ, sources, the travel photos). Afterwards
`grep -n 'for/travel\|for-travel\|en-onemli' <your two files>` may only show related links you kept on purpose.

## 3. Head (EN shown; TR mirrors it)
- `<title>`: the searched phrase first, ≤ 60 chars. `meta description`: 140–160 chars.
- `canonical` = the page's own URL.
- Add the same three alternates to BOTH files, right after the canonical (`for/travel` has none; copy the
  pattern from `solora/big-3-method/index.html` lines 10–12):
  - `hreflang="en"` → EN URL
  - `hreflang="tr"` → TR URL
  - `hreflang="x-default"` → EN URL
- Open Graph: `og:locale` en_US plus `og:locale:alternate` tr_TR (TR: swapped). Fill in `og:title`,
  `og:description` and `og:url`.
- Dates: `article:published_time` and `article:modified_time` = today.
- OG image: reuse a site image, never create one. Use the same 1200×630 image, `og:image:alt` and
  `twitter:*` values in each language:
  - EN: `https://guledaaydemir.github.io/solora/img/og/og-guides.jpg`, alt "Solora guides: plan by role, pick
    a daily Big 3, review your week. By Gül Eda Aydemir."
  - TR: `…/solora/img/og/og-tr-rehber.jpg`, alt copied from `solora/tr/rehber/index.html`.
- JSON-LD `@graph`: keep the model's nodes and edit them.
  - `Article` (EN model; the TR model uses `BlogPosting`, both are fine):
    - `@id` = `<url>#article`; also `headline`, `description`, `url`, `mainEntityOfPage`.
    - `inLanguage`, `image` [OG URL], `datePublished` and `dateModified` = today, `wordCount`.
    - `author` and `publisher` = `{"@id":"https://guledaaydemir.github.io/#person"}`; `about` = the
      `solora/#app` @id; `isPartOf` and `breadcrumb`.
    - `mentions` must be an ARRAY: `[{"@id":"https://guledaaydemir.github.io/solora/#app"}, …objects printed
      by python3 -I _daily-guides/xapp.py jsonld <companion keys used on the page>]`.
  - `BreadcrumbList`:
    - EN: Solora › Guides (`/solora/guides/`) › short name.
    - TR: copy the TR model's three levels.
  - Keep `Person`, `MobileApplication` (`#app`) and `WebSite` unchanged.
  - `FAQPage`: the visible FAQ, word for word.

## 4. Body (`<main>`: `header.g-hero`, then `.g-layout` with `aside.g-aside` and `article.g-main.prose`)
1. `g-hero`:
   - crumbs, `p.eyebrow` ("Guide · Updated <d Mon YYYY>"), one `<h1>`, `p.lede`, and `p.byline` with `<time>`;
   - `div.qa`: `<p class="tag">Quick answer</p>` (TR `Kısa cevap`) followed by 40–70 words. They answer the
     title and include one self-contained sentence such as "Solora is a free iPhone and iPad planner that …".
2. In `g-aside`, update the TOC so it links every H2 except FAQ, sources and related (those carry
   `class="no-toc"` on TR), and update the mini-CTA `ct=`.
3. 4–6 `<h2 id="…">` sections phrased the way people search. Each starts with `<p class="first">` holding
   the direct answer. Available blocks:
   - `<div class="tbl"><table><caption>`
   - `<ul class="check">`
   - `<div class="note-box">`
   - `.photo-fig` (see section 5 below)
4. Keep the model's `div.try.end` (App Store badge, QR, `p.fine` limits, screenshot `figure.shot`) just
   before the FAQ: it is the one CTA in the text (the TR model also has a mid-text `div.try`; drop it). Speak
   as the developer ("I make Solora, so weigh my take accordingly") and say plainly when Solora is the wrong
   tool (profile rule 5).
5. Optional companion section (see section 6 below), then the FAQ: `<h2 id="faq">Frequently asked questions</h2>` (TR `id="sss"`)
   with `<div class="faq">` containing 3–5 `<details><summary><h3>Q</h3></summary><div class="ans"><p>A</p></div></details>`.
6. Sources: `<h2 id="sources">Sources</h2>` (TR `id="kaynaklar"`), then `<div class="sources"><ol>` with 2–4
   dated sources, then `<p>All checked on <date>.</p>`. Comparisons check each competitor's App Store page
   or website today and say so. On TR pages, mark English sources `hreflang="en"` and "(İngilizce)".
7. Sign-off: copy the `<div class="signoff">` from `solora/for/travel/index.html` (photo `gul-eda-128.webp`,
   "— Gül Eda, @solo.stasera"). On TR, translate it: "Okuduğun için teşekkürler…", "Solora'yı ben
   geliştiriyorum, yorumumu buna göre tart." It replaces the TR model's `div.author` box.
8. `<h2 id="more">Keep reading</h2>` (TR `id="ilgili"`, İlgili rehberler) with `<div class="related">` and 2–3
   `<a><small>…</small><b>…</b><span>…</span></a>` links to existing Solora guides.

Language switch: copy the `<span class="lang-sw">` from `solora/big-3-method/index.html` into the EN
`nav.navlinks`, after FAQ, and point both links at your pair; `aria-current="true"` goes on EN. The TR file
already has one; re-point it, with `aria-current` on TR.

App Store links: `ct=web-solora-<slug>` on EN and `ct=web-solora-tr-<tr-slug>` on TR, cut to 30 characters,
used on every link of the page. TR links use `https://apps.apple.com/tr/app/apple-store/id6778808618?…`.
Keep `&amp;`.

## 5. Screenshots and photos
At least one real screen per page from `/solora/img/screens/`, root-absolute. check.py requires it, and a
companion card's screenshot doesn't count.
```html
<figure class="shot"><div class="frame"><img src="/solora/img/screens/<id>-600.webp" srcset="/solora/img/screens/<id>-600.webp 600w, /solora/img/screens/<id>-1206.webp 1206w" sizes="(max-width: 640px) 230px, 230px" width="600" height="1304" loading="lazy" alt="…"></div><figcaption>…</figcaption></figure>
```
- Ids: today-big3, roles, onboarding-roles, setup-ready, tasks-by-role, new-task, assistant, weekly-review,
  insights, habit-detail, habit-timer, habit-completed. Every file is 600×1304, with a -1206 twin.
- Alt text comes from the profile. The screens are English UI; Turkish captions say "(İngilizce arayüz)".
- `.photo-fig` personal photos (`solora/img/photos/<name>-700.webp` + `-1400`) may be reused only if they
  truly fit, with the alt text they already have on another page (`grep -rn '<name>-700' solora`).

## 6. Cross-app cards (companions: ATHA, solo.swipe, solo.shots, PETO, DUMP)
Use the angle given in the profile. Put one H2 such as "Close the day with a breathing exercise", then a
token alone in a paragraph: `<p>[[app:ATHA]]</p>` or `<p>[[app:solo.shots|home-streak]]</p>`. Screenshot
ids are listed by `python3 -I _daily-guides/xapp.py list`.
```sh
python3 -I _daily-guides/xapp.py expand solora/<folder>/<slug>/index.html --lang en --source solora
python3 -I _daily-guides/xapp.py expand solora/tr/rehber/<tr-slug>/index.html --lang tr --source solora
python3 -I _daily-guides/xapp.py jsonld ATHA          # append the printed objects to Article "mentions"
```
Never put a token in a comment or `<script>`. No `[[` may remain.

## 7. Register the guide (only these files; root hubs are handled by hub.py)
1. `solora/guides/index.html`:
   - add `<a class="gx" href="/solora/…/"><small>Tag</small><h3>Title</h3><p>Summary</p><span class="meta">Updated
     <time datetime="YYYY-MM-DD">d Mon YYYY</time> · N min read</span></a>` (TR: `Güncellendi: … · N dk okuma`) to the
     matching `gx-sec` grid (Methods, Rituals, For your situation, Compare);
   - append a `ListItem` (next `position`, `url`, `name`) to the JSON-LD `ItemList`;
   - set `dateModified` to today.
2. `solora/tr/rehber/index.html`: the same three steps, in the `#g-tr` grid, with the TR card, ItemList and
   dateModified.
3. `solora/sitemap.xml`: add two `<url>` blocks shaped like the `big-3-method` / `en-onemli-3-is` pair.
   Each has `loc`, `lastmod` (today), the hreflang trio, and an `<image:image>` per screenshot (the -1206
   file).
4. `solora/llms.txt`:
   - under `## Guides (written by the developer, updated …)` add `- <Short title>: <EN URL> — <one-line
     summary>` and change that heading's date to today;
   - under `## Turkish pages (Türkçe)` add `- "<TR title>" (<English gloss>): <TR URL>`.
5. Recommended: add the new guide to the `.related` block of 1–2 closely related guides. The home pages'
   `gd-grid` (`solora/index.html`, `solora/tr/index.html`) are curated; leave them alone.

## 8. Check, then finish
```sh
python3 -I _daily-guides/check.py solora/<folder>/<slug>/index.html solora/tr/rehber/<tr-slug>/index.html
python3 -I _daily-guides/check.py solora/guides/index.html solora/tr/rehber/index.html   # links only
python3 -I -c "import xml.dom.minidom as m; m.parse('solora/sitemap.xml'); print('sitemap ok')"
```
Always pass the new pages explicitly. `check.py --since` gives `compare/` and `for/` pages only the
links-only check, because they are `index.html` files outside `/guides/`. You need 0 errors; also fix
length and word-count warnings (900–1,500 words per language).

Files a new guide adds or changes:
- New: `<folder>/<slug>/index.html` and `tr/rehber/<tr-slug>/index.html`.
- Changed: `guides/index.html`, `tr/rehber/index.html`, `sitemap.xml`, `llms.txt`, plus any related guides
  you linked from.
