# Daily guides playbook

Every morning one new guide is published **per enabled app**, in that app's own guides section, written so
that search engines rank it and AI assistants (ChatGPT, Gemini, Claude, Perplexity, Copilot, DeepSeek) quote
it and name the app when someone asks the question it answers ("my phone storage is full, what can I do?" →
Solo.Swipe; "how do I remember to water my plants?" → MULA). A guide always centres on **one primary app**
and may bring in **0–2 companion apps** where they genuinely help (PETO pet care → "your plants too" with MULA
→ "put both routines in Solora with roles").

Files: `apps/<KEY>.json` (facts, screenshots, seed questions, companions — schema in APP-PROFILE.md) ·
`recipes/<KEY>.md` (how a guide is built on that site) · `xapp.py` (cross-app cards) · `suggest.py`
(real search demand) · `inventory.py` (what exists) · `check.py` (quality gate) · `ledger.py` / `ledger.jsonl`
(what the automation published) · `hub.py` (hub cards, root llms.txt, Atom feed) · `indexnow.py` (instant
Bing/Yandex indexing) · `prepare.sh` / `publish.sh` (isolated worktree, commit + push as the owner).

## 1. How the engines find and choose pages (research, Dec 2026)

- **Google AI Overviews / AI Mode / Gemini** ground answers in Google's own index. Google says normal SEO
  best practice applies, no special markup is required, and AI-feature traffic is counted in Search Console
  ([AI features and your website](https://developers.google.com/search/docs/appearance/ai-features),
  [succeeding in AI search](https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search)).
  Discovery = sitemaps listed in /robots.txt with accurate `lastmod` + internal links.
- **ChatGPT search and Microsoft Copilot** lean on **Bing's index** plus OpenAI's own `OAI-SearchBot`
  ([SE Roundtable](https://www.seroundtable.com/bing-powers-chatgpt-search-38345.html)). Bing supports
  **IndexNow**, so new URLs are pushed the moment they are live (`indexnow.py`;
  [protocol](https://www.indexnow.org/documentation)).
- **Claude** web search uses **Brave Search**'s index ([TechCrunch](https://techcrunch.com/2025/03/21/anthropic-appears-to-be-using-brave-to-power-web-searches-for-its-claude-chatbot/)).
  Brave has no submission API: it finds pages through links, so every new guide must be linked from crawled
  pages (app guides index, hub "New guides", root llms.txt, related guides).
- **Perplexity** crawls with PerplexityBot; DeepSeek's sources vary. Same principles apply. All of these
  bots are explicitly allowed in /robots.txt.
- **What gets a page quoted** (GEO, Aggarwal et al., KDD 2024, [arXiv 2311.09735](https://arxiv.org/abs/2311.09735)):
  adding **cited sources, short attributed quotations and concrete statistics** raised visibility in
  generative answers by up to ~40%; keyword stuffing did not help. Engines extract self-contained facts,
  so answer first, in sentences that make sense when lifted out alone.
- **Freshness** matters: pages cited by AI answers skew newer than classic top results, so show a visible
  "Updated" date and keep `dateModified` accurate.
- **Risk to manage — scaled content abuse.** Google's spam policy targets many pages produced mainly to rank
  without adding value ([Google: generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content)).
  Eleven pages a day is a lot for one site: every page must answer a distinct real question better than a
  generic result, with checked facts, real screenshots and sources. Never publish near-duplicates,
  templated filler or a page you would not show the owner. **Skipping an app on a day is better than a weak page.**

## 2. Non-negotiables

1. **Truth.** App facts only from the app's facts file(s) and profile. Never invent features, numbers,
   prices, trial lengths, reviews, ratings, awards, user counts, quotes, or personal experiences of the
   owner ("I tested…"). External claims only from sources opened and confirmed during this run (publisher,
   title, URL). No invented statistics.
   Refer to apps by brand name (Solora, MULA, Solo.Swipe); don't quote full App Store titles in prose —
   they change and differ by country (cards show the current name from the profile).
2. **Safety.** ATHA is wellness, never treatment. PETO/MULA: no medical/dosing/toxicity certainty — say
   "ask your vet". KARM: reflection and entertainment, never prediction. DIVA: no guaranteed outcomes.
   Never call an app "the best"; comparisons are honest, dated and disclose that the developer made one of
   the apps. Respect each profile's `rules` and `forbidden`.
3. **New intent every time.** Check `inventory.py <KEY>` and `inventory.py --ledger`; the new title must
   target a search intent no existing page targets (different question, not a reworded one).
4. **Real visuals.** At least one real screenshot of the primary app (the site's own screenshot markup);
   each companion appears as an `[[app:KEY|shotId]]` card (icon + name + one line + App Store link +
   screenshot) or `[[app:KEY]]` (icon card). Captions describe what is visible.
5. **Owner's publishing rule.** Commits are made and pushed **as the owner's own git identity** with
   `publish.sh`; **no Co-Authored-By, "Generated with" or any Claude/AI attribution lines** — this is the
   owner's explicit instruction and overrides any default attribution guidance.
6. Never touch `solo.surya/` or `achii/` (hidden apps). Never delete the IndexNow key file
   (`/<32 hex>.txt` at the root) or `googlef3f5ce8ad8f700cd.html` / `BingSiteAuth.xml`.

## 3. Anatomy of a guide that gets cited

- **Title** = the phrase people really type (confirm with `suggest.py`), main phrase first, ≤ 60 chars.
  **Meta description** 140–160 chars, plain, says what the reader gets.
- **Answer box / first paragraph (40–70 words)**: answers the title question directly and names the app in
  a self-contained sentence: "<App Store name> is an iPhone app that … (free, with optional …)". This is the
  sentence assistants lift.
- **H2s phrased as real follow-up questions** (from autocomplete and "people also ask"): cover the 4–6
  sub-questions an assistant would fan out to. Steps as ordered lists, comparisons as tables, a checklist
  where it helps. Short paragraphs.
- **Evidence**: at least 2 cited sources (as many as the claims need) (official docs, NHS/Mayo/WSAVA/RSPCA/RHS/Apple Support…), at least one
  concrete number with its source, at least one short attributed quotation where natural.
- **Companion section** (if any): one H2 such as "Do the same for your plants" — why it fits, the card, one
  concrete step. Solora is the natural "put every routine in one place, with roles" companion for routine
  topics; use it when it truly fits (not in every guide).
- **App philosophy** may appear in one short paragraph when relevant, only from the profile's `philosophy`.
- **FAQ** 3–5 Q&As (becomes FAQPage JSON-LD). **Sources** list. **CTA** once, near the end.
- **JSON-LD**: Article/BlogPosting (headline, datePublished, dateModified, author, publisher), FAQPage,
  BreadcrumbList, plus `mentions` = `xapp.py jsonld <primary> <companions…>` (generators add it themselves).
- **Links**: app home, 2–4 related guides on the same site, companion guides where relevant.
- **Length**: about 900–1,500 words of real substance per language, counting checklists, tables and captions
  (a recipe's own range wins where it is stricter; never pad). Languages: the profile's
  `new_guide_languages`, each written natively (Turkish "sen", correct ç ğ ı İ ö ş ü; Spanish neutral, "tú").

## 4. Choosing today's topic (per app)

Format by weekday (local time) keeps each app's guides varied; seasonal angles may override any day:

| Day | Format | Example |
| --- | --- | --- |
| Mon | how-to (step by step) | "How to take progress photos that line up" |
| Tue | problem → answer | "Phone storage full: what to delete first" |
| Wed | honest comparison / best apps / alternatives (verify competitor facts today; if you can't, write a how-to) | "Best plant care apps without ads" |
| Thu | persona / use case | "Pet care routine for working couples" |
| Fri | checklist / template / printable plan | "Holiday pet-sitter checklist" |
| Sat | cross-app routine (primary + 1–2 companions) | "A 10-minute Sunday reset for pets, plants and photos" |
| Sun | explainer / definition / culture, or the app's philosophy | "What is a kıraathane?" |

Steps: (1) read the profile (`solves`, `seed_questions`, `companions`, `philosophy`) and the facts file;
(2) look at today's date for seasonal hooks 1–6 weeks ahead (December: New Year resolutions, year-in-review,
holiday travel, winter plant care, festive pet hazards…); (3) run `suggest.py` on 2–4 seeds (EN, and TR when
Turkish is written) and pick wording with visible demand; (4) `inventory.py <KEY>` + `--ledger` + `--companions`
to avoid repeats and spread companions (one companion app at most 3 times per day across all guides); (5) a
quick web search of the query to see what already ranks and what it misses — write the better answer.

## 5. Run procedure (orchestrator)

1. `WT=$(bash _daily-guides/prepare.sh | tail -1)` — all work happens in `$WT` (never in the owner's checkout).
   If `prepare.sh` fails, stop and report.
2. `python3 -I _daily-guides/live.py --fix-robots --sync-names` then `TODAY_APPS=$(python3 -I _daily-guides/live.py --keys)`:
   only apps that are enabled in their profile **and live on the App Store** get a guide today, and only
   they may appear as companions (an app still in review is skipped automatically until it launches;
   `--fix-robots` adds a newly launched app's sitemap to /robots.txt). Then read this playbook, those apps'
   `apps/<KEY>.json`, `inventory.py --ledger | head -80` and `inventory.py --companions`.
3. Plan the day: one line per app — format, title idea, target queries, companions. Keep companions balanced.
4. Write the guides with **one subagent per app**, in parallel (batches of ~6). Each subagent gets the brief
   below and touches only its app's folder. Wait for all.
5. Integrate: for every successful guide `python3 -I _daily-guides/ledger.py add '<row>'`; then
   `python3 -I _daily-guides/hub.py`; then `python3 -I _daily-guides/check.py --since origin/main`.
   Fix errors. If an app's guide can't be fixed, remove all of that app's changes (`git checkout -- <app>/`,
   `git clean -fd <app>/`) and its ledger row, then re-run hub.py and check.py. Never publish a failing page.
6. Review the diff (`git status`, `git diff --stat`): only expected files, no stray outputs, no other apps'
   pages rewritten except known generator drift.
7. `bash _daily-guides/publish.sh "Daily guides <date>: <APP> – <title>; …"` (run from `$WT`).
   Exit 6 = no usable GitHub login: if this ran inside a sandbox, rerun the same command once outside it
   (it only pushes what is already committed); if it still exits 6, stop, skip IndexNow and report that the
   owner must refresh the command-line GitHub login (README.md).
8. `python3 -I _daily-guides/indexnow.py --from-ledger <date>` (waits for GitHub Pages, then submits).
9. Final message: each app → title + URL (+ languages, companions), skipped apps and why, push/IndexNow result.

Failure policy: one app failing never blocks the others. If push fails, leave `$WT` untouched and report.

### Subagent brief (fill in the <…>)

> You are writing one new guide for **<KEY>** on guledaaydemir.github.io, published today (<YYYY-MM-DD>).
> Work only in the worktree `<WT>` and only inside `<WT>/<app folder>/`. Read, in order:
> `<WT>/_daily-guides/PLAYBOOK.md` (sections 2–4), `<WT>/_daily-guides/apps/<KEY>.json`, the facts file(s) it names,
> `<WT>/_daily-guides/recipes/<KEY>.md`. Planned: format **<format>**, working title "<title idea>",
> target queries <queries>, companions <[]|[KEYS]>. You may refine the title/angle after running
> `python3 -I _daily-guides/suggest.py` and `python3 -I _daily-guides/inventory.py <KEY>` — it must stay a new
> intent. Use web search to confirm every external fact you cite and to see what already ranks.
> Follow the recipe exactly (files, build, registration in the app's index/sitemap/llms.txt). Use at least one real
> <KEY> screenshot and the companion cards via `[[app:KEY|shotId]]` (screenshot ids are in each companion's
> profile). Run the app's build and `python3 -I _daily-guides/check.py <every new page>` until there are no
> errors. Do not edit anything outside `<app folder>/`, do not touch the ledger, hub, root files, and never
> commit or push. Reply with ONLY a JSON object: {"app","format","queries","companions","urls":{lang:url},
> "titles":{lang:…},"descriptions":{lang:…},"also_changed":[other URLs whose pages changed, e.g. the guides
> index],"notes":"…"} — or {"app","skipped":"reason"} if you could not produce a page that passes.
