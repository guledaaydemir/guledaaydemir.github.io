# DIVA website copy — English (source language).
#
# Voice: Gül Eda, the reader's sassy Y2K BFF who built the app. Warm, funny, glam, honest.
# Rules every language keeps:
#   * Never promise outcomes. Affirmations are a ritual for mindset and mood, not magic, therapy,
#     medical, financial or sleep treatment.
#   * The voices are AI-generated (not real people, not imitating anyone).
#   * The app interface is English and Turkish; narration is English only for now (Turkish voices paused).
#     iPhone only, iOS 17 or later.
#   * No account, no ads, no tracking; everything stays on the iPhone.
#   * Placeholders the builder replaces — keep them exactly, never translate them:
#       {{home}} {{guides}} {{faq}} {{support}} {{privacy}} {{guide:<id>}} {{appstore}}
#       [[img:<photo-slug>|<alt text>]]   [[cd:<cd_id>]]   [[cta]]
#     ([[img]] alt text after the "|" IS translated.)
#       [[app:<KEY>]]  [[app:<KEY>|<shot>]]  [[app:<KEY>|<shot>|<caption>]]  [[appshot:<KEY>|<shot>|<caption>]]
#     (guide bodies only, each on its own line: a card for another app by the developer, from
#     _daily-guides/apps/<KEY>.json, with an optional screenshot id from that file; captions ARE translated.)
#   * A guide may set "shots": [<ids from SHOTS in build.py>] to pick its own DIVA screenshots
#     (shown before [[cta]]); without it GUIDE_SHOTS in build.py decides.

LANG = "en"
OG_LOCALE = "en_US"
NAME = "English"

PATHS = {
    "home": "/DIVA/",
    "guides": "/DIVA/guides/",
    "faq": "/DIVA/faq/",
    "support": "/DIVA/support.html",
    "privacy": "/DIVA/privacypolicy.html",
}

UI = {
    "skip": "Skip to content",
    "nav_guides": "Diva Diaries",
    "nav_faq": "FAQ",
    "nav_support": "Support",
    "nav_privacy": "Privacy",
    "nav_cta": "Get DIVA",
    "menu": "Menu",
    "close": "Close",
    "lang_label": "Language",
    "appstore_small": "Download on the",
    "appstore_big": "App Store",
    "appstore_aria": "Download DIVA on the App Store",
    "qr_caption": "On a laptop? Scan me with your iPhone, babe.",
    "byline": "Gül Eda",
    "byline_role": "your BFF & the girl who made DIVA",
    "published": "Published",
    "updated": "Updated",
    "min_read": "{n} min read",
    "quick_answer": "The quick answer, babe",
    "toc": "In this guide",
    "faq_in_guide": "Quick questions",
    "related": "Keep reading, gorgeous",
    "cds_in_guide": "Press play on these",
    "back_guides": "All guides",
    "home_crumb": "DIVA",
    "cta_title": "Ready for your main character era?",
    "cta_body": "DIVA is free to download on iPhone. Pick a CD, press play and hear your dream life.",
    "free": "FREE",
    "pro": "PRO",
    "lang_hint": "Psst, this page is also in English.",
    "lang_hint_go": "Take me there",
    "lang_hint_close": "No thanks",
    "footer_tagline": "Affirmation CDs for main characters. Made with love (and a little leopard) by Gül Eda.",
    "footer_disclaimer": "DIVA is for personal reflection and relaxation. It isn't medical, psychological or financial advice and it doesn't promise outcomes. The narration is AI-generated speech.",
    "footer_app": "The app",
    "footer_help": "Help",
    "footer_terms": "Terms of Use (Apple EULA)",
    "footer_contact": "Email support",
    "footer_rights": "© 2026 Gül Eda Aydemir. DIVA is an independent app.",
    "guides_title": "The Diva Diaries: Affirmation & Manifestation Guides",
    "guides_desc": "Sassy, honest guides from Gül Eda, the girl who built DIVA: how to manifest with affirmations, sleep and morning rituals, money mindset, vision boards and more.",
    "guides_h1": "The Diva Diaries",
    "guides_script": "dear diary,",
    "guides_lead": "Everything I know about affirmations, manifesting and main character rituals, written like I'm texting my best friend. Because I am. Hi.",
    "faq_title": "DIVA FAQ: Affirmations App Questions, Answered",
    "faq_desc": "Is DIVA free? Are the voices real? Does it work offline or while you sleep? Every question about the DIVA affirmation app for iPhone, answered by its creator.",
    "faq_h1": "Questions? I've got answers, babe.",
    "faq_script": "ask me anything",
    "faq_lead": "Everything people ask me about DIVA, the affirmation CD app for iPhone. Can't find yours? Email me, I actually read them.",
}

