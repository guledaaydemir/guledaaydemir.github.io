# Recipe: publish one new Solo.Shots guide (hand-written HTML, EN + TR)

Solo.Shots' site is plain hand-written HTML with one shared stylesheet (`solo.shots/css/subpage.css`). There
is no generator and no build step. Run commands from the repo (or worktree) root and change files only inside
`solo.shots/`. Paths are case-sensitive.

Facts come from `solo.shots/llms.txt`, `solo.shots/index.html`, `solo.shots/privacy-policy.html` and
`solo.shots/support.html`, plus the profile `_daily-guides/apps/solo.shots.json`; obey its `rules` and
`forbidden`. In particular:
- never call Solo.Shots ad-free or say it doesn't track; write "Premium removes ads";
- never quote a price;
- deleted photos go to Recently Deleted for 30 days.

## 1. Files, URLs, languages
Write every guide twice, natively (Turkish uses "sen"), as one EN/TR pair of `.html` files (this site uses
`.html` URLs, not folders):
- EN `solo.shots/guides/<slug>.html` → `https://guledaaydemir.github.io/solo.shots/guides/<slug>.html`
- TR `solo.shots/tr/rehber/<tr-slug>.html` → `https://guledaaydemir.github.io/solo.shots/tr/rehber/<tr-slug>.html`

Slugs are lowercase ASCII words joined by hyphens, from the searched phrase. In TR slugs drop the diacritics
(ç→c ğ→g ı→i ö→o ş→s ü→u). Run `ls solo.shots/guides solo.shots/tr/rehber` first.

## 2. Copy the models (a paired guide with sources)
```sh
cp solo.shots/guides/pregnancy-bump-photos-week-by-week.html solo.shots/guides/<slug>.html
cp solo.shots/tr/rehber/hamilelik-haftalik-karin-fotografi.html solo.shots/tr/rehber/<tr-slug>.html
```
Keep the site chrome: fonts, the relative `<link rel="stylesheet" href="../css/subpage.css" />` (TR:
`../../css/subpage.css`; no version strings), the header with `.lang-switch`, `.more-apps`, the footer and the
Cloudflare beacon before `</body>`. Relative links keep working because the new files sit next to the models.

Replace all pregnancy content: texts, FAQ, sources, `ct=`, ids, dates, and the footer-meta "Updated <time>".
Also fix the model's typo `aria-labeledby` → `aria-labelledby` (EN, quick-answer section).
`grep -n 'pregnancy-bump\|hamilelik\|pregnancy-bum' <your two files>` may then only show related links you
kept on purpose.

## 3. Head (EN shown; TR mirrors it)
- `<title>`: the searched phrase first, ≤ 60 chars. `meta description`: 140–160 chars.
- `canonical` = the page's own URL. Use the same three alternates in BOTH files: `hreflang="en"` → EN URL,
  `hreflang="tr"` → TR URL, `hreflang="x-default"` → EN URL.
- Open Graph: `og:locale` en_US plus `og:locale:alternate` tr_TR (TR: swapped). Fill in `og:title`,
  `og:description` and `og:url`, and give the `twitter:*` tags the same values.
- OG image: reuse a site image, never create one. Both are 1200×630:
  - EN: `https://guledaaydemir.github.io/solo.shots/og-soloshots.jpg`, alt "Solo.Shots: years of photos,
    one timelapse".
  - TR: `…/solo.shots/img/og/tr-soloshots.jpg`, alt copied from `solo.shots/tr/index.html`.
