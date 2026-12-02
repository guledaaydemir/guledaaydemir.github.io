# SHOOTS content hub: audit, strategy and plans (December 2026)

Companion files: `facts.json` (feature inventory, single source of truth), `recipes.json`
(photo recipes), `content-registry.json` (165-topic roadmap and status), `ai-eval-questions.json`
(AI discovery test set), `EDITORIAL.md` (how to write and publish), `validate.py` (checks run by
every build).

## 1. Product audit (app source ~/SoloShoots, version 1.2 build 8; App Store listing)

- **Release status:** on the App Store since 5 Nov 2026; version 1.2 released 16 Nov 2026; free
  with SHOOTS+ subscriptions; 0 ratings in the US storefront on 1 Dec 2026. The site still said
  "version 1.0, in App Review": fixed everywhere (llms files, About, comparison guide).
- **Features shipped after the site was last checked (24 Oct 2026) and missing from it:**
  12 photo Styles (11 SHOOTS+) with Random style each shot, Keep original and a style editor;
  Focus modes Auto / Tracking / Manual / Locked; six combinable grid styles incl. Golden Spiral;
  AirPods stem as a shutter (iOS 26); QR code that opens SHOOTS as a remote and "Use as a remote"
  on the welcome screen; tap-to-focus from a remote; Photos album modes (default One per hour);
  Smart reminders (local notifications). All now on Features, Support, Facts, Home and llms.
- **Claims that had become false:** "no filters" (three pages) and "SHOOTS does not ask for
  notifications" (privacy policy EN/TR/ES). Corrected. The validator flags "no filters"
  only when it is said about SHOOTS; nothing checks the notifications claim automatically.
- **Gates verified in code:** free = every delay, intervals 0.5 s–1 h, 5/10/25 photos, Photo
  mode, hands-free start, all remote controls, Tracking focus, grids, ghost overlay on the camera,
  announcements. SHOOTS+ = burst, 50+/Forever, ProRAW, 48 MP, all non-Photo modes, live
  viewfinders on remotes, Talk to me (Pose Coach, compliments), Styles except Original.
- **Not in the app (never claim):** AI editing/retouching, best-shot picking, timelapse
  assembly, cloud/account, smile trigger, Android/Mac/web.
- **App-side observations (not fixable from the site):** `paywall.ent.adFree` and the
  `perm.tracking` strings ("Help keep it free … more relevant ads") are still in the string
  catalog although ads are off and ATT is never requested; harmless while unused, but worth
  deleting so no future screen shows them.

## 2. Content audit (before this work)

11 English guides, 7 journal posts, 6 Turkish and 6 Spanish guides. Strong on the core
"photos of yourself / timer / remote" intent; nothing for the broader audiences (becoming a
creator, UGC, batching, posing, video, progress photos) and nothing about Styles. No topic
hubs, no recipes, no product-facts page, no editorial policy, no feed.

## 3. Technical SEO audit

Already good: static HTML with all text in the initial response; canonical, hreflang (EN/TR/ES,
reciprocal, x-default), OG/Twitter, JSON-LD (WebSite, Person, MobileApplication, Article,
FAQPage, BreadcrumbList); sitemap with hreflang; per-page App Store campaign links; cookieless
analytics; responsive images with width/height and lazy loading.

Added in this work: topic hubs (CollectionPage + ItemList), breadcrumbs with the topic level
(visible and in BreadcrumbList), auto table of contents with stable heading ids on long
guides, "Updated" dates in bylines, sources sections and `citation` in Article JSON-LD,
screenshot ImageObjects in Article JSON-LD, Atom feed `/SHOOTS/feed.xml` (linked in every
head), `/SHOOTS/features.json`, `/SHOOTS/llms-full.txt`, topic-grouped `llms.txt`, a
JavaScript-free crawlable guide list with progressive-enhancement search, and `validate.py`
(duplicates, metadata, h1 count, heading order, images/alt/size, internal links and anchors,
canonical, hreflang reciprocity, JSON-LD syntax, orphans, sitemap coverage, base-path
mistakes, drafts, banned claims, SHOOTS+ labeling).