HOME = {
    "title": "DIVA: Affirmations & Manifestation App for iPhone",
    "description": "DIVA is an iPhone affirmation app where every theme is a CD. Pick your era, choose a warm voice and hear your dream life. Free, no account, no ads.",
    "og_alt": "The pink rhinestone DIVA logo over a glossy pink-and-leopard vanity, with the line: You are the main character.",
    "hero_eyebrow": "New on the App Store ✦ iPhone",
    "hero_script": "hey, gorgeous",
    "hero_h1": "Affirmations for your main character era",
    "hero_lead": "DIVA is an affirmation app where every theme is a CD. Pick your era, choose a voice, press play and hear your dream life, like you're starring in your very own 2000s supermodel movie.",
    "hero_cta": "Get DIVA, it's free",
    "hero_cta2": "Hear a demo first",
    "hero_badges": ["No account", "No ads", "No tracking", "Works offline"],
    "phone_from": "Gül Eda",
    "phone_time": "now",
    "phone_msgs": ["OMG babe.", "I made you an app 💿", "It's literally your dream life on a CD. Press play ✨"],
    "eras_kicker": "The collection",
    "eras_h2": "Pick your era. Every era is a CD.",
    "eras_lead": "20 affirmation CDs across 12 eras, from confidence and glow to money, love, career, your dream home and beauty sleep. Each one is a full listening session with an intro, the affirmations and a soft outro.",
    "eras_note": "12 CDs are free forever. The rest come with DIVA PRO.",
    "demo_kicker": "Try before you download",
    "demo_h2": "Press play. Hear your dream life.",
    "demo_lead": "These are real clips from the app, in the real DIVA voices. Pick a CD, switch voices, and turn the Pink Aura soundscape on or off.",
    "demo_pick": "Pick a CD",
    "demo_voice": "Choose your voice",
    "demo_aura": "Pink Aura soundscape",
    "demo_play": "Play",
    "demo_pause": "Pause",
    "demo_now": "Now playing",
    "demo_note": "Demo clips are short cuts from the real CDs. In the app a session runs 10, 20 or 60 minutes, with your favourite soundscape under the voice and a sleep timer if you need one.",
    "demo_lang_note": "",
    "rituals_kicker": "Daily rituals",
    "rituals_h2": "Morning glow-up. Bedtime glow-down.",
    "rituals_lead": "Two guided affirmation meditations live at the top of My CDs. Breathe, settle in, hear the day's affirmations and repeat them in your head. Every day of the week has its own theme.",
    "morning_title": "Morning Affirmations",
    "morning_body": "A guided meditation to start your day, before your phone starts bossing you around.",
    "night_title": "Bedtime Affirmations",
    "night_body": "A soft wind-down in the dim night player, with long gentle pauses. A calming ritual, not a sleep treatment.",
    "weekdays": ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],
    "rituals_note": "Free: 5 and 10 minutes. 20 minutes with PRO. Gentle morning and bedtime reminders open straight into the ritual.",
    "wish_kicker": "My Wishlist & vision board",
    "wish_h2": "Write it down like it's already in the mail.",
    "wish_lead": "Your Wishlist is where dreams get a little paperwork. Travel, home, career, love, money: write it, track it, link it to a CD and move it to Already Mine when it lands.",
    "wish_points": [
        "Track progress and celebrate milestones",
        "Build a vision board with your own photos",
        "Link every dream to the CD that matches it",
        "A daily vision reminder keeps it in sight",
    ],
    "wish_dreams": [
        ["Penthouse with a view", 72, "penthouse-lounge"],
        ["Paris, window seat", 45, "first-class-window"],
        ["My own skincare line", 30, "skincare-satin"],
        ["The walk-in closet", 100, "walk-in-closet"],
    ],
    "wish_achieved": "ALREADY MINE ♡",
    "card_kicker": "Pull your diva card",
    "card_h2": "Waiting for a sign? This is it.",
    "card_lead": "Pick an era, flip the card and take the line with you today. Every line is straight from a DIVA CD.",
    "card_button": "Flip my card",
    "card_again": "Another one, please",
    "card_from": "from the CD",
    "card_back": "your sign is loading…",
    "voices_kicker": "The voices",
    "voices_h2": "Four voices. Zero robot energy.",
    "voices_lead": "Warm, natural-sounding AI voices, narrating in English. Pick the one that sounds like your inner best friend.",
    "voices": {
        "velvet_whisper": ["Soft · Warm · Bedtime", "The voice you want in your ear at midnight. Free."],
        "pink_muse": ["Intimate · Sweet · Glam", "Your hype girl with lip gloss. Free."],
        "runway_confidence": ["Self-assured · Clear · Bright", "Walks into the room before you do. PRO."],
        "after_dark": ["Low · Dreamy · Calm", "Silk-sheets, city-lights energy. PRO."],
    },
    "auras_kicker": "Soundscapes",
    "auras_h2": "An aura for every mood.",
    "auras_lead": "Play your affirmations over a warm soundscape, or voice only. Pink Aura and Ocean at 2AM are free; the rest come with PRO. The tones describe a mood, not a medical effect. Obviously.",
    "priv_kicker": "Private by design",
    "priv_h2": "No account. No ads. No tracking. Period.",
    "priv_body": "Your affirmations, your dreams and your vision board photos stay on your iPhone. There's no sign-up and no ad network, and the only thing DIVA sends is anonymous usage statistics, never your words or photos. Main characters keep their diaries locked.",
    "priv_link": "Read the privacy policy",
    "price_kicker": "Pricing",
    "price_h2": "Free to start. PRO when you go full diva.",
    "free_title": "DIVA",
    "free_price": "Free",
    "free_items": [
        "12 free CDs with 10 minute sessions",
        "Morning & Bedtime rituals (5 and 10 min)",
        "Velvet Whisper and Pink Muse voices",
        "Pink Aura and Ocean at 2AM soundscapes",
        "Make up to 3 of your own CDs",
        "Wishlist with up to 5 dreams on their way",
    ],
    "pro_title": "DIVA PRO",
    "pro_price": "from $5.99 / month",
    "pro_items": [
        "Every CD in the collection",
        "Full 20 and 60 minute sessions",
        "Every voice and every aura",
        "Write affirmations in your own words",
        "Chrome Angel & Leopard Luxe themes",
        "Unlimited dreams and every vision board layout",
    ],
    "plans": [["Monthly", "$5.99"], ["Yearly", "$29.99"], ["Lifetime", "$69.99 once"]],
    "price_note": "US prices at launch; the App Store shows the price in your currency. Subscriptions renew automatically unless cancelled at least 24 hours before the period ends. Manage or cancel any time in your Apple Account settings.",
    "letter_kicker": "A note from your BFF",
    "letter_h2": "Why I made DIVA",
    "letter_body": """
<p>Okay, story time. I was lying on my floor at 1am, scrolling affirmation videos that sounded like a GPS reading a fortune cookie. Robot voice. Beige background. Zero sparkle. And I thought: <em>excuse me, where is the glamour?</em></p>
<p>I grew up on 2000s supermodel energy. Flip phones, lip gloss, leopard everything, girls who walked into a room like the room should be grateful. I wanted affirmations that felt like <em>that</em>. Like a CD you'd put on while getting ready for the night of your life.</p>
<p>So I built it. Every theme is a CD. The voices are warm and soft. The lines are written to feel true in your mouth, not cringe. And it's private, because your dreams are nobody's business but yours.</p>
<p>I won't pretend an app can hand you a penthouse. But I know what it feels like to start the day hearing <em>"my presence is the entire entrance"</em> instead of my own doom-scroll. That's the whole point. Press play. Pick yourself.</p>
""",
    "letter_sign": "xoxo, Gül Eda",
    "diaries_kicker": "The Diva Diaries",
    "diaries_h2": "Fresh from the blog",
    "diaries_lead": "Guides on manifesting, rituals and main character energy, written like a voice note from your best friend.",
    "diaries_all": "Read all guides",
    "faq_kicker": "FAQ",
    "faq_h2": "Questions? I've got answers.",
    "faq_all": "See every question",
    "final_script": "it's giving main character",
    "final_h2": "Your era starts when you press play.",
    "final_body": "Free on iPhone. No account, no ads. Just you, a CD and your dream life on repeat.",
}

# Overrides for app text the app itself doesn't ship in this language (empty for EN and TR:
# the builder reads those from the app catalog). Spanish fills these in.
CATEGORIES = {}
CD_TEXT = {}
RITUAL_THEMES = {}
CARD_LINES = {}
DEMO_TRANSLATION = {}

