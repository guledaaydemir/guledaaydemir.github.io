# Recipe: publish one new Solo.Swipe guide (hand-written HTML, EN + TR)

Solo.Swipe's site is plain hand-written HTML: no generator, no build step. Run commands from the repo
(or worktree) root and change files only inside `solo.swipe/`. Paths are case-sensitive on GitHub Pages
(macOS is not), so copy paths exactly. Facts: `solo.swipe/llms.txt`, `solo.swipe/_ai-facts.md`, and the
profile `_daily-guides/apps/solo.swipe.json` (read its `rules` and `forbidden` before writing).

## 1. Files, URLs, languages
Every new guide is written twice, natively (Turkish uses "sen"), as one EN/TR pair:
- EN `solo.swipe/guides/<slug>/index.html` → `https://guledaaydemir.github.io/solo.swipe/guides/<slug>/`
- TR `solo.swipe/tr/rehber/<tr-slug>/index.html` → `https://guledaaydemir.github.io/solo.swipe/tr/rehber/<tr-slug>/`

Slugs: lowercase ASCII words joined by hyphens, from the searched phrase (TR without diacritics:
ç→c ğ→g ı→i ö→o ş→s ü→u). Always a folder with `index.html`; the three `guides/*.html` files are legacy.
Run `ls solo.swipe/guides solo.swipe/tr/rehber` first, so you don't reuse a slug.

## 2. Copy the models
```sh
mkdir -p solo.swipe/guides/<slug> solo.swipe/tr/rehber/<tr-slug>
cp solo.swipe/guides/iphone-storage-full/index.html solo.swipe/guides/<slug>/index.html
cp solo.swipe/tr/rehber/iphone-saklama-alani-dolu/index.html solo.swipe/tr/rehber/<tr-slug>/index.html
```
Keep everything that is site chrome: the inline `<style>` block, `<link rel="stylesheet"
href="/solo.swipe/assets/site.css">` (this site uses no CSS version strings), the skip link, background divs,
header and menu, footer, "More apps" section, `.ss-sticky` bar and the Cloudflare beacon line just before
`</body>`. Replace everything that belongs to the old article. When you finish, `grep -n 'storage-full\|saklama-alani-dolu\|tr-saklama' <your two files>` may
only show related-guide links you added on purpose (no old canonical, og:url, @id, ct= or image).
To use a screenshot figure, also copy the `.shot-one` / `.shot-pair` CSS lines from
`solo.swipe/guides/find-blurry-photos-iphone/index.html` (`grep -n 'shot-one\|shot-pair'`) into your `<style>`.

## 3. Head (EN shown; TR mirrors it)
- `<title>`: the searched phrase first, ≤ 60 chars. `meta description`: 140–160 chars, plain.
- `canonical` = the page's own URL. Use the same three alternates in BOTH files: `hreflang="en"` → EN URL,
  `hreflang="tr"` → TR URL, `hreflang="x-default"` → EN URL.
- Open Graph: `og:type` article, `og:site_name` Solo.Swipe, `og:locale` en_US plus `og:locale:alternate` tr_TR
  (swapped on TR), and `og:title`, `og:description`, `og:url`.
- OG image: reuse the site default, never create one.
  - EN: `https://guledaaydemir.github.io/solo.swipe/assets/og-image.jpg`
  - TR: `https://guledaaydemir.github.io/solo.swipe/assets/og/tr-home.jpg`
  - Both are 1200×630. Copy the `og:image:alt` text from `solo.swipe/guides/index.html` or
    `solo.swipe/tr/index.html`.
- Dates and Twitter: `article:published_time` and `article:modified_time` = today. Give the `twitter:*` tags
  the same title, description, image and alt.
