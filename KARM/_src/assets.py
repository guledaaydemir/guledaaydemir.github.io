#!/usr/bin/env python3
"""Copies KARM's real game art into the website's assets (run before build.py when the art or screenshots change).

    python3 -I KARM/_src/assets.py [path/to/KARM-unity-project]

Reads (from the Unity project, default ~/KARM):
  Verification/shots/**   automated PlayMode captures of the real game (590x1278)
  Assets/KARM/Resources/Cards/Faces/major_*.jpg   1909 Rider-Waite-Smith scans (public domain)
  Assets/KARM/Resources/Cards/Backs/karm_midnight_oracle.png   KARM's own card back
  SourceAssets/reference/brand/*.png   logo wordmark and app icon
  SourceAssets/fonts/*.ttf   Cinzel and Cormorant Garamond (SIL OFL)
Writes: KARM/assets/img/**, KARM/assets/fonts/*.woff2, favicons.
Screenshots go to img/shots/<lang>/<key>-{360,720}.webp. The captures are in Turkish, so they are written to
shots/tr/ and copied to shots/en/ as a fallback; drop English captures into SHOTS_EN to replace them.
"""
import glob, os, shutil, sys

from PIL import Image, ImageDraw, ImageFilter

SRC = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.dirname(SRC)
GAME = sys.argv[1] if len(sys.argv) > 1 else os.path.expanduser("~/KARM")
IMG = os.path.join(SITE, "assets", "img")

# key -> capture (relative to Verification/shots)
SHOTS = {
    "intro": "flow/00_intro_candle.png",
    "menu": "flow/04_menu.png",
    "spreads": "flow/05_spreads.png",
    "intention": "flow/06_intention.png",
    "shuffle": "flow/07_shuffle_vortex.png",
    "fan": "flow/08_fan.png",
    "placing": "flow/09_placing.png",
    "rise": "flow/10_reveal_rise.png",
    "reveal": "flow/11_reveal_impact.png",
    "overview": "flow/12_overview.png",
    "inspect": "flow/13_inspect_card.png",
    "summary": "flow/14_summary.png",
    "grimoire": "flow/20_grimoire_book.png",
    "library": "flow/16_library.png",
    "library_card": "flow/17_library_card.png",
    "daily": "flow/19_daily_tr.png",
    "paywall": "flow/17b_paywall.png",
    "chamber": "home/home_3d.png",
    "academy_path": "academy/01_path.png",
    "academy_symbol": "academy/02_question_symbol.png",
    "academy_correct": "academy/04_correct_sheet.png",
    "academy_wrong": "academy/06_wrong_sheet.png",
    "academy_combo": "academy/07_combo_banner.png",
    "academy_result": "academy/08b_result_xp.png",
    "academy_find": "academy/10_find_card.png",
    "academy_veiled": "academy/12_name_veiled.png",
    "academy_region": "academy/17c_region_open.png",
    "academy_portal": "academy/00c_portal_flash.png",
    "zoom": "academy/20_inspect_zoomed.png",
    "decision": "reading/decision_00.png",
    "decision_b": "reading/decision_02.png",
}
# English captures (KARM_TEST_LANG=en KARM_SHOTS_DIR=Verification/shots_en Tools/karm-test.sh PlayMode ...)
_EN_ROOT = os.path.join(GAME, "Verification/shots_en")
SHOTS_EN = {k: os.path.join(_EN_ROOT, v) for k, v in SHOTS.items() if os.path.exists(os.path.join(_EN_ROOT, v))}

MAJORS = sorted(os.path.basename(p)[:-4] for p in glob.glob(os.path.join(GAME, "Assets/KARM/Resources/Cards/Faces/major_*.jpg")))


def webp(im, path, w, q=82):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    h = round(im.height * w / im.width)
    im.resize((w, h), Image.LANCZOS).save(path, "WEBP", quality=q, method=6)


def shots():
    for key, rel in SHOTS.items():
        im = Image.open(os.path.join(GAME, "Verification/shots", rel)).convert("RGB")
        for w in (360, 720 if im.width >= 720 else im.width):
            pass
        for w, name in ((360, 360), (min(720, im.width), 720)):
            webp(im, os.path.join(IMG, "shots", "tr", f"{key}-{name}.webp"), w)
        en = SHOTS_EN.get(key)
        src = Image.open(en).convert("RGB") if en else im
        for w, name in ((360, 360), (min(720, src.width), 720)):
            webp(src, os.path.join(IMG, "shots", "en", f"{key}-{name}.webp"), w)