FAQ = [
    {"group": "About DIVA", "items": [
        {"q": "What is DIVA?", "a": "<p>DIVA is an affirmation and manifestation app for iPhone made by independent developer Gül Eda Aydemir. Every theme is an affirmation CD, like <em>That Girl Energy</em>, <em>Rich Girl Frequency</em> or <em>Beauty Sleep for Divas</em>. You pick a CD, choose a voice and a soundscape, and listen to calm, first-person affirmations for 10, 20 or 60 minutes. It also has Morning and Bedtime affirmation meditations, a Make Your Own CD feature and a Wishlist with a vision board.</p>"},
        {"q": "Is DIVA free?", "a": "<p>Yes. DIVA is free to download and the free version includes 12 CDs with 10 minute sessions, the Morning and Bedtime rituals (5 and 10 minutes), two voices, two soundscapes, up to 3 custom CDs and up to 5 active dreams on your Wishlist. DIVA PRO is optional and unlocks everything else. No ads, ever, in either version.</p>"},
        {"q": "Who made DIVA?", "a": "<p>Me! I'm Gül Eda Aydemir, an independent iOS developer. I design, write and build DIVA myself. No big company, no investors, just a girl with a leopard-print laptop sleeve and opinions about how affirmations should sound.</p>"},
        {"q": "Which devices does DIVA work on?", "a": "<p>DIVA is an iPhone app and needs iOS 17 or later. There's no Android or web version right now.</p>"},
        {"q": "What languages is DIVA in?", "a": "<p>The app's menus and text are in English and Turkish, and the CDs are narrated in English for now (Turkish narration is paused). DIVA follows your iPhone's language, and you can switch in Settings. This website is also in Spanish, but the app itself doesn't speak Spanish yet.</p>"},
        {"q": "Do I need an account?", "a": "<p>Nope. No sign-up, no email, no password. Open the app and press play.</p>"},
    ]},
    {"group": "Listening", "items": [
        {"q": "How long are DIVA sessions?", "a": "<p>CDs play as 10, 20 or 60 minute sessions. Free CDs give you 10 minutes; 20 and 60 minutes come with DIVA PRO. The Morning and Bedtime rituals come in 5, 10 and 20 minutes (5 and 10 are free). PRO CDs have a short preview so you can hear them first.</p>"},
        {"q": "Can I listen with my screen locked or while I fall asleep?", "a": "<p>Yes. DIVA keeps playing in the background and you get lock screen controls. There's a sleep timer, and the Bedtime ritual opens in a dim night player. Keep the volume comfortable, especially with headphones at night.</p>"},
        {"q": "Does DIVA work offline?", "a": "<p>Yes. All CDs and voices are built into the app, so you can listen on a plane, in the subway or in a cabin with zero bars.</p>"},
        {"q": "Are the voices real people?", "a": "<p>No. DIVA's narration is AI-generated speech. The voices (Velvet Whisper, Pink Muse, Runway and After Dark) are not recordings of real people and don't imitate anyone. Affirmations you write in your own words are voiced on your iPhone.</p>"},
        {"q": "Can I make my own affirmation CD?", "a": "<p>Yes! In the <strong>Create</strong> tab you pick the affirmations that sound like you and save them to My CDs. Free users can keep up to 3 custom CDs. Writing affirmations in your own words is a DIVA PRO feature.</p>"},
        {"q": "What are the soundscapes, and do the 528 Hz tones do anything?", "a": "<p>Soundscapes are the music bed under the voice: Pink Aura, Ocean at 2AM, Hotel Rain, Dreamy Static, Silk Noise, Celestial Drift and soft tones at 111, 432, 528, 639, 777, 888 and 963 Hz. Honest answer about the tones: their names describe a mood, not an effect. They're there because they sound dreamy, not because they heal anything.</p>"},
        {"q": "What are the Morning and Bedtime rituals?", "a": "<p>Two guided affirmation meditations at the top of My CDs. You breathe, settle in and hear the day's affirmations with space to repeat them in your head. Each day of the week has its own theme, like Confidence on Tuesday or Gratitude on Sunday. Optional reminders open straight into the ritual.</p>"},
    ]},
    {"group": "Wishlist & vision board", "items": [
        {"q": "What is the Wishlist in DIVA?", "a": "<p>It's your manifestation list. Write down the dreams you're calling in (travel, home, career, love, money), track progress, celebrate milestones and mark them achieved. You can add your own photos to build a vision board, link each dream to a matching CD and turn on a daily vision reminder. Free users can keep up to 5 dreams on their way at once; PRO is unlimited.</p>"},
        {"q": "Is my vision board private?", "a": "<p>Completely. Your dreams, notes and photos are stored only on your iPhone. DIVA uses the camera only when you choose to snap a picture for your board, and saves an achievement card to your photos only when you tap save.</p>"},
    ]},
    {"group": "DIVA PRO & billing", "items": [
        {"q": "What does DIVA PRO include?", "a": "<p>Every CD in the collection, full 20 and 60 minute sessions, all four voices and every soundscape, writing affirmations in your own words, the Chrome Angel and Leopard Luxe themes, unlimited dreams and every vision board layout.</p>"},
        {"q": "How much is DIVA PRO?", "a": "<p>At launch in the US: $5.99 a month, $29.99 a year, or $69.99 once for Lifetime. The App Store shows the exact price in your country and currency before you confirm.</p>"},
        {"q": "How do I cancel my subscription?", "a": "<p>On your iPhone open <strong>Settings → your name → Subscriptions → DIVA PRO → Cancel Subscription</strong>. You keep PRO until the end of the period you paid for. Cancel at least 24 hours before renewal to avoid the next charge.</p>"},
        {"q": "How do I restore my purchase on a new iPhone?", "a": "<p>Sign in with the same Apple Account, open DIVA, go to <strong>Settings → See DIVA PRO → Restore Purchases</strong>. Lifetime and active subscriptions come right back.</p>"},
        {"q": "Can I get a refund?", "a": "<p>Payments go through Apple, so refunds do too. Request one at <a href=\"https://reportaproblem.apple.com\">reportaproblem.apple.com</a>. I can't see or refund App Store payments myself, but email me if something went wrong and I'll help however I can.</p>"},
    ]},
    {"group": "Privacy & honesty", "items": [
        {"q": "Does DIVA collect my data?", "a": "<p>Not your personal data. DIVA has no account, no ads and no server. Favorites, history, your CDs, your dreams and your photos stay on your iPhone. DIVA only sends anonymous usage statistics (Google Analytics for Firebase), such as which CDs are played. Purchases are handled by Apple. Read the full <a href=\"{{privacy}}\">privacy policy</a>.</p>"},
        {"q": "Do affirmations actually work?", "a": "<p>Real talk: affirmations are a tool for focus and mood, not a magic spell. Lots of people find that repeating kind, specific, present-tense sentences helps them start the day calmer or notice their own wins. Research on self-affirmation is promising in some areas and mixed in others. DIVA doesn't promise outcomes; it gives you a ritual that feels good enough to actually keep.</p>"},
        {"q": "Is DIVA therapy or medical advice?", "a": "<p>No. DIVA is for personal reflection and relaxation. It isn't medical, psychological or financial advice, and the Bedtime ritual is a wind-down, not a sleep treatment. If you're going through something heavy, please talk to a professional. You deserve real support, babe.</p>"},
    ]},
]

