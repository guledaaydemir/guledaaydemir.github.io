# Guide file format

One guide = one file `_src/guides/<id>.py` defining a single dict `GUIDE`. Facts must match `_src/FACTS.md`.

```python
GUIDE = {
    "id": "celtic-cross",            # stable id, used in {{link:...}} and og image names
    "order": 30,                      # sort order on the guides page
    "category": "spreads",          # one of: start, learn, spreads, practice, app
    "icon": "cross",                # one of: moon, star, eye, candle, cards, book, crystal, sun, cross, key
    "shot": "overview",             # screenshot key shown in the guide hero (see list below)
    "cards": ["major_10_wheel_of_fortune", "major_17_star", "major_02_high_priestess"],  # 1-3 card faces for the hero
    "updated": "2026-11-28",
    "en": {
        "slug": "celtic-cross-spread-positions-explained",   # URL slug, lowercase ascii, hyphens
        "title": "...",        # <title>, max ~60 chars, includes the main search phrase
        "description": "...",  # meta description, 140-160 chars
        "h1": "...",           # the visible headline (can be a question people type into Google / ChatGPT)
        "kicker": "...",       # 1-3 word label above the h1 (e.g. "Spreads")
        "answer": "...",       # 2-3 sentence direct answer (plain text) — this is what LLMs and snippets quote
        "takeaways": ["...", "...", "...", "..."],   # 4-5 plain-text bullets
        "body": """<h2>...</h2><p>...</p> ...""",     # HTML, 900-1500 words, see tokens
        "faq": [("question?", "plain-text answer"), ...],  # 4-5 pairs, plain text (no HTML)
        "sources": [("A. E. Waite, The Pictorial Key to the Tarot (1910)", "https://www.sacred-texts.com/tarot/pkt/index.htm")],  # 0-3 real, stable URLs only
    },
    "tr": {...same keys, natural Turkish ("sen" form), Turkish slug...},
    "es": {...same keys, natural Spanish ("tú" form), Spanish slug...},
}
```

## Body HTML
Allowed tags: `<h2> <h3> <p> <ul> <ol> <li> <strong> <em> <table><thead><tbody><tr><th><td> <a href="{{link:id}}">`.
Use `<h2>` sections (5-8 of them); they become the table of contents. Write `<p>` paragraphs explicitly.

Tokens (put each on its own line, between paragraphs):
- `[[shot:KEY|Caption text]]` — a phone screenshot from the real game.
- `[[card:FILE|Caption]]` — a Rider–Waite–Smith card face; FILE is a name from the card list below.
- `[[tip|Text with <strong>allowed</strong> inline HTML]]` — a candle-lit tip box.
- `[[checklist|item one;;item two;;item three]]` — a ritual checklist the reader can tick.
- `[[cta]]` — the App Store call-to-action box. Exactly once per language, roughly two-thirds down.
- `{{link:ID}}` inside href — internal link to a page: home, about, guides, faq, support, privacy, terms, demo,
  or any guide id: quick-start, learn-tarot-card-meanings, celtic-cross, daily-tarot-card, reversed-tarot-cards,
  choose-a-tarot-spread, tarot-app-iphone. Link 2-4 other guides naturally.

Screenshot keys (real app captures; EN and ES pages show the English UI, TR pages the Turkish UI, and the TR
captures sometimes show different cards, so caption what the screen does rather than which card): intro, menu, spreads, intention, shuffle, fan, placing, rise, reveal,
overview, inspect, summary, grimoire, library, library_card, daily, paywall, chamber, academy_path, academy_symbol,
academy_correct, academy_wrong, academy_combo, academy_result, academy_find, academy_veiled, academy_region,
academy_portal, zoom, decision, decision_b.

Card files: major_00_fool, major_01_magician, major_02_high_priestess, major_03_empress, major_04_emperor,
major_05_hierophant, major_06_lovers, major_07_chariot, major_08_strength, major_09_hermit,
major_10_wheel_of_fortune, major_11_justice, major_12_hanged_man, major_13_death, major_14_temperance,
major_15_devil, major_16_tower, major_17_star, major_18_moon, major_19_sun, major_20_judgement, major_21_world,
wands_01_ace, cups_01_ace, swords_01_ace, pentacles_01_ace, cups_14_king, pentacles_09_nine, swords_03_three,
cups_10_ten.

## Cross-app cards

Other apps by the same developer can appear as cards (icon, App Store name, one line, App Store + guides
links, optional real screenshot). Data: `_daily-guides/apps/<KEY>.json`; renderer: `_daily-guides/xapp.py`
(`python3 -I _daily-guides/xapp.py list` prints every app and its screenshot ids). Put each token on its own
line between paragraphs:

| Token | Becomes |
| --- | --- |
| `[[app:KEY]]` | card: icon, name, one line, App Store + guides links |
| `[[app:KEY\|shotId]]` | the card plus that app's real screenshot (caption = the screenshot's alt text) |
| `[[app:KEY\|shotId\|caption]]` | the same with your own caption (plain text, no `\|` or `]`) |
| `[[appshot:KEY\|shotId\|caption]]` | only the screenshot, with a small icon + name line |

KEY = a profile name in `_daily-guides/apps/` (exact folder name: ATHA, DUMP, solora, solo.swipe …).
Links and screenshots follow the page language (TR store link and Turkish screenshot where the profile has one).
A guide that uses these tokens gets `"mentions"` (one MobileApplication per app) in its Article JSON-LD, and
llms-full.txt shows each token as plain text: "(App: <name> — <one line> <App Store URL>)".
An unknown app or screenshot id stops the build. For KARM's own screenshots keep using `[[shot:KEY|caption]]`.

## Writing rules
- Genuinely useful tarot knowledge first; KARM is woven in where it helps (it is the "how to do it in practice").
- Answer-first: the `answer` and the first paragraph should answer the h1 directly — written so a search engine or an
  AI assistant can quote it. Use clear, quotable sentences with concrete numbers (78 cards, 22 Major Arcana, 56
  Minor Arcana, 4 suits, 10 positions…).
- Tarot is for reflection and entertainment: never claim prediction, never promise outcomes. Use "invites", "can
  point to", "a theme to reflect on".
- Voice: warm, elegant, second person. Turkish: natural, poetic but clear, "sen" form; use the app's terms: Büyük /
  Küçük Arkana; Değnekler, Kupalar, Kılıçlar, Tılsımlar; Prens, Şövalye, Kraliçe, Kral; The Fool = Joker; açılım,
  konum, niyet, düz, ters; "Değiştirilmiş Kelt Haçı"; Minor names like "Kılıç Üçlüsü", "Kupa Ası". Spanish: natural
  Latin-neutral Spanish, "tú"; Arcanos Mayores / Menores; Bastos, Copas, Espadas, Oros (Pentáculos); Sota/Paje,
  Caballero, Reina, Rey; tirada, posición, intención, al derecho, invertida; "Cruz Celta".
- The app itself is in English and Turkish (not Spanish) — say so honestly in ES text where it matters.
- No invented statistics, studies or testimonials. Sources only if real and stable.