def cards():
    faces = os.path.join(GAME, "Assets/KARM/Resources/Cards/Faces")
    for name in MAJORS:
        im = Image.open(os.path.join(faces, name + ".jpg")).convert("RGB")
        webp(im, os.path.join(IMG, "cards", name + ".webp"), 300, 80)
        webp(im, os.path.join(IMG, "cards", name + "-600.webp"), 600, 80)
    # a few minors for the guides (one per suit + court)
    for name in ("wands_01_ace", "cups_01_ace", "swords_01_ace", "pentacles_01_ace", "cups_14_king", "pentacles_09_nine", "swords_03_three", "cups_10_ten"):
        p = os.path.join(faces, name + ".jpg")
        if os.path.exists(p):
            im = Image.open(p).convert("RGB")
            webp(im, os.path.join(IMG, "cards", name + ".webp"), 300, 80)
            webp(im, os.path.join(IMG, "cards", name + "-600.webp"), 600, 80)
    back = Image.open(os.path.join(GAME, "Assets/KARM/Resources/Cards/Backs/karm_midnight_oracle.png")).convert("RGB")
    webp(back, os.path.join(IMG, "cards", "back.webp"), 300, 84)
    webp(back, os.path.join(IMG, "cards", "back-600.webp"), 600, 84)


def brand():
    b = os.path.join(GAME, "SourceAssets/reference/brand")
    logo = Image.open(os.path.join(b, "karm_logo_wordmark.png")).convert("RGB")
    # the wordmark sits on a dark plum field; crop to the mark and keep the field (blended with mix-blend-mode: screen)
    W, H = logo.size
    crop = logo.crop((round(W * 0.05), round(H * 0.08), round(W * 0.95), round(H * 0.84)))
    webp(crop, os.path.join(IMG, "logo.webp"), 900, 86)
    webp(crop, os.path.join(IMG, "logo-480.webp"), 480, 86)
    icon = Image.open(os.path.join(b, "karm_app_icon_crystal_ball.png")).convert("RGB")
    webp(icon, os.path.join(IMG, "icon-256.webp"), 256, 86)
    # rounded app icon for the page (iOS-like mask)
    ic = icon.resize((512, 512), Image.LANCZOS).convert("RGBA")
    mask = Image.new("L", (512 * 4, 512 * 4), 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, 512 * 4 - 1, 512 * 4 - 1], radius=115 * 4, fill=255)
    ic.putalpha(mask.resize((512, 512), Image.LANCZOS))
    ic.resize((256, 256), Image.LANCZOS).save(os.path.join(IMG, "app-icon-256.webp"), "WEBP", quality=88, method=6)
    icon.resize((512, 512), Image.LANCZOS).save(os.path.join(SITE, "assets", "icon-512.png"), optimize=True)
    icon.resize((180, 180), Image.LANCZOS).save(os.path.join(SITE, "assets", "apple-touch-icon.png"), optimize=True)
    ic.resize((32, 32), Image.LANCZOS).save(os.path.join(SITE, "assets", "favicon-32.png"), optimize=True)
    ic.resize((48, 48), Image.LANCZOS).save(os.path.join(SITE, "assets", "favicon-48.png"), optimize=True)
    # launch art (portrait) and the 3D chamber background for the hero
    launch = Image.open(os.path.join(GAME, "SourceAssets/launch/launch.png")).convert("RGB")
    webp(launch, os.path.join(IMG, "launch.webp"), 720, 80)
    bg = Image.open(os.path.join(GAME, "Verification/shots/home/launch_bg.png")).convert("RGB")
    webp(bg, os.path.join(IMG, "chamber-bg.webp"), min(1200, bg.width), 72)
    soft = bg.resize((bg.width // 4, bg.height // 4), Image.LANCZOS).filter(ImageFilter.GaussianBlur(6))
    webp(soft, os.path.join(IMG, "chamber-blur.webp"), 400, 60)


def fonts():
    from fontTools import subset
    from fontTools.ttLib import TTFont
    out = os.path.join(SITE, "assets", "fonts")
    os.makedirs(out, exist_ok=True)
    text_ranges = "U+0000-00FF,U+0100-017F,U+0131,U+0152-0153,U+02C6,U+02DA,U+02DC,U+2000-206F,U+20AC,U+2122,U+2190-2193,U+2212,U+2605-2606,U+263D-263E,U+2726,U+2727"
    for src, dst in (("Cinzel[wght].ttf", "cinzel.woff2"), ("CormorantGaramond[wght].ttf", "cormorant.woff2"),
                     ("CormorantGaramond-Italic[wght].ttf", "cormorant-italic.woff2")):
        f = TTFont(os.path.join(GAME, "SourceAssets/fonts", src))
        opts = subset.Options()
        opts.flavor = "woff2"
        opts.layout_features = ["*"]
        opts.name_IDs = ["*"]
        s = subset.Subsetter(opts)
        s.populate(unicodes=subset.parse_unicodes(text_ranges))
        s.subset(f)
        f.flavor = "woff2"
        f.save(os.path.join(out, dst))
    for lic in ("OFL_cinzel.txt", "OFL_cormorantgaramond.txt"):
        shutil.copyfile(os.path.join(GAME, "SourceAssets/fonts", lic), os.path.join(out, lic))


if __name__ == "__main__":
    shots(); cards(); brand(); fonts()
    print("assets written to", os.path.join(SITE, "assets"))