GUIDES = [
    {
        "id": "manifest",
        "slug": "how-to-manifest-with-affirmations",
        "title": "How to Manifest with Affirmations (The Supermodel Method)",
        "description": "How to manifest with affirmations in 4 steps: pick one era, write it in the present tense, listen daily and take one tiny action. A sassy, honest guide.",
        "kicker": "Manifesting 101",
        "image": "pink-closet",
        "image_alt": "A glossy pink walk-in closet with sequin dresses, crystal heels and a chandelier",
        "date": "2026-11-14",
        "quick": "To manifest with affirmations, pick one specific area of life (your 'era'), write 5 to 10 short, present-tense sentences that feel believable, listen to or say them every day at the same moment, and pair them with one small real-world action. Affirmations work on focus and mood; the action is what moves things.",
        "body": """
<p>Babe. Sit down. We need to talk about manifesting, because the internet has made it either a magic spell or a scam, and it's neither. It's a <em>habit</em>. A very glamorous habit, if you do it my way.</p>
<h2 id="what">What does manifesting with affirmations actually mean?</h2>
<p>Manifesting is deciding what you want, saying it like it's already true, and then behaving like the girl who has it. Affirmations are the saying part: short, first-person, present-tense sentences you repeat until they stop feeling like a costume and start feeling like your skin.</p>
<p>The honest version: affirmations don't move money into your account. They move your <em>attention</em>. And attention decides what you notice, what you say yes to and how you walk into a room.</p>
<h2 id="steps">The supermodel method, in 4 steps</h2>
<ol>
<li><strong>Pick one era.</strong> Not twelve. One. Confidence, money, love, dream home, career. The girl who wants everything at once manifests a headache.</li>
<li><strong>Write it in the present tense.</strong> "I will be confident" is a waiting room. "I walk into a room and feel at home in myself" is the room.</li>
<li><strong>Make it believable-ish.</strong> If "I am a billionaire" makes your brain laugh, try "I am calm when I think about money." Stretch, don't snap.</li>
<li><strong>Repeat it at the same moment every day.</strong> Coffee, commute, skincare, bedtime. Attach it to something you already do and it sticks.</li>
</ol>
[[img:vanity-roses|A pink vanity with roses, perfume bottles, lipstick and a star blush compact]]
<h2 id="listen">Why listening beats reading off a sticky note</h2>
<p>Reading affirmations is fine. <em>Hearing</em> them is a whole different movie. A warm voice in your headphones, a soft soundscape underneath, ten minutes where nobody needs anything from you. That's why I built <a href="{{home}}">DIVA</a> as CDs: you press play and the ritual does itself.</p>
<p>In DIVA every era is a CD with an intro, 20-something affirmations and an outro. You pick the voice (Velvet Whisper is my bedtime girl, Pink Muse is my getting-ready girl) and the length: 10, 20 or 60 minutes.</p>
<h2 id="action">The part nobody puts on TikTok: one tiny action</h2>
<p>After your session, do one small thing your dream girl would do. Money era? Check one number in your banking app with curiosity, not fear. Confidence era? Send the email. Dream home era? Save one photo to your vision board. Small. Daily. Iconic.</p>
<h2 id="mistakes">Common manifesting mistakes</h2>
<ul>
<li><strong>Affirmations you secretly hate.</strong> If a line feels cringe, rewrite it. Your words, your era.</li>
<li><strong>Checking for results every hour.</strong> You're planting, not microwaving.</li>
<li><strong>Using it to skip feelings.</strong> Affirmations sit next to real emotions; they don't replace them. If you're struggling, talk to someone you trust or a professional.</li>
</ul>
[[cta]]
""",
        "faq": [
            ["How long does it take to manifest with affirmations?", "There's no fixed timeline, and anyone who gives you one is selling something. Most people notice a shift in mood and focus within a couple of weeks of daily practice. Real-world changes come from what you do with that focus."],
            ["Should affirmations be in the present tense?", "Yes. Present-tense, first-person lines ('I am', 'I have', 'I choose') feel like a description of who you are now, which is easier to step into than a someday promise."],
            ["Is it better to say affirmations or listen to them?", "Both work. Listening is easier to keep up because it needs no effort: put on headphones and press play. Many people listen and repeat the lines in their head."],
        ],
        "cds": ["the_life_i_ordered", "that_girl_energy", "everything_works_out"],
    },
    {
        "id": "sleep",
        "slug": "sleep-affirmations",
        "title": "Sleep Affirmations: How to Listen While You Fall Asleep",
        "description": "Can you listen to affirmations while you sleep? Yes, and here's how: the best timing, volume, voices and what sleep affirmations can (and can't) do.",
        "kicker": "Beauty sleep",
        "image": "skincare-satin",
        "image_alt": "Pink skincare bottles, a lit candle and a rose quartz gua sha on pink satin",
        "date": "2026-11-14",
        "quick": "Yes, you can listen to affirmations as you fall asleep. Use a calm, slow voice, keep the volume low, set a sleep timer so audio stops after you drift off, and choose gentle lines about rest and safety. Sleep affirmations are a relaxing wind-down ritual, not a sleep treatment.",
        "body": """
<p>Lights low. Silk pillowcase. Eye mask on your forehead because you're not ready yet. This is the most underrated part of the diva routine: what you hear in the last ten minutes of your day.</p>
<h2 id="work">Do sleep affirmations work?</h2>
<p>Let me be your honest BFF here. There's no good evidence that you can "reprogram" your brain while you're deeply asleep. What sleep affirmations <em>can</em> do is help you wind down: a slow voice, long pauses and kind words give a racing mind something softer to hold on to than tomorrow's to-do list. That's the magic. It's quieter than the internet promised and honestly better.</p>
<h2 id="how">How to listen to affirmations at night</h2>
<ol>
<li><strong>Pick a slow, low voice.</strong> In DIVA that's Velvet Whisper (free) or After Dark (PRO).</li>
<li><strong>Turn the volume down.</strong> Lower than you think. Your ears deserve beauty sleep too.</li>
<li><strong>Set a sleep timer.</strong> So the audio fades out after you're gone, instead of playing to your dreams all night.</li>
<li><strong>Use a soft soundscape.</strong> Ocean at 2AM is free and sounds like a hotel by the sea.</li>
<li><strong>Same time every night.</strong> Rituals love routine.</li>
</ol>
[[img:lily-vanity|A pink velvet vanity with lilies, perfume, a jewelled hair brush and a leopard scrunchie]]
<h2 id="lines">Sleep affirmations to try tonight</h2>
<ul>
<li>"The day is done, and I let it be done."</li>
<li>"I am safe to rest."</li>
<li>"My sheets are soft, and I sink into them."</li>
<li>"Rest is part of my beauty routine."</li>
<li>"I wake up rested and glowing."</li>
</ul>
<p>Every one of those is from a real DIVA CD: <em>Whisper to Your Future Self</em> and <em>Beauty Sleep for Divas</em>, both free.</p>
<h2 id="ritual">The DIVA Bedtime ritual</h2>
<p>If you want it done for you, DIVA has a Bedtime Affirmations meditation at the top of My CDs. It opens in a dim night player, walks you through a few slow breaths and plays the night's affirmations with long gentle pauses. Every night of the week has a theme (Letting go on Monday, Peace on Saturday) and an optional bedtime reminder opens it straight away.</p>
<h2 id="safety">A tiny safety note</h2>
<p>Keep volume comfortable, don't sleep in bulky headphones if they hurt, and if you have ongoing trouble sleeping, talk to a doctor. Affirmations are the candle, not the prescription.</p>
[[cta]]
""",
        "faq": [
            ["Is it okay to fall asleep listening to affirmations?", "Yes, as long as the volume is low and comfortable. Use a sleep timer so playback stops after you fall asleep."],
            ["Can affirmations reprogram your subconscious while you sleep?", "There's no solid evidence for learning or reprogramming during deep sleep. Sleep affirmations are best used as a calming wind-down while you are still awake and drifting off."],
            ["What's the best voice for sleep affirmations?", "A slow, low, warm voice with long pauses. In DIVA that's Velvet Whisper (free) or After Dark (PRO)."],
        ],
        "cds": ["beauty_sleep_for_divas", "whisper_to_your_future_self", "the_life_i_ordered"],
    },
    {
        "id": "morning",
        "slug": "morning-affirmations-routine",
        "title": "A 10-Minute 'That Girl' Morning Affirmations Routine",
        "description": "A realistic 10-minute morning affirmation routine: what to do before your phone, which affirmations to say, and a different theme for every day of the week.",
        "kicker": "Morning rituals",
        "image": "vanity-tray",
        "image_alt": "A mirrored vanity tray with pink makeup brushes, cream, lipstick and a cherry martini glass",
        "date": "2026-11-14",
        "quick": "A good morning affirmation routine takes 5 to 10 minutes: before checking your phone, take three slow breaths, set one intention for the day, then listen to or say 5 to 8 present-tense affirmations. Rotating a theme for each weekday (confidence, calm focus, abundance, self-love) keeps it fresh.",
        "body": """
<p>Raise your hand if the first thing you see every morning is 47 notifications and someone's engagement post. Same. That's why the first ten minutes are sacred now. Here's the routine I actually do (in a robe, obviously).</p>
<h2 id="routine">The 10-minute routine</h2>
<ol>
<li><strong>Minute 0: don't touch your phone.</strong> Okay, touch it once, to press play.</li>
<li><strong>Minutes 1–2: three slow breaths.</strong> In through the nose, long exhale. Shoulders down from your ears, diva.</li>
<li><strong>Minute 3: one intention.</strong> One sentence for today. "Today I move slowly and arrive on time."</li>
<li><strong>Minutes 4–9: affirmations.</strong> Listen, and repeat each line in your head. Feel it like a perfume you're trying on.</li>
<li><strong>Minute 10: one tiny action.</strong> Water, sunlight, make the bed. Main characters hydrate.</li>
</ol>
<h2 id="week">A theme for every day of the week</h2>
<p>Doing the same lines every day gets stale fast. This is the rotation inside DIVA's Morning Affirmations ritual:</p>
<ul>
<li><strong>Monday:</strong> A fresh start</li>
<li><strong>Tuesday:</strong> Confidence</li>
<li><strong>Wednesday:</strong> Calm focus</li>
<li><strong>Thursday:</strong> Abundance</li>
<li><strong>Friday:</strong> Joy and glow</li>
<li><strong>Saturday:</strong> Self-love</li>
<li><strong>Sunday:</strong> Gratitude</li>
</ul>
[[img:dream-body-neon|A pink neon sign reading Dream Body over pink dumbbells, a yoga mat and a crystal water bottle]]
<h2 id="lines">Morning affirmations that don't sound like a poster</h2>
<ul>
<li>"Good morning to me."</li>
<li>"Today has my name on it."</li>
<li>"I woke up as myself, and that is excellent news."</li>
<li>"I choose my mood before I check my phone."</li>
<li>"My energy is fresh and all mine."</li>
</ul>
<p>Those are from <em>Wake Up, Icon</em>, a free DIVA CD made for exactly this.</p>
<h2 id="diva">How to do it in DIVA</h2>
<p>Open My CDs and tap <strong>Morning Affirmations</strong> at the top. Pick 5 or 10 minutes (free) or 20 (PRO). Turn on the morning reminder in Settings and it opens the ritual straight away, already on today's theme. Lazy-girl approved.</p>
[[cta]]
""",
        "faq": [
            ["What is the best time to say morning affirmations?", "Right after you wake up and before you check your phone, when your mind is quiet and nothing has set the mood for you yet."],
            ["How many affirmations should I say in the morning?", "Five to eight is plenty. Fewer lines you actually feel beat fifty you rush through."],
            ["Can I do a morning affirmation routine in 5 minutes?", "Yes. Three breaths, one intention and a short affirmation session. DIVA's Morning ritual has a free 5-minute version."],
        ],
        "cds": ["wake_up_icon", "that_girl_energy", "born_to_be_iconic"],
    },
    {
        "id": "money",
        "slug": "money-affirmations",
        "title": "Rich Girl Affirmations: Money Affirmations That Don't Feel Cringe",
        "description": "Money and abundance affirmations that feel believable, how to use them for a calmer money mindset, and why 'rich girl' is about options, taste and time.",
        "kicker": "Money mindset",
        "image": "money-bag",
        "image_alt": "A glossy hot-pink crocodile handbag stuffed with dollar bills, surrounded by diamonds and a martini",
        "date": "2026-11-14",
        "quick": "Money affirmations work best when they target how you feel about money, not a magic number: lines like 'I am calm when I think about money' and 'I have options, I have taste, I have time'. Use them daily alongside one small money action. They support a calmer money mindset; they are not financial advice.",
        "body": """
<p>Let's talk about money, honey. Not in a finance-bro way. In a "I want to open my banking app without needing to lie down" way.</p>
<h2 id="what">What is a "rich girl" affirmation?</h2>
<p>Rich girl energy isn't about pretending you're a billionaire. It's options, taste and time. It's calm. Rich girls don't panic-refresh their balance; they look at the numbers like a menu. So the best money affirmations are about the <em>feeling</em>, not the figure.</p>
<h2 id="lines">Money affirmations to steal</h2>
<ul>
<li>"I am calm when I think about money."</li>
<li>"I have options. I have taste. I have time."</li>
<li>"Money supports the life I choose to create."</li>
<li>"I enjoy beautiful things without guilt."</li>
<li>"I look at my numbers with curiosity, not fear."</li>
<li>"I make smart financial decisions."</li>
<li>"I spend with joy, and I save with pride."</li>
</ul>
<p>The first five are from <em>Rich Girl Frequency</em> (free in DIVA); the last two are from <em>Million Dollar Energy</em> (PRO).</p>
[[img:ceo-desk|A pink crocodile bag, a stack of cash, a gold card, a diamond watch and a pink laptop on satin]]
<h2 id="believe">Why believable beats huge</h2>
<p>If you say "I have a million dollars" and your brain goes <em>ma'am, you have $43</em>, the affirmation loses. Start where your nervous system can follow: calm, curiosity, choices. Then stretch. "I am building wealth with confidence and care" is a sentence you can grow into.</p>
<h2 id="action">Pair it with one money move</h2>
<p>After your session, do one tiny thing: check one account, cancel one subscription you forgot, move a little into savings, write down one price you'd charge for your skills. The affirmation sets the mood; the move makes the movie.</p>
<h2 id="honest">The honest bit</h2>
<p>DIVA is a mindset ritual, not financial advice, and no CD will pick stocks for you. If you need real money help, talk to a qualified advisor. Then go listen to your CD like the CEO you are.</p>
[[cta]]
""",
        "faq": [
            ["Do money affirmations work?", "They can help you feel calmer and more intentional about money, which makes it easier to take practical steps. They don't create money on their own and they aren't financial advice."],
            ["What is the best money affirmation?", "One you can actually believe today. 'I am calm when I think about money' is a great starting point because it changes how you approach your finances."],
            ["What does 'rich girl frequency' mean?", "It's a playful way to describe feeling at ease with money: having options, taste and time, and enjoying beautiful things without guilt. It's also the name of a free DIVA CD."],
        ],
        "cds": ["rich_girl_frequency", "million_dollar_energy", "ceo_after_hours"],
    },
    {
        "id": "lucky",
        "slug": "lucky-girl-syndrome-affirmations",
        "title": "Lucky Girl Syndrome: What It Is & Affirmations to Try",
        "description": "Lucky girl syndrome explained: the idea, why it feels good, where it goes wrong, and lucky girl affirmations like 'everything is working out for me'.",
        "kicker": "Lucky girl era",
        "image": "jet-set",
        "image_alt": "A hot-pink suitcase, rhinestone sunglasses and a passport at sunset with a private jet behind",
        "date": "2026-11-14",
        "quick": "Lucky girl syndrome is the trend of repeating that you're lucky and that everything works out for you, so you start expecting and noticing good things. Try affirmations like 'Everything is working out for me' and 'I am always in the right place at the right time', and keep taking real chances: luck loves a girl who shows up.",
        "body": """
<p>"I'm so lucky, everything always works out for me." If you said that out loud just now, congratulations, you're officially in your lucky girl era. Let's make it chic and not delusional.</p>
<h2 id="what">What is lucky girl syndrome?</h2>
<p>It's a manifesting trend where you decide you're a lucky person and repeat it until you believe it. Then you start noticing the parking spot, the reply, the upgrade. Part of the charm is psychology: when you expect good things, you notice more of them, and you're more likely to say yes when they show up.</p>
<h2 id="lines">Lucky girl affirmations</h2>
<ul>
<li>"Everything is working out for me."</li>
<li>"Things are falling into place."</li>
<li>"I am always in the right place at the right time."</li>
<li>"Good news finds me easily."</li>
<li>"I notice beautiful opportunities everywhere."</li>
<li>"I handle every challenge with confidence."</li>
</ul>
<p>Those are from <em>Everything Works Out For Me</em>, a free DIVA CD. Put it on before an interview, a first date or a Monday.</p>
[[img:rooftop-party|A rooftop party at night with a pink disco ball, coupes of champagne and a rhinestone clutch]]
<h2 id="wrong">Where lucky girl syndrome goes wrong</h2>
<ul>
<li><strong>Expecting luck to do your homework.</strong> Lucky girls still apply, send, ask and show up. They just do it like they expect a yes.</li>
<li><strong>Blaming yourself for bad days.</strong> Rough days happen to lucky girls too. They're weather, not a verdict.</li>
<li><strong>Ignoring real problems.</strong> Affirmations sit beside real life, not instead of it.</li>
</ul>
<h2 id="practice">A 3-day lucky girl challenge</h2>
<ol>
<li>Every morning, listen to <em>Everything Works Out For Me</em> for 10 minutes.</li>
<li>Write down three lucky things before bed. Tiny counts. Especially tiny.</li>
<li>Say yes to one small opportunity each day.</li>
</ol>
<p>By day three you'll be the girl who says "of course it worked out" with a hair flip.</p>
[[cta]]
""",
        "faq": [
            ["Is lucky girl syndrome real?", "It isn't a medical syndrome; it's a mindset trend. The useful part is that expecting good things can make you more likely to notice and act on opportunities."],
            ["What do you say for lucky girl syndrome?", "Short, confident lines like 'Everything is working out for me', 'I am so lucky' and 'Good news finds me easily', repeated daily."],
            ["Is lucky girl syndrome the same as manifesting?", "It's a flavour of manifesting focused on feeling lucky in general rather than on one specific goal."],
        ],
        "cds": ["everything_works_out", "first_class_only", "pretty_girls_dont_chase"],
    },
    {
        "id": "vision",
        "slug": "vision-board-app-iphone",
        "title": "How to Make a Vision Board on Your iPhone",
        "description": "Make a digital vision board on iPhone: choose your dreams, add photos, track progress and keep it in sight daily. Plus how DIVA's Wishlist and vision board work.",
        "kicker": "Vision boards",
        "image": "walk-in-closet",
        "image_alt": "A pink walk-in closet with a city view at dusk, roses, perfume and a leopard throw",
        "date": "2026-11-14",
        "quick": "To make a vision board on iPhone, write down 3 to 5 specific dreams, pick one photo for each that makes you feel it, put them together in one place you'll see daily, and review progress weekly. DIVA's Wishlist does this in one app: dreams, photos, progress, milestones, a vision board and a daily reminder, all stored privately on your phone.",
        "body": """
<p>Glue sticks and magazine cut-outs are cute, but your vision board should live where you actually look 96 times a day: your phone. Here's how to make one that doesn't end up behind the wardrobe.</p>
<h2 id="steps">How to make a vision board on iPhone, step by step</h2>
<ol>
<li><strong>Write 3 to 5 dreams.</strong> Specific beats vague. Not "travel more" but "Paris, window seat, spring."</li>
<li><strong>Pick one photo per dream.</strong> One that gives you a tiny jolt. Your own photos hit harder than Pinterest.</li>
<li><strong>Give each dream a next step.</strong> A dream without a step is a screensaver.</li>
<li><strong>Put it where you'll see it daily.</strong> A reminder, a widget, a ritual.</li>
<li><strong>Review weekly.</strong> Move the progress bar, celebrate the wins, edit the dreams that changed.</li>
</ol>
[[img:penthouse-lounge|A pink velvet lounge with palm trees at sunset, a crystal chandelier and a fireplace]]
<h2 id="diva">How the DIVA Wishlist works</h2>
<p>I built the Wishlist because my dreams were scattered across Notes, screenshots and a journal I lost in 2019. In DIVA:</p>
<ul>
<li>Write each dream with a category (travel, home, career, love, money and more) and an optional note.</li>
<li>Add photos from your library or snap one with the camera to build your vision board.</li>
<li>Track progress and milestones, then tap <strong>It's Already Mine ♡</strong> and get a card to save.</li>
<li>Link a dream to a CD, so your dream home dream plays <em>Penthouse State of Mind</em>.</li>
<li>Turn on the daily vision reminder to keep your dream in sight.</li>
</ul>
<p>Free users can keep up to 5 dreams on their way at once (achieved ones don't count) with the grid board; PRO unlocks unlimited dreams and every board layout.</p>
<h2 id="private">Keep it private</h2>
<p>Your vision board is personal. DIVA stores your dreams, notes and photos only on your iPhone, no account, no cloud, no one peeking. Main character, locked diary.</p>
[[cta]]
""",
        "faq": [
            ["What is the best way to make a vision board on iPhone?", "Use an app that keeps dreams, photos and progress together and reminds you daily. DIVA's Wishlist combines a vision board with progress tracking and matching affirmation CDs."],
            ["How many goals should be on a vision board?", "Three to five is the sweet spot: enough to inspire you, few enough to actually focus on."],
            ["Are digital vision boards as good as paper ones?", "They can be better, because you see them more often. What matters is looking at it daily and taking small steps."],
        ],
        "cds": ["penthouse_state_of_mind", "first_class_only", "the_life_i_ordered"],
    },
    {
        "id": "confidence",
        "slug": "confidence-affirmations",
        "title": "Confidence Affirmations for Main Character Energy",
        "description": "Confidence affirmations that feel natural, how to use them before big moments, and how to build main character energy without pretending to be someone else.",
        "kicker": "Main character energy",
        "image": "poolside-muse",
        "image_alt": "A glamorous woman in rhinestone sunglasses by a pink poolside at sunset with a martini",
        "date": "2026-11-14",
        "quick": "Confidence affirmations work best when they describe ease, not perfection: 'I take up space with ease', 'My energy is one of a kind', 'I don't compete. I set the mood.' Listen to them daily and right before big moments, and pair them with posture: shoulders back, slow breath, chin soft.",
        "body": """
<p>Main character energy isn't being the loudest girl in the room. It's being the girl who's completely at home in herself. Unbothered. Magnetic. Mildly iconic.</p>
<h2 id="lines">Confidence affirmations I swear by</h2>
<ul>
<li>"My energy is one of a kind."</li>
<li>"I don't compete. I set the mood."</li>
<li>"My presence is the entire entrance."</li>
<li>"I take up space with ease."</li>
<li>"I was never ordinary. That's the point."</li>
<li>"I am magnetic because I am myself."</li>
</ul>
<p>All from <em>That Girl Energy</em>, the first CD I ever made for DIVA. It's free. Obviously.</p>
<h2 id="when">When to use confidence affirmations</h2>
<ul>
<li><strong>Getting ready.</strong> Put it on while you do your makeup. Glow with the audio.</li>
<li><strong>Before something big.</strong> Interview, date, presentation, the gym you're scared of. Five minutes in the car.</li>
<li><strong>After a wobble.</strong> Somebody said something weird? Press play and come back to yourself.</li>
</ul>
[[img:rhinestone-gym|Rhinestone headphones, hot-pink dumbbells and a crystal water bottle on leopard print]]
<h2 id="body">Pair it with your body</h2>
<p>Confidence lives in posture as much as in words. As each line plays: shoulders back, chin soft, slow exhale. That's literally how DIVA's <em>That Girl Energy</em> starts: "Hey, diva. Shoulders back, chin soft. This one is all you."</p>
<h2 id="fake">"Fake it till you make it"?</h2>
<p>I'd rather say "try it on till it fits." Confidence affirmations aren't about pretending to be someone else; they're about remembering who you are when you're not doubting yourself. If a line feels like a costume, swap it for one that feels like your favourite jeans.</p>
[[cta]]
""",
        "faq": [
            ["What are good confidence affirmations?", "Short, present-tense lines about ease and self-trust, such as 'I take up space with ease', 'My energy is one of a kind' and 'I trust my ideas'."],
            ["How do I build main character energy?", "Start your day on purpose, dress for yourself, speak kindly to yourself and stop competing. Daily confidence affirmations help you rehearse that feeling."],
            ["How often should I listen to confidence affirmations?", "Daily for a few weeks, plus right before big moments. Consistency matters more than length."],
        ],
        "cds": ["that_girl_energy", "pretty_girls_dont_chase", "im_the_prize"],
    },
    {
        "id": "love",
        "slug": "self-love-affirmations",
        "title": "Self-Love & Love Affirmations: Attract, Don't Chase",
        "description": "Self-love affirmations and love affirmations for relationships: know your worth, set elegant boundaries and attract love without chasing. With examples.",
        "kicker": "Love era",
        "image": "diamond-bust",
        "image_alt": "A velvet jewellery bust with layered diamond necklaces, a ring box and crystal heels",
        "date": "2026-11-14",
        "quick": "Self-love affirmations remind you that your worth isn't up for discussion: 'I am more than enough, even on quiet days', 'My boundaries are elegant and strong'. Love affirmations then build on that: 'I don't chase. I attract.' Start with worth, then love. A girl who knows her value attracts people who see it.",
        "body": """
<p>Babe, before we manifest the man, the woman or the situationship upgrade, we're manifesting <em>you</em>. Self-love first. Always. Then love looks good on you.</p>
<h2 id="worth">Self-love affirmations</h2>
<ul>
<li>"I am more than enough, even on quiet days."</li>
<li>"My worth is not up for discussion."</li>
<li>"My boundaries are elegant and strong."</li>
<li>"I say no, and I stay kind."</li>
<li>"I stay where I am valued."</li>
</ul>
<p>Those are from <em>I'm the Prize</em>, my CD for poised self-respect.</p>
<h2 id="love">Love affirmations: attract, don't chase</h2>
<ul>
<li>"I am naturally magnetic."</li>
<li>"I know exactly what I bring to a relationship."</li>
<li>"I don't compete for attention, and I don't beg for affection."</li>
<li>"I am treated with kindness and respect."</li>
<li>"I receive affection with an open heart."</li>
</ul>
<p>From <em>Love Looks Good On Me</em> (a whispered night CD in six parts, free) and <em>Princess Treatment</em> (free).</p>
[[img:lily-vanity|A pink vanity with lilies, crystal perfume bottles, lipstick and a leopard scrunchie]]
<h2 id="how">How to use love affirmations without getting delulu</h2>
<ul>
<li><strong>Affirm qualities, not a specific person.</strong> "I attract kind, consistent love" beats "He texts me back by 9."</li>
<li><strong>Let them shape your standards.</strong> Hearing "I stay where I am valued" every night makes it easier to actually leave where you're not.</li>
<li><strong>Love yourself out loud.</strong> Take yourself on a date. Buy the flowers. Princess treatment starts at home.</li>
</ul>
<h2 id="honest">Honest note</h2>
<p>Affirmations can help you feel worthy, but they can't fix a relationship that hurts you. If you feel unsafe or stuck, reach out to a friend you trust or a professional. You deserve real support.</p>
[[cta]]
""",
        "faq": [
            ["What is a good self-love affirmation?", "'I am more than enough, even on quiet days' is a beautiful one, because it doesn't depend on achieving anything."],
            ["Can affirmations help you attract love?", "They can help you feel worthy, raise your standards and show up more open, which changes who you attract and who you keep. They can't control another person."],
            ["Should I say love affirmations about a specific person?", "It's healthier to affirm the qualities you want in love, like kindness and consistency, than to focus on one specific person."],
        ],
        "cds": ["love_looks_good_on_me", "princess_treatment", "im_the_prize"],
    },
    {
        "id": "write",
        "slug": "how-to-write-your-own-affirmations",
        "title": "How to Write Your Own Affirmations (That Sound Like You)",
        "description": "How to write affirmations that feel true: first person, present tense, specific and believable. A 5-step formula, examples, and how to turn them into your own CD.",
        "kicker": "DIY diva",
        "image": "vanity-roses",
        "image_alt": "A pink vanity with roses, a crystal perfume bottle, lipstick and rhinestone hair clips",
        "date": "2026-11-14",
        "quick": "To write your own affirmations, use first person and present tense ('I am', 'I have', 'I choose'), keep each line short and specific, make it believable enough that you don't flinch, phrase it positively (what you want, not what you fear) and read it out loud: if it sounds like you, keep it.",
        "body": """
<p>Store-bought affirmations are fine. Custom ones are couture. Here's my formula for writing lines that actually feel like yours.</p>
<h2 id="formula">The 5-step affirmation formula</h2>
<ol>
<li><strong>First person.</strong> Start with I or My. You're the main character, not a narrator.</li>
<li><strong>Present tense.</strong> "I am", not "I will be". Future tense keeps the dream in the future.</li>
<li><strong>Short and specific.</strong> Under 12 words. "My mornings are soft and unhurried" beats a paragraph.</li>
<li><strong>Believable-ish.</strong> Stretch it, don't snap it. If your brain argues, soften it: "I am learning to…" is allowed.</li>
<li><strong>Positive phrasing.</strong> "I am calm" instead of "I am not anxious". The brain hears the word you repeat.</li>
</ol>
<h2 id="examples">Before and after</h2>
<ul>
<li>"I won't be broke anymore" → "I make money decisions with a calm, clear mind."</li>
<li>"I hope people like me" → "I am the kind of person people feel lucky to know."</li>
<li>"I need to stop being lazy" → "I move my body because I love it."</li>
</ul>
[[img:vanity-tray|A mirrored vanity tray with makeup brushes, cream, glitter compacts and a cherry martini]]
<h2 id="voice">Read it out loud</h2>
<p>This is the test. Say it in your normal voice. If you'd cringe saying it to your best friend, rewrite it. If you'd text it to her with three sparkle emojis, it's a keeper.</p>
<h2 id="cd">Turn your affirmations into your own CD</h2>
<p>In DIVA, open the <strong>Create</strong> tab and pick the affirmations that sound like you from the collection; save it to My CDs and press play any time (free users can keep up to 3). With DIVA PRO you can also write lines in your own words, and DIVA voices them on your iPhone, privately. Your words never leave your phone.</p>
[[cta]]
""",
        "faq": [
            ["What makes a good affirmation?", "First person, present tense, short, specific, positively phrased and believable enough that you don't instantly argue with it."],
            ["Should affirmations start with 'I am'?", "'I am' is a classic, but 'I have', 'I choose', 'My' and 'I am learning to' work beautifully too."],
            ["Can I record my own affirmations in DIVA?", "DIVA doesn't record your voice. You can build a CD from the app's affirmations, and with DIVA PRO write your own lines, which DIVA voices on your iPhone."],
        ],
        "cds": ["born_to_be_iconic", "im_the_prize", "wake_up_icon"],
    },
    {
        "id": "app",
        "slug": "best-affirmation-app-iphone",
        "title": "How to Choose an Affirmation App for iPhone (An Honest Checklist)",
        "description": "What makes a good affirmation app? Natural voices, offline listening, privacy, no ads, sleep features and fair pricing. An honest checklist from the girl who built DIVA.",
        "kicker": "App talk",
        "image": "lily-vanity",
        "image_alt": "A pink vanity with lilies, crystal perfume, a jewelled hair brush and a leopard scrunchie on velvet",
        "date": "2026-11-14",
        "quick": "A good affirmation app has natural, warm voices (not robotic), lets you listen offline and in the background, offers sleep and morning sessions, keeps your data private, has no ads interrupting a calm moment and is upfront about pricing. DIVA is an iPhone affirmation app built around those points, with affirmation CDs, 4 AI voices, rituals and a vision board.",
        "body": """
<p>Full disclosure, babe: I built an affirmation app, so I have opinions. But I'll give you the checklist I used, and you can hold <em>any</em> app to it, including mine.</p>
<h2 id="checklist">The affirmation app checklist</h2>
<ol>
<li><strong>The voice doesn't sound like a robot.</strong> If the narrator sounds like your car's GPS, you won't keep listening. Look for warm, natural voices and a choice of more than one.</li>
<li><strong>It works offline and in the background.</strong> Planes, subways, screen off at night. Non-negotiable.</li>
<li><strong>There's a sleep option.</strong> Slow voice, long pauses, sleep timer.</li>
<li><strong>There's a morning option.</strong> Short sessions you can do before your phone eats your brain.</li>
<li><strong>No ads in your meditation.</strong> Nothing kills the mood like a mobile game ad between "I am calm" and "I am safe".</li>
<li><strong>Privacy you can actually read.</strong> Affirmations and dreams are intimate. Check if you need an account and what leaves the phone.</li>
<li><strong>Honest wellness claims.</strong> Run from apps promising guaranteed money, love or healing frequencies.</li>
<li><strong>Clear pricing.</strong> What's free, what's paid, and how to cancel.</li>
</ol>
[[img:diamond-bust|A velvet jewellery bust with diamond necklaces, a cocktail ring and a crystal coupe]]
<h2 id="diva">How DIVA does on its own checklist</h2>
<ul>
<li><strong>Voices:</strong> four AI voices (Velvet Whisper, Pink Muse, Runway, After Dark), narrating in English. Honest label: they're AI-generated, not real people.</li>
<li><strong>Offline & background:</strong> everything is built in; plays with the screen locked; lock screen controls.</li>
<li><strong>Sleep & morning:</strong> Bedtime and Morning ritual meditations with a theme for every weekday, sleep timer, dim night player.</li>
<li><strong>Ads:</strong> none. Not in free, not in PRO.</li>
<li><strong>Privacy:</strong> no account, no tracking; your words, dreams and photos stay on your iPhone, with only anonymous usage statistics sent.</li>
<li><strong>Claims:</strong> DIVA says it plainly: it's for reflection and relaxation, not medical or financial advice, and the 528 Hz-style tones describe a mood, not an effect.</li>
<li><strong>Pricing:</strong> free with 12 CDs; DIVA PRO monthly, yearly or a one-time Lifetime purchase.</li>
</ul>
<h2 id="not">What DIVA doesn't do (so you can choose well)</h2>
<ul>
<li>It's iPhone only for now (iOS 17+). No Android.</li>
<li>The interface is in English and Turkish; the narration is English only for now. No other languages yet.</li>
<li>It doesn't record your own voice.</li>
<li>It isn't therapy, coaching or a sleep treatment.</li>
</ul>
[[cta]]
""",
        "faq": [
            ["What is the best affirmation app for iPhone?", "The best one is the one you'll actually keep using: natural voices, offline listening, sleep and morning sessions, no ads and clear privacy. DIVA was built around exactly that checklist."],
            ["Is there an affirmation app without ads?", "Yes. DIVA has no ads in either the free version or DIVA PRO."],
            ["Is there an affirmation app that doesn't need an account?", "Yes. DIVA needs no sign-up and keeps your data on your iPhone."],
        ],
        "cds": ["that_girl_energy", "love_looks_good_on_me", "beauty_sleep_for_divas"],
    },
]