Known warnings left as they are: privacy-policy descriptions longer than 170 characters; the
journal index and support pages jump from h1 to h3 (FAQ group headings).

Deliberately not used: HowTo markup (Google no longer shows HowTo rich results); FAQPage stays
because it mirrors visible FAQs, without expecting rich results; no AggregateRating (there are
no ratings); no Organization (there is no company).

## 4. Crawler accessibility

The authoritative file is the root `https://guledaaydemir.github.io/robots.txt` (same repo).
It allows everything except `/SHOOTS/tools/` and `/DUMP/tools/`, and explicitly welcomes
Googlebot, Bingbot, Applebot, OAI-SearchBot, ChatGPT-User, PerplexityBot, Perplexity-User,
Claude-SearchBot, Claude-User, DuckAssistBot, MistralAI-User, and the training crawlers
GPTBot, ClaudeBot, Google-Extended, Applebot-Extended and Amazonbot. Search/retrieval bots
(OAI-SearchBot, ChatGPT-User, Claude-SearchBot, Claude-User, PerplexityBot) are what AI
answers need; the training crawlers are allowed because that is the owner's existing choice,
and it was left unchanged. `/SHOOTS/robots.txt` is a reference copy only.

Everything public lives outside `/SHOOTS/tools/`: `features.json`, `llms.txt`,
`llms-full.txt`, `feed.xml` and all images are crawlable. No page needs cookies, login or
JavaScript to read.

## 5. Localization strategy

- English first: all 49 new guides are English. Turkish and Spanish keep their existing pages;
  this work only corrected facts in them (privacy, About).
- Next languages, in order, once English pages show impressions: Spanish (existing section,
  large creator market), Brazilian Portuguese (app already localized; big Instagram/TikTok
  creator market), Turkish (existing section; the developer's home market), then German, French, Japanese, Korean, Italian, Arabic and Russian, which
  the app already supports. Decide with App Store Connect downloads by territory and Search
  Console queries by country, not by language count.
- Translate the pillars and the top supporting guide of each cluster first, adapted (local
  terms such as "fotos sin fotógrafo"), with the app's own localized button labels from
  `~/SoloShoots/SoloShoots/Resources/<lang>.lproj/Localizable.strings`.
- The generator already supports this: add `tools/pages/<lang>/guides/<slug>.html` with
  `"alt": {"en": "guides/<slug>/"}` and the build makes hreflang reciprocal. Hubs, recipes and
  facts are English-only for now; localize `CLUSTERS` and the recipe labels before adding
  localized hubs. Never publish placeholder or machine-only translations.

## 6. Measurement plan

| Question | Where |
|---|---|
| Indexed guides, impressions, clicks, queries (incl. non-branded) | Google Search Console (URL-prefix property for guledaaydemir.github.io), filter page contains `/SHOOTS/guides/`; Bing Webmaster Tools |
| Landing traffic per guide, AI referrals | Cloudflare Web Analytics: path and referrer (chatgpt.com, perplexity.ai, claude.ai, gemini.google.com, copilot.microsoft.com, bing.com) |
| Downloads per page or topic | App Store Connect → Analytics → Acquisition → Campaigns: `ct=web-shoots-cl-<topic>` for new guides, `web-shoots-g-*` for older guides, provider token 128720446 (already in use on this site) |
| Guide → download funnel | Campaign page views and installs in App Store Connect against Cloudflare page views for the same page |
| Pages to update | Search Console pages with impressions but low CTR (rewrite title/description) and queries with position 8–20 (expand the section that answers them) |
| AI visibility | Run `ai-eval-questions.json` monthly; record only real runs in its `runs` list |

No new trackers were added. The site's cookieless Cloudflare beacon already counts visits and
is disclosed in the privacy policy. App analytics (Firebase) stays separate from website
analytics.

Sitemaps: `/SHOOTS/sitemap.xml` is already submitted to Google and Bing and listed in the root
robots.txt; after pushing, use URL Inspection → Request indexing for the eight pillars and the
guides index, and resubmit the sitemap in both tools.
