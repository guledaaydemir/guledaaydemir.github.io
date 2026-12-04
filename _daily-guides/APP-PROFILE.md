# App profile: `_daily-guides/apps/<KEY>.json`

One file per app. `xapp.py` (cross-app cards), `check.py` and the daily-guides task read it.
Every fact must come from the app's own fact source (FACTS.md / facts.json / llms.txt / the live site),
never from memory. Keep it valid JSON (UTF-8, no comments).

```json
{
  "key": "MULA",                         // folder name on the site, exact case (MULA, solo.swipe, solora …)
  "name": "MULA",                        // short brand name used in sentences
  "store_name": {"en": "MULA: Plant Care", "tr": "…", "es": "…"},   // App Store names per storefront language
  "store_id": "6836519863",
  "enabled": true,                       // false = the daily task skips this app
  "site": "/MULA/",                      // site root path, trailing slash
  "guides": {"en": "/MULA/guides/", "tr": "/MULA/tr/rehber/", "es": "/MULA/es/guias/"},  // only languages that exist
  "new_guide_languages": ["en", "tr", "es"],   // languages a new guide is written in (what the recipe/build needs)
  "icon": "/MULA/assets/img/app-icon-128.webp",   // square icon, >=128 px, served path, file must exist
  "os": "iOS",
  "schema_category": "LifestyleApplication",     // schema.org applicationCategory
  "tagline": {"en": "…", "tr": "…", "es": "…"},  // one plain sentence (<= 110 chars): what it does, for whom.
                                                 // No prices, no "best", no claims not in the facts file.
  "facts": "MULA/_src/FACTS.md",                 // repo-relative path(s) to the source of truth (string or list)
  "recipe": "_daily-guides/recipes/MULA.md",     // how to publish a guide for this app
  "beacon": false,                               // true if this app's pages carry the Cloudflare beacon
  "philosophy": {"en": "…", "tr": "…"},          // 2-4 sentences: why the app exists / its design stance,
                                                 // only from FACTS/about pages; no invented biography
  "solves": ["…"],                               // 6-12 everyday problems it helps with (plain phrases)
  "seed_questions": {"en": ["…"], "tr": ["…"]},  // 15-25 per language: real-sounding questions people type
                                                 // into ChatGPT/Google that this app is a good answer to
  "companions": [                                // 2-5 other apps of the developer that pair naturally
    {"app": "PETO", "angle": "one daily care routine for pets and plants; pet-safe houseplants"}
  ],
  "extra_shot_dirs": ["/MULA/assets/img/widgets/"], // optional: other folders of real app renders (widgets,
                                                 // Watch) that check.py accepts as the app's own screenshots
  "shots": {                                     // 5-12 REAL app screenshots already in the repo
    "today": {
      "src": "/MULA/assets/shots/en/today.webp", // served path (exact case), must exist
      "w": 1206, "h": 2622,                      // real pixel size of the file
      "alt": {"en": "…what is visible…", "tr": "…"},
      "caption": {"en": "…optional short caption…"},   // optional; without it a card's screenshot has no visible caption (the token can pass one)
      "lang_src": {"tr": "/MULA/assets/shots/tr/today.webp"}   // optional localized files
    }
  },
  "forbidden": ["(?i)\\bno analytics\\b"],       // regexes that must never appear in this app's new guides
  "rules": ["…"]                                 // short app-specific writing rules (from FACTS/EDITORIAL/brief)
}
```