SUPPORT = {
    "title": "DIVA Support: Help, Troubleshooting & Contact",
    "description": "Get help with DIVA: audio, reminders, restoring or cancelling DIVA PRO, refunds, language and deleting your data. Email Gül Eda directly.",
    "h1": "Support, but make it cute.",
    "script": "help is here",
    "lead": "Something's off? Tell me and I'll fix it. I'm a one-girl studio, so you're emailing the actual person who built DIVA.",
    "body": """
<section class="contact-card">
<h2 id="contact">Contact me</h2>
<p>Email <a href="mailto:solostaseraofficial@gmail.com?subject=DIVA%20support">solostaseraofficial@gmail.com</a> with your iPhone model, iOS version and what happened. Screenshots help so much. I usually reply within 2 business days.</p>
<p>Instagram: <a href="https://instagram.com/solo.stasera">@solo.stasera</a></p>
</section>
<h2 id="fixes">Quick fixes</h2>
<details><summary>I don't hear anything when I press play</summary>
<p>Turn the volume up with the side buttons while a CD is playing, check that your headphones or Bluetooth speaker are connected (or disconnected), and make sure no other app is holding the audio. Still silent? Force-quit DIVA and reopen it. If it keeps happening, email me with the CD name and voice.</p></details>
<details><summary>Playback stops when I lock my phone</summary>
<p>DIVA keeps playing in the background with lock screen controls. If it stops early, check whether a sleep timer is set (you'll find it in the player), or whether another app, a call or an alarm took over the audio. Press play on the lock screen to continue.</p></details>
<details><summary>My morning or bedtime reminder doesn't show up</summary>
<p>Open <strong>Settings → Notifications → DIVA</strong> on your iPhone and allow notifications. Then in DIVA's Settings, check the reminder is on and the time is right. Focus modes can also silence reminders.</p></details>
<details><summary>How do I change the voice or soundscape?</summary>
<p>In the player, tap the voice or soundscape button and pick another one. Your choice is remembered for next time. Runway, After Dark and most soundscapes need DIVA PRO.</p></details>
<details><summary>How do I change the language?</summary>
<p>DIVA starts in your iPhone's language (English or Turkish). To switch, open <strong>Settings → Language</strong> inside DIVA. CDs are narrated in English for now, whatever the app language.</p></details>
<details><summary>I bought DIVA PRO but it's not unlocked</summary>
<p>Go to <strong>Settings → See DIVA PRO → Restore Purchases</strong> in DIVA, signed in with the same Apple Account you used to buy. Check your internet connection the first time.</p></details>
<details><summary>How do I cancel DIVA PRO?</summary>
<p>iPhone <strong>Settings → your name → Subscriptions → DIVA PRO → Cancel Subscription</strong>. You keep PRO until the end of the paid period. Lifetime is a one-time purchase, so there's nothing to cancel.</p></details>
<details><summary>Can I get a refund?</summary>
<p>All App Store payments are handled by Apple, so request refunds at <a href="https://reportaproblem.apple.com">reportaproblem.apple.com</a>. I don't have access to your payment details.</p></details>
<details><summary>How do I delete my data?</summary>
<p>Everything lives on your iPhone. In DIVA open <strong>Settings → Storage &amp; data</strong> to clear listening history, delete your creations or delete your Manifest List (your Wishlist, its photos and notes). Deleting the app removes all of it.</p></details>
<details><summary>Will my Wishlist move to my new iPhone?</summary>
<p>DIVA has no account or cloud of its own, so your data moves only if you transfer it with an iPhone backup or Quick Start when you set up the new phone.</p></details>
<h2 id="more">More help</h2>
<p>Lots of answers live in the <a href="{{faq}}">FAQ</a>, and the <a href="{{guides}}">Diva Diaries</a> have guides on rituals, sleep affirmations and vision boards.</p>
""",
}