- Keep `robots`, `author`, `theme-color`, `color-scheme`, `apple-itunes-app` (app-id=6761368690) and the favicons.
- JSON-LD `@graph` (edit the model's, keep its shape):
  - `Article`. Fields:
    - `@id` = `<url>#article`; also `headline`, `description`, `url`, `mainEntityOfPage`.
    - `inLanguage` en/tr; `datePublished` and `dateModified` = today.
    - `image` (an ImageObject: the OG image, 1200×630).
    - `author` = Person `https://guledaaydemir.github.io/#person`; `publisher` = the same `@id`.
    - `about` (2–3 Things), `wordCount`, and `citation` (one CreativeWork `url` per source).
    - `mentions`: `{"@id": "https://guledaaydemir.github.io/solo.swipe/#app"}` first, then every object
      printed by `python3 -I _daily-guides/xapp.py jsonld <companion keys used on the page>`.
  - `BreadcrumbList`. EN: Solo.Swipe (`/solo.swipe/`) › Guides (`/solo.swipe/guides/`) › short name.
    TR: Solo.Swipe (`/solo.swipe/tr/`) › short name.
  - `FAQPage`, with the same questions and answers as the visible FAQ, word for word.

## 4. Body (inside `<main id="main" class="doc">` › `<article>`, in this order)
1. Breadcrumbs nav, `.kicker`, one `<h1>` (the second half may sit in `<span>` for the gradient), and a
   `.byline` (By Gül Eda Aydemir, indie iOS developer · Updated `<time datetime="YYYY-MM-DD">` · N min read).
2. `.quick-answer` (`<h2>Quick answer</h2>`, TR `Kısa cevap`): 40–70 words that answer the title. Include one
   self-contained sentence naming the app, e.g. "Solo.Swipe is a free iPhone and iPad app (with ads, Pro
   optional) that …".