- Keep `robots`, `author`, `theme-color`, `apple-itunes-app` (app-id=6762450478), the favicons and the fonts.
- JSON-LD `@graph`: keep the model's shape.
  - `BlogPosting`:
    - `@id` = `<url>#article`; also `headline`, `description`, `url`, `mainEntityOfPage` (→ `#webpage`).
    - `image` = OG URL; `datePublished` and `dateModified` = today; `inLanguage`.
    - `author` and `publisher` = `#person`; `about` = `solo.shots/#app`.
    - EN gets `"workTranslation": {"@id": "<TR url>#article"}`; TR gets
      `"translationOfWork": {"@id": "<EN url>#article"}`.
    - Add `"mentions": [{"@id":"https://guledaaydemir.github.io/solo.shots/#app"}, …objects printed by
      python3 -I _daily-guides/xapp.py jsonld <companion keys used on the page>]`.
  - `WebPage` (`#webpage`; name, dates, inLanguage, primaryImageOfPage).
  - `BreadcrumbList`:
    - EN: Apps by Gül Eda Aydemir (`/`) › Solo.Shots › Guides › short name.
    - TR: Gül Eda Aydemir'in uygulamaları (`/tr/`) › Solo.Shots (`/solo.shots/tr/`) › short name.
  - `Person` and `MobileApplication` (`#app`) unchanged.
  - `FAQPage`, with the visible FAQ word for word.

## 4. Body (`<main id="main" class="doc">`, in this order)
1. `nav.crumbs`, then `header.doc-header`: `p.kicker` ("Guide · <topic>"), one `<h1>`, `p.standfirst`, and
   `p.byline` with Updated `<time datetime>` and N min read.
2. `section.quick` (`<h2 id="quick-title">Quick answer</h2>`, TR `Kısa cevap`): 40–70 words that answer the
   title. Include one self-contained sentence such as "Solo.Shots is a free iPhone and iPad camera app (with
   ads; Premium optional) that …".
3. `nav.toc` linking every section, including FAQ and Sources.
4. 4–6 sections, each `<section aria-labelledby="x"><h2 id="x">Question people search?</h2>`. Lead each
   with a direct answer, then use:
   - `div.table-scroll > table`;
   - `ul.checklist`;
   - `div.callout` for tips.
