# SHOOTS guides: editorial and publishing brief

How every SHOOTS guide is written, structured and published. Follow it for new articles and
updates. Facts about the app come only from `tools/facts.json` (checked against the app
source). Suggested settings come from `tools/recipes.json`. The topic roadmap and what is
already covered live in `tools/content-registry.json`: check it before starting a topic.

## 1. Publishing workflow

1. Pick a topic from `content-registry.json` (status `planned`). If an existing guide already
   answers the same question, improve that guide instead of adding a new page.
2. Create `tools/pages/en/guides/<slug>.html`: a JSON front-matter comment, then the body HTML.
3. Run `python3 SHOOTS/tools/build.py`. It renders every page, OG images, hubs, recipes,
   sitemap, feed, `llms.txt`, `llms-full.txt` and `features.json`, then runs the validator
   (`tools/validate.py`). Fix every ERROR it prints.
4. Set the registry entry to `published` with the URL.
5. Re-check app facts whenever the app ships an update, and bump `updated` on pages you change.

Never hand-edit a generated `index.html`: the next build overwrites it.

## 2. Front matter (JSON inside `<!--meta ... -->`)

```json
{
 "lang": "en",
 "path": "guides/<slug>/",
 "type": "article",
 "section": "guides",
 "cluster": "solo",
 "pillar": false,
 "order": 30,
 "date": "2026-12-01",
 "updated": "2026-12-01",
 "nav": "guides",
 "title": "How to Take Walking Photos of Yourself | SHOOTS",
 "h1": "How to take walking photos of yourself (no photographer needed)",
 "og_title": "Walking photos, by yourself",
 "crumb": "Walking photos",
 "description": "140–160 characters, unique, answers the query in plain words.",
 "kicker": "Guide · Solo photos",
 "dek": "One sentence that sells the read.",
 "cover": "palm-start-hint",
 "cover_alt": "What the screenshot literally shows.",
 "cover_cap": "Short visible caption.",
 "intent": "how-to",
 "features": ["interval-shoot", "camera"],
 "related": ["guides/candid-photos-of-yourself/", "guides/take-photos-of-yourself-alone/"],
 "sources": [{"name": "Apple Support: Take photos with the iPhone camera timer", "url": "https://support.apple.com/..."}],
 "faq": [{"q": "Question people actually type?", "a": "A complete, standalone answer."}]
}
```

- `cluster`: one of `creator`, `ugc`, `batching`, `solo`, `fashion`, `travel`, `camera`,
  `remote`, `posing`, `video`, `consistency`, `apps` (hub pages are built from it).
- `pillar: true` only for the one complete guide that heads a cluster.
- `intent`: `how-to`, `informational`, `checklist`, `comparison`, `troubleshooting`, `ideas`.
- `features`: ids from `facts.json` that the guide demonstrates.
- `related`: 3–6 paths of the most relevant pages (pillar first). The build adds same-cluster
  guides after them.
- `sources`: primary sources actually used (Apple Support for native iPhone/Apple Watch
  features; official sites or App Store pages for other apps). Shown at the end of the article.
- `faq`: 4–6 real questions. Answers must make sense on their own: they are published as
  FAQPage structured data.
- `status: "draft"` keeps a page out of the build.
- Titles: the `title` tag under about 60 characters before " | SHOOTS"; the `h1` may be longer
  and more conversational. `og_title` short (it is printed on the share image).

## 3. Shortcodes in the body

(In the table below `\|` is markdown escaping: write a plain `|` in your shortcode, e.g. `{{shot:countdown|The countdown}}`.)

| Shortcode | Renders |
|---|---|
| `{{shot:name\|caption}}` | One iPhone screenshot from `assets/img/shots/` in a device frame, with caption |
| `{{pair:a,b\|caption}}` | Two iPhone screenshots side by side |
| `{{watch:name\|caption}}` | Apple Watch screenshot (`countdown`, `done`, `live`, `options`, `shooting`) |
| `{{ipad:name\|caption}}` | iPad screenshot (`remote-view`, `posecoach`) |
| `{{store:name\|caption}}` | App Store screenshot (`01-hero` … `10-posecoach`) |
| `{{recipe:id}}` | A settings recipe table from `recipes.json`, SHOOTS+ items labeled |
| `{{appcard:dump}}` / `{{appcard:soloswipe}}` | Card for the sister app |
| `{{store_url}}` | The App Store URL (the build turns it into a per-page campaign link) |
| `{{faq}}` | The FAQ from front matter (put it under a "Questions people ask" h2 at the end) |

The download box, author box, sources and related guides are added by the template.

### Cross-app cards (other apps by the same developer)

Put a token on its own line (a lone token inside `<p>` loses the `<p>`). `KEY` is a profile in
`_daily-guides/apps/<KEY>.json` (DUMP, solo.swipe, solo.shots, DIVA, ATHA…); screenshot ids are the
`shots` keys there (`python3 -I _daily-guides/xapp.py list`).

| Token | Renders |
|---|---|
| `[[app:DUMP]]` | Card: icon, App Store name, one line, App Store link, link to that app's guides |
| `[[app:DUMP\|shotId]]` | The card plus one real screenshot of that app (caption = its alt text) |
| `[[app:DUMP\|shotId\|Caption]]` | Same, with your caption |
| `[[appshot:DUMP\|shotId\|Caption]]` | Just the screenshot figure with a small icon and name |

The build expands them (`source="SHOOTS"` sets the App Store campaign) and adds the apps to the
Article JSON-LD as `mentions`. Use at most one or two per guide, where the other app genuinely does
the next step (e.g. DUMP after the shoot); its link is not the "one inline App Store link" above.
Keep `{{appcard:dump}}` / `{{appcard:soloswipe}}` on existing pages; prefer `[[app:…]]` in new ones.

