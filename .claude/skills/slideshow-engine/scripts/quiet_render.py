#!/usr/bin/env python3
"""@quiet.reps4 slideshow (founder 2026-12-01: 1 video + 2 slideshows a day). Minimal Line gold on black, 1080x1920.

  python3 quiet_render.py <set_dir>     # reads <set_dir>/quiet.json -> final/preview/slide-NN.jpg + final/contact-sheet.jpg

quiet.json slides:
  {"image": "path/to/gold-line.png", "lines": [["line", "white|grey|gold", size], ...], "cite": "Plotkin et al. 2023, Front Physiol"}
  {"app": "01-app/assets/demos/one-tap-frame0.png", "crop": [l,t,r,b], "lines": [...], "example": true}   # real app screen + App Store card
Text sits in the top third (never in TikTok's bottom caption strip). Persona: never talks about it, keeps going.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from store_card import paste_card

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
W, H = 1080, 1920
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
COL = {"white": (245, 244, 240), "grey": (150, 150, 150), "gold": (255, 196, 120)}


def wrap(d, t, f, mw):
    out, line = [], ""
    for w in t.split():
        x = (line + " " + w).strip()
        if d.textlength(x, font=f) <= mw: line = x
        else: out.append(line); line = w
    return out + [line]


def text_block(img, lines, y):
    d = ImageDraw.Draw(img)
    for txt, col, size in lines:
        f = ImageFont.truetype(BOLD if size >= 56 else SEMI, size)
        for ln in wrap(d, txt, f, W - 160):
            d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=COL.get(col, COL["white"])); y += int(size * 1.25)
        y += int(size * 0.35)
    return y


def render(set_dir):
    sp = json.load(open(os.path.join(set_dir, "quiet.json")))
    out = os.path.join(set_dir, "final", "preview"); os.makedirs(out, exist_ok=True); pages = []
    for n, s in enumerate(sp["slides"], 1):
        img = Image.new("RGB", (W, H), (0, 0, 0))
        if s.get("image"):
            im = Image.open(os.path.join(ROOT, s["image"])).convert("RGB"); im = im.resize((W, int(im.height * W / im.width)), Image.LANCZOS)
            img.paste(im, (0, H - im.height))
            # fade the top of the art into black so the text reads
            g = Image.linear_gradient("L").resize((W, 700)); img.paste((0, 0, 0), (0, 0, W, 700), Image.eval(g, lambda v: 255 - v))
        if s.get("app"):
            sh = Image.open(os.path.join(ROOT, s["app"])).convert("RGB"); c = s.get("crop", [0, 0, 1, 1])
            sh = sh.crop((int(c[0] * sh.width), int(c[1] * sh.height), int(c[2] * sh.width), int(c[3] * sh.height)))
            sh.thumbnail((760, 820), Image.LANCZOS); m = Image.new("L", sh.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0) + sh.size, 40, fill=255)
            x, y = (W - sh.width) // 2, 560; img.paste(sh, (x, y), m)
            d = ImageDraw.Draw(img); d.rounded_rectangle([x - 10, y - 10, x + sh.width + 10, y + sh.height + 10], 48, outline=(70, 58, 40), width=6)
            if s.get("example"):
                f = ImageFont.truetype(BOLD, 28); tw = d.textlength("example", font=f)
                d.rounded_rectangle([x + sh.width - tw - 40, y - 56, x + sh.width, y - 12], 10, fill=COL["gold"]); d.text((x + sh.width - tw - 20, y - 52), "example", font=f, fill=(0, 0, 0))
            paste_card(img, H - 340, "dark", 900)
        text_block(img, s.get("lines", []), 210)
        if s.get("cite"):
            d = ImageDraw.Draw(img); f = ImageFont.truetype(SEMI, 30); d.text(((W - d.textlength(s["cite"], font=f)) / 2, 470), s["cite"], font=f, fill=(120, 120, 120))
        img.save(os.path.join(out, f"slide-{n:02d}.jpg"), quality=93); pages.append(img)
    sh = Image.new("RGB", (len(pages) * 290, 520), (30, 30, 30))
    for i, p in enumerate(pages): sh.paste(p.resize((281, 500)), (5 + i * 290, 10))
    sh.save(os.path.join(set_dir, "final", "contact-sheet.jpg"), quality=88)
    print(f"rendered {len(pages)} slides -> {set_dir}/final")


if __name__ == "__main__":
    render(sys.argv[1])