5. One `aside.try` after the section where the app helps (the in-text CTA, written as "I make
   Solo.Shots …"). Keep the second `aside.try` after the FAQ as the end CTA. Say plainly what the app is NOT
   (no body-fat analysis, no before/after slider, not a pregnancy tracker) where readers might expect it.
6. Optional companion section (see section 6 below).
7. FAQ: `<section id="faq" aria-labelledby="faq-title">` (TR `id="sss"`) holding 3–5
   `<div class="faq-q"><h3>Q</h3><p>A</p></div>` inside `.faq-items`.
8. Related: `section#related` with `ul.related`, holding 2–4 existing Solo.Shots guides in the same language
   (TR may link EN guides with `hreflang="en"` and "(EN)").
9. Sources: `<section id="sources" aria-labelledby="sources-title" class="sources">` (TR `kaynaklar`) with
   2–4 sources, each "(checked <date>)". On TR, English sources get `hreflang="en"` and "İngilizce".
10. Sign-off, last inside `<main>` (the site had none; use exactly this, adapted per language):
    ```html
    <div class="callout signoff"><p><strong>Thanks for reading.</strong> If this helped, or if I got something wrong, I'd love to hear from you.</p><p>&#8212; <a href="/about/">Gül Eda</a>, <a href="https://instagram.com/solo.stasera" rel="noopener">@solo.stasera</a> · <a href="mailto:solostaseraofficial@gmail.com?subject=Solo.Shots">solostaseraofficial@gmail.com</a></p></div>
    ```
    TR: `<strong>Okuduğun için teşekkürler.</strong> İşine yaradıysa ya da bir yeri yanlış yazdıysam, bana yaz.`

Language switch: in `.lang-switch`, EN shows `<span aria-current="true">EN</span>` and a TR link to
`../tr/rehber/<tr-slug>.html`. TR shows an EN link to `../../guides/<slug>.html` and the `TR` span.

App Store links: `ct=web-shots-guides-<slug>` (EN) and `ct=web-shots-tr-rehber-<tr-slug>` (TR), cut to 30
characters, on every link. TR links use `https://apps.apple.com/tr/app/apple-store/id6762450478?…`. Keep
`&amp;`.

## 5. Screenshots (at least one per page)
Root-absolute `src`/`srcset` (`/solo.shots/img/…`) is clearest. The models' relative `../img/…` (TR `../../img/…`)
works too. check.py requires at least one image from `/solo.shots/img/`; a companion card's screenshot
doesn't count.
```html
<figure class="shot"><div class="phone"><img src="/solo.shots/img/<file>-600.webp" srcset="/solo.shots/img/<file>-600.webp 600w, /solo.shots/img/<file>-1206.webp 1206w" sizes="(max-width: 560px) 70vw, 260px" width="600" height="1304" loading="lazy" decoding="async" alt="…" /></div><figcaption>…</figcaption></figure>
```
- Use `<div class="shots">` holding two `<figure>`s for a pair.
- Profile ids → files:
  - library-timelapse
  - camera-overlay → camera-overlay-guide
  - camera-tips
  - reminder → project-reminder
  - home-streak
  - calendar → calendar-consistency
  - timelapse-editor
  - timelapse-speed
  - poster → poster-mosaic
  - dna-card
- All are 600×1304 with -1206 twins. Use the profile's alt texts. Screens are English UI; Turkish captions
  add "(İngilizce arayüz)".

## 6. Cross-app cards (companions: SHOOTS, solora, solo.swipe, PETO, MULA)
Use the angle given in the profile. Add one H2 (e.g. "Make the weekly photo a habit"), then a token alone in
a paragraph: `<p>[[app:solora|today-big3]]</p>` or `<p>[[app:SHOOTS]]</p>`. Screenshot ids:
`python3 -I _daily-guides/xapp.py list`.
```sh
python3 -I _daily-guides/xapp.py expand solo.shots/guides/<slug>.html --lang en --source solo.shots
python3 -I _daily-guides/xapp.py expand solo.shots/tr/rehber/<tr-slug>.html --lang tr --source solo.shots
python3 -I _daily-guides/xapp.py jsonld solora      # append the printed objects to BlogPosting "mentions"
```
Never put a token in a comment or `<script>`. No `[[` may remain.

## 7. Register the guide (only these files; root hubs are handled by hub.py)
1. `solo.shots/guides/index.html`:
   - add `<li><a class="guide-card" href="<slug>.html"><span class="tag">…</span><strong>…</strong><span class="sum">…</span><time datetime="…">…</time></a></li>`
     to the right section (Start here, Life milestones, Seasonal, Choosing an app);
   - add the TR card to "In Turkish", with `href="../tr/rehber/<tr-slug>.html" hreflang="tr" lang="tr"`;
   - append a `ListItem` (next position, url, name) to the `ItemList` `#list`;
   - set the CollectionPage `dateModified` to today.
2. `solo.shots/tr/index.html`: add the TR card to `#rehberler` › the first `ul.guide-grid`
   (`href="rehber/<tr-slug>.html"`).
3. `solo.shots/sitemap.xml`: add two `<url>` blocks shaped like the pregnancy pair. Each has `loc`, `lastmod`
   (today), the hreflang trio, and an `<image:image>` per screenshot (the -1206 file).
4. `solo.shots/llms.txt`:
   - add `- <Title> (<what it covers>): <EN URL>` under `## Guides (answer-first, …)`;
   - add `- <TR title> (<English gloss>): <TR URL>` under `## Türkçe (Turkish pages, …)`;
   - update the dates in both headings.
5. Recommended: add the new guide to `ul.related` in 1–2 related guides. The home page's use-case cards are
   curated; leave them alone.

## 8. Check, then finish
```sh
python3 -I _daily-guides/check.py solo.shots/guides/<slug>.html solo.shots/tr/rehber/<tr-slug>.html
python3 -I _daily-guides/check.py solo.shots/guides/index.html solo.shots/tr/index.html   # links only
python3 -I -c "import xml.dom.minidom as m; m.parse('solo.shots/sitemap.xml'); print('sitemap ok')"
```
You need 0 errors; also fix length and word-count warnings (900–1,500 words per language).

Files a new guide adds or changes:
- New: `guides/<slug>.html` and `tr/rehber/<tr-slug>.html`.
- Changed: `guides/index.html`, `tr/index.html`, `sitemap.xml`, `llms.txt`, plus any related guides you
  linked from.