3. `.lede` paragraph, then `nav.toc` linking every H2.
4. 4–6 `<h2 id="…">` sections phrased the way people search ("Why is my iPhone still full after deleting
   photos?"). Each opens with `<p class="answer-first"><strong>Short answer.</strong> …</p>`. Use these
   formats from the model:
   - steps as `<ol>`;
   - menu paths as `<span class="kbd">Settings › General › iPhone Storage</span>`;
   - tables inside `<div class="table-wrap">`;
   - `<ul class="checklist">` for checklists;
   - `div.callout` for tips.
5. The app section: `<h2 id="solo-swipe">Where does Solo.Swipe help?</h2>` with the disclosure ("I make it, so
   weigh this accordingly."), the `aside.ss-tryit` (the in-text CTA) and a
   `div.callout.honest` saying where it doesn't help.
6. Optional companion section (see section 6 below), then the FAQ: `<h2 id="faq">Questions</h2>` (TR `<h2 id="sss">Sık sorulan
   sorular</h2>`), with 3–5 `<details class="faq-item">` blocks; the first one has `open`.
7. `<h2 id="read-next">Related guides</h2>`: a `div.next-links` holding 2–4 `a.guide-card` links to existing
   Solo.Swipe guides in the same language.
8. `<h2 id="sources">Sources</h2>` (TR `id="kaynaklar"`, Kaynaklar): a `<ul class="sources">` with 2–4 dated,
   checked sources (Apple Support first), then `<p class="table-note">Checked on <date>.</p>`. On TR pages,
   English sources get `hreflang="en"` and "(İngilizce)".
9. Sign-off (the site had none; use exactly this, adapted per language):
   ```html
   <div class="callout signoff">
     <p>Thanks for reading. If this helped, or if I got something wrong, I'd love to hear from you.</p>
     <p>&#8212; <a class="inline-link" href="/about/">Gül Eda</a>, <a class="inline-link" href="https://instagram.com/solo.stasera" rel="noopener">@solo.stasera</a> · <a class="inline-link" href="mailto:solostaseraofficial@gmail.com?subject=Solo.Swipe">solostaseraofficial@gmail.com</a></p>
   </div>
   ```
   TR first line: "Okuduğun için teşekkürler. İşine yaradıysa ya da bir yeri yanlış yazdıysam, bana yaz."
10. Keep the model's closing `aside.ss-tryit` with a new `<h2>` and text; it stays the end CTA.

App Store links: replace `ct=web-swipe-storage-full` everywhere (header, menu, both asides, sticky bar). Use
`ct=web-swipe-<slug>` on EN and `ct=web-swipe-tr-<tr-slug>`, both cut to 30 characters. TR links use
`https://apps.apple.com/tr/app/apple-store/id6761368690?pt=128720446&amp;ct=…&amp;mt=8`. Keep `&amp;`.

## 5. Screenshots (at least one real Solo.Swipe screen per page)
The ids, files and sizes are in the profile (`shots`): swipe, duplicates, photo-types, albums,
smart-modes, streak. Use root-absolute `src` values. check.py requires at least one image from
`/solo.swipe/assets/shots/`; a companion card's screenshot doesn't count.
```html
<figure class="shot-one"><img src="/solo.swipe/assets/shots/shot-1-600.webp" srcset="/solo.swipe/assets/shots/shot-1-600.webp 600w, /solo.swipe/assets/shots/shot-1-1206.webp 1206w" sizes="(max-width: 560px) 70vw, 280px" width="600" height="1299" loading="lazy" decoding="async" alt="…"><figcaption>…</figcaption></figure>
```
How to fill it:
- `width`/`height` = the real size of the `src` file (from the profile, or
  `sips -g pixelWidth -g pixelHeight <file>`).
- 2× pairs: `shot-N-600` ↔ `shot-N-1206`; `shot-3-list-480` (480×654) ↔ `shot-3-list-929`.
- Alt: the profile's alt in the page language. Captions: honest notes, e.g. shot-2 shows the Turkish UI;
  shot-4 and shot-5 are pre-5.0 screens.
- TR pages use the same files.

## 6. Cross-app cards (companions: DUMP, solora, SHOOTS, solo.shots)
Use a companion only where it truly fits, with one H2 such as "Turn the keepers into a post". Put the token
alone in a paragraph, e.g. `<p>[[app:DUMP]]</p>` or `<p>[[app:solora|today-big3]]</p>`. Look up screenshot
ids with `python3 -I _daily-guides/xapp.py list`. Then expand it:
```sh
python3 -I _daily-guides/xapp.py expand solo.swipe/guides/<slug>/index.html --lang en --source solo.swipe
python3 -I _daily-guides/xapp.py expand solo.swipe/tr/rehber/<tr-slug>/index.html --lang tr --source solo.swipe
python3 -I _daily-guides/xapp.py jsonld DUMP          # paste these objects into Article "mentions"
```
Never write a token inside a comment or `<script>`, because expand would replace it there too. No `[[` may
remain.

## 7. Register the guide (only these files; never the root hubs, which hub.py handles)
1. `solo.swipe/guides/index.html` (EN):
   - Add an `<li><a class="guide-card">` to the best `<section class="cluster">`, with h3, p, and
     `.guide-meta` (`<span class="new">New</span>`, `Published <time datetime>`, `.tag`).
   - Append a `ListItem` (next `position`, name, url) to the JSON-LD `ItemList`, raise `numberOfItems` by
     1, and set `dateModified` to today.
2. `solo.swipe/tr/index.html`: add an `<a class="guide-card"><h3>…</h3><p>…</p></a>` to `#rehberler
   .guide-grid`, and a `<li>` to the footer list under `ss-ft-app`.
3. `solo.swipe/sitemap.xml`: add two `<url>` blocks, copying the `iphone-storage-full` and
   `iphone-saklama-alani-dolu` entries. Each gets `loc`, `lastmod` (today), the same hreflang trio, and an
   `<image:image>` (the -1206 screenshot or the OG image).
4. `solo.swipe/llms.txt`:
   - Add `- <Title>: <EN URL>` to the guide list under `## Key pages`.
   - Optionally add a one-line answer under `## Short answers`.
   - Add `- <TR title>: <TR URL>` under `## Türkçe (Turkish pages)`.
5. Recommended: link the new guide from the "Related guides" of 1–2 closely related existing guides
   (EN → EN, TR → TR).

## 8. Check, then finish
```sh
python3 -I _daily-guides/check.py solo.swipe/guides/<slug>/index.html solo.swipe/tr/rehber/<tr-slug>/index.html
python3 -I _daily-guides/check.py solo.swipe/guides/index.html solo.swipe/tr/index.html   # links only
python3 -I -c "import xml.dom.minidom as m; m.parse('solo.swipe/sitemap.xml'); print('sitemap ok')"
```
You need 0 errors; also fix warnings about title or description length and word count (900–1,500 words
per language). Read both pages once from top to bottom for leftovers from the model.

Files a new guide adds or changes:
- New: `guides/<slug>/index.html` and `tr/rehber/<tr-slug>/index.html`.
- Changed: `guides/index.html`, `tr/index.html`, `sitemap.xml` and `llms.txt`, plus any related guides you
  linked from.
