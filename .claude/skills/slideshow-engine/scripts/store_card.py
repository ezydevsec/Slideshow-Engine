#!/usr/bin/env python3
"""App Store recognition card for slide 3 (founder 2026-12-01, from the George Lampropoulos slideshow article):
the real EARND icon + the real listing name and subtitle + "Search EARND Hypertrophy", so a viewer who sees a
second post recognises the icon. Dark theme = the founder's real App Store screenshot (iPhone, dark mode, 1 Dec;
the "Open" button blanked out). Light theme (Ryo) = rebuilt from the listing data. Never the web listing header:
it says "Free · In-App Purchases" and "free" is a banned word in posts.

  from store_card import card, paste_card
  paste_card(img, bottom_y, theme="dark"|"light", width=900)   # draws the card with its bottom edge at bottom_y; returns its top y

  python3 store_card.py   # writes 01-app/assets/app-store-card-{dark,light}.png previews
"""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
ICON = os.path.join(ROOT, "01-app/assets/app-icon.png")      # artworkUrl512 from the iTunes lookup API (id6838016180)
NAME = "EARND: Hypertrophy Tracker"                           # App Store listing name
SUB = "Progressive overload workouts"                         # App Store listing subtitle
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
THEMES = {  # card, stroke, name, sub, cta
    "dark": ((28, 30, 32), (42, 45, 48), (245, 244, 240), (138, 142, 146), (198, 255, 61)),
    "light": ((255, 255, 255), (225, 222, 215), (20, 20, 22), (110, 110, 115), (20, 20, 22)),
}


HEADER = os.path.join(ROOT, "01-app/assets/app-store-header.png")   # founder's real App Store screenshot (1 Dec), dark mode, "Open" button blanked


def real_card(width=900):
    """Dark theme: the real App Store header (icon, name, subtitle) + our search line where the button was."""
    h0 = Image.open(HEADER).convert("RGB"); k = (width - 40) / h0.width
    hd = h0.resize((width - 40, int(h0.height * k)), Image.LANCZOS)
    H = hd.height + 40; im = Image.new("RGBA", (width, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, width - 1, H - 1], 34, fill=(0, 0, 0), outline=(42, 45, 48), width=3)
    im.paste(hd, (20, 20))
    x, y = 20 + int(420 * k), 20 + int(282 * k); f = ImageFont.truetype(BOLD, int(46 * k)); cc = (198, 255, 61)
    r = int(14 * k); cx, cy = x + r, y + int(26 * k)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=cc, width=max(2, int(5 * k)))
    d.line([cx + int(r * 0.7), cy + int(r * 0.7), cx + int(r * 1.6), cy + int(r * 1.6)], fill=cc, width=max(2, int(5 * k)))
    d.text((x + int(46 * k), y), "Search EARND Hypertrophy", font=f, fill=cc)
    return im


def card(theme="dark", width=900):
    if theme == "dark" and os.path.exists(HEADER): return real_card(width)
    bg, st, cn, cs, cc = THEMES[theme]
    s = width / 900; h = int(190 * s)
    im = Image.new("RGBA", (width, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, width - 1, h - 1], int(34 * s), fill=bg, outline=st, width=max(2, int(3 * s)))
    isz = int(140 * s); ic = Image.open(ICON).convert("RGB").resize((isz, isz), Image.LANCZOS)
    m = Image.new("L", (isz, isz), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, isz - 1, isz - 1], int(isz * 0.225), fill=255)
    pad = (h - isz) // 2; im.paste(ic, (pad, pad), m)
    x = pad + isz + int(30 * s); tw = width - x - int(24 * s)

    def fit(text, path, size):
        f = ImageFont.truetype(path, int(size * s))
        while d.textlength(text, font=f) > tw: f = ImageFont.truetype(path, f.size - 1)
        return f
    f1, f2, f3 = fit(NAME, BOLD, 40), fit(SUB, SEMI, 30), fit("Search EARND Hypertrophy · App Store", BOLD, 30)
    y = pad + int(4 * s)
    d.text((x, y), NAME, font=f1, fill=cn); y += int(54 * s)
    d.text((x, y), SUB, font=f2, fill=cs); y += int(46 * s)
    # magnifier glyph drawn by hand (emoji render as boxes in Inter)
    r = int(10 * s); cx, cy = x + r, y + int(16 * s)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=cc, width=max(2, int(4 * s)))
    d.line([cx + int(r * 0.7), cy + int(r * 0.7), cx + int(r * 1.6), cy + int(r * 1.6)], fill=cc, width=max(2, int(4 * s)))
    d.text((x + int(34 * s), y), "Search EARND Hypertrophy · App Store", font=f3, fill=cc)
    return im


def paste_card(img, bottom, theme="dark", width=900):
    c = card(theme, width); top = int(bottom - c.height)
    img.paste(c, ((img.width - c.width) // 2, top), c)
    return top


if __name__ == "__main__":
    for t in THEMES:
        c = card(t); bgc = (11, 12, 13) if t == "dark" else (250, 248, 244)
        out = Image.new("RGB", (c.width + 80, c.height + 80), bgc); out.paste(c, (40, 40), c)
        out.save(os.path.join(ROOT, f"01-app/assets/app-store-card-{t}.png")); print("wrote", t)