PRIVACY = {
    "title": "DIVA Privacy Policy",
    "description": "DIVA's privacy policy: no account, no ads, no tracking. Your affirmations, Wishlist and photos stay on your iPhone; only anonymous usage statistics are sent to Google Analytics for Firebase.",
    "h1": "Privacy Policy",
    "script": "your secrets are safe",
    "updated": "2026-11-16",
    "lead": "The short version: no account, no ads, no tracking. Your affirmations, your Wishlist and your photos stay on your iPhone. DIVA only sends anonymous usage statistics (Google Analytics for Firebase), so I can see which CDs you love and what to improve.",
    "body": """
<p>This policy explains how the DIVA app for iPhone ("DIVA", "the app") handles information. DIVA is made by Gül Eda Aydemir, an independent developer ("I", "me").</p>
<h2 id="collect">1. Information DIVA collects</h2>
<p>DIVA has no account system, no advertising and no server of its own. It never collects the affirmations or CDs you write, your Wishlist, notes or photos.</p>
<p>To understand how DIVA is used and make it better, the app sends anonymous usage statistics to <strong>Google Analytics for Firebase</strong>, a service of Google:</p>
<ul>
<li>which screens and CDs are opened and played, how far a session is listened to, and choices such as voice, soundscape, theme and language;</li>
<li>steps around DIVA PRO: when the offer is shown, which plan is chosen, and whether a purchase, free trial, renewal, cancellation or refund happened (never your name or payment details);</li>
<li>basic technical information Firebase collects automatically: device model, iOS and app version, language, a random app-installation identifier and an approximate region derived from the IP address.</li>
</ul>
<p>These statistics are not linked to your name, email or Apple Account. DIVA does not use the advertising identifier (IDFA), turns ad personalization off, and does not track you across other companies' apps or websites. Google processes this data on my behalf under its <a href="https://firebase.google.com/support/privacy">Firebase privacy terms</a> and keeps it only for a limited time. DIVA does not sell or share personal data. If you want the statistics from your installation deleted, email me (see section 10).</p>
<h2 id="device">2. Information stored only on your device</h2>
<p>To work, DIVA saves some things locally on your iPhone, inside the app's private storage:</p>
<ul>
<li>your favorites, listening history and preferences (voice, soundscape, theme, language, reminder times);</li>
<li>CDs you create and affirmations you write;</li>
<li>your Wishlist (Manifest List): dreams, notes, progress, milestones and any photos you add to your vision board;</li>
<li>prepared narration audio, cached so CDs start instantly.</li>
</ul>
<p>This information never leaves your device through DIVA. It may be included in your own iPhone or iCloud backups, which are controlled by you and Apple. Affirmations you write in your own words are turned into speech on your iPhone.</p>
<h2 id="permissions">3. Permissions</h2>
<ul>
<li><strong>Camera</strong>: only when you choose to take a photo for your vision board.</li>
<li><strong>Photos</strong>: you pick photos for your vision board with the iOS photo picker, which shares only the photos you select. DIVA asks to add to your photo library only when you choose to save an achievement card.</li>
<li><strong>Notifications</strong>: only if you turn on reminders. They are scheduled on your device; no notification server is involved.</li>
</ul>
<p>You can change these permissions any time in iPhone Settings.</p>
<h2 id="purchases">4. Purchases</h2>
<p>DIVA PRO subscriptions and the Lifetime purchase are processed by Apple through the App Store. I never receive your name, email or payment details. Apple gives developers anonymous, aggregated sales reports, and DIVA records the purchase steps described in section 1 without any personal details. Apple's own privacy policy applies to your Apple Account.</p>
<h2 id="apple">5. Information Apple may share</h2>
<p>If you have chosen to share analytics with app developers in iPhone Settings, Apple may provide me with anonymous crash reports and aggregate usage statistics. You can turn this off in <strong>Settings → Privacy &amp; Security → Analytics &amp; Improvements</strong>.</p>
<h2 id="delete">6. Deleting your data</h2>
<p>In DIVA open <strong>Settings → Storage &amp; data</strong> to clear your listening history, delete your creations or delete your Manifest List. Deleting the app removes everything DIVA stored on your iPhone.</p>
<h2 id="kids">7. Children</h2>
<p>DIVA does not knowingly collect personal information from children. The anonymous usage statistics described in section 1 are the same for every user and are not used to identify anyone.</p>
<h2 id="wellness">8. Wellness disclaimer</h2>
<p>DIVA is for personal reflection and relaxation. It is not medical, psychological or financial advice and does not promise outcomes. The narration is AI-generated speech and does not imitate any real person.</p>
<h2 id="changes">9. Changes to this policy</h2>
<p>If DIVA ever changes how it handles information (for example, adding optional cloud sync), this page will be updated before that version is released, and the date above will change.</p>
<h2 id="contact">10. Contact</h2>
<p>Questions? Email <a href="mailto:solostaseraofficial@gmail.com?subject=DIVA%20privacy">solostaseraofficial@gmail.com</a>.</p>
""",
}