### Screenshots available (all real captures of the app)

iPhone (`shots/`): `camera` (viewfinder with lens buttons), `palm-start-hint` (viewfinder with
"Raise your palm to start"), `countdown`, `shooting` (13/25 mid-shoot), `start-delay`
(Photoshoot start sheet), `timer-intervals` (Timer mode sheet), `photo-limit`, `aspect-ratios`,
`capture-modes`, `video-clips` (clip planner), `format-48mp` (HEIF/JPEG/RAW/48 MP), `flash`,
`sound-voice` (Sound sheet; stale capture, don't use in new pages), `posecoach`, `photo-styles-sheet` (the
12 Styles with live previews), `viewfinder-golden-spiral-g7x` (viewfinder with Golden Spiral and
Rule of Thirds grids, G7X style chip, flash on), `focus-modes-tracking` (Focus menu: Auto,
Tracking, Manual, Locked), `grid-styles-sheet` (Viewfinder sheet: grid styles, level),
`ghost-overlay-settings` (ghost overlay controls), `remote-camera` (camera screen while a remote
is connected), `remote-airpods-settings` (Settings → Remote incl. AirPods as a shutter),
`remote-qr-code` (QR that opens SHOOTS as a remote), `smart-reminders-settings`, `watch-pair`,
`gallery-session` (one shoot's album), `gallery-select`, `viewer`, `settings`,
`onboarding-welcome`, `onboarding-camera`, `onboarding-ready`, `launch-flash`, `launch-print`.

Captions describe what the screenshot shows. Mark SHOOTS+ features "(SHOOTS+)" in captions.
Never describe a screenshot as a photo taken by a reader, and never invent sample photos.

### Recipes available (`{{recipe:id}}`)

`first-solo-shoot`, `outfit-full-body`, `walking-shot`, `movement-burst`, `headshot-home`,
`ugc-product`, `ugc-talking-clips`, `photos-plus-bts`, `couple-shoot`, `group-photo`,
`travel-landmark`, `golden-hour-session`, `paparazzi-night`, `digicam-style`,
`progress-photo`, `batch-outfits`. Use 1–2 per guide where they fit; otherwise use a
`<div class="settings-card">` (see existing guides) with values that exist in the app.

### Other HTML components

- `<div class="tldr"><b>The short answer</b> … </div>`: the direct answer, first thing in the body.
- `<div class="tip">` (pro tip), `<div class="note">` (good to know / safety / limitation).
- `<ol class="steps"><li><b>Step title.</b> Text</li></ol>`: numbered steps.
- `<div class="cmp-wrap"><table class="cmp"><thead>…</thead><tbody>…</tbody></table></div>`: tables.
- `<blockquote class="pull">`: at most one pull quote.
- `<h2>` for sections, `<h3>` inside them. Never skip levels. No `<h1>` in the body.

## 4. Structure of a guide

1. `tldr` box: the direct answer in 3–6 steps or 2–3 sentences.
2. A short intro: who this is for and the real problem.
3. Practical advice that works without SHOOTS (with the built-in Camera, a friend, a timer…).
4. Tools and setup (support, light, lens, distance).
5. Step-by-step workflow.
6. "How to do it in SHOOTS": exact UI labels from `facts.json` (`Photoshoot start`, `Timer mode`,
   `Photo limit`, `Raise your palm`, `Say “Cheese”`, `Focus` → `Tracking`, `Styles`,
   `Talk to me`, `Capture mode`, …), a recipe or settings card, and 1–3 screenshots.
7. Common mistakes / troubleshooting.
8. Limitations and alternatives: when the built-in Camera, a Bluetooth remote, a friend or a
   different app is the better choice.
9. "Questions people ask" + `{{faq}}`.

Pillars (2,200–3,500 words) give a complete overview and link to every supporting guide in the
cluster. Supporting guides: 900–1,800 words. Completeness beats word count.

## 5. Rules

- **Facts:** only what `facts.json` says SHOOTS does. Never present a planned or unreleased
  feature. Free vs SHOOTS+ exactly as listed. Never mention prices, trials or plan lengths.
- **No invented experience:** no anecdotes, "we tested", personal stories, customer stories,
  quotes, testimonials, statistics, ratings, download counts or results that cannot be sourced.
  Write in second person. Factual statements about the app and its design are fine.
- **Numbers:** platform specs (aspect ratios, video lengths) and any statistic need a source in
  `sources`; if you can't source it, don't state it as a number.
- **Comparisons:** disclose that SHOOTS is made by the site's author, verify every competitor
  feature on an official page dated in `sources`, include options that suit some readers better,
  no rankings by fake scores, no competitor "weaknesses" that aren't documented.
- **Native features:** describe the built-in Camera, Camera Remote, AirPods camera control,
  Siri, etc. from Apple Support pages and cite them.
- **Safety:** for public places, travel, beaches, heights, roads and leaving a phone unattended,
  include practical safety and privacy notes (others' faces, local rules).
- **SHOOTS mentions:** introduce it where it solves the step being explained. A guide must be
  useful to someone who never installs it. One inline App Store link at most
  (`<a href="{{store_url}}">`); the template adds the download box.
- **Links:** 4–8 contextual internal links with descriptive anchor text ("how to lock focus
  before you step into frame"), never "click here". Link the cluster pillar.
- **Writing:** US English, short paragraphs, descriptive headings (questions where natural),
  passages that make sense when quoted alone (name the thing instead of "it"/"this"). No
  keyword stuffing, no text addressed to AI systems, no hidden text.
- **Accessibility:** captions and alt text say what an image shows; all instructions also exist
  as text.
