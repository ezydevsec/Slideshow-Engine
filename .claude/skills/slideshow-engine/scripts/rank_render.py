#!/usr/bin/env python3
"""Ryo (@ryo.lifts0) ranking cards (founder 2026-12-12: the manga look is dropped; "ranking cards" in the @arrowfitnessapp
style: "ranking every X exercise. sorry, Y fans."). Clean white cards, colour Ryo cutouts, ONE accent: Ryo yellow #FFD60A.

  python3 rank_render.py <set_dir>     # reads <set_dir>/rank.json -> final/preview/slide-NN.jpg (1080x1350)

rank.json slides:
  {"type": "cover", "kicker": "ranking every", "title": "chest exercise.", "sorry": "sorry, bench fans.", "pose": "cover-arms-crossed"}
  {"type": "board", "title": "the full ranking", "rows": [["S", [["machine chest press", "chest-press"], ["incline db press", null]]], ...]}
  {"type": "app", "title": ["line 1", "line 2"], "shot": "01-app/assets/demos/one-tap-frame0.png", "crop": [0,0,1,1], "example": true}
  {"type": "card", "tier": "S", "name": "machine chest press", "pose": "chest-press", "line": "why, one line", "n": "1 of 3"}
  {"type": "muscle", "name": "chest", "count": "2", "unit": "exercises", "line": "one press, one fly.", "n": "1 of 5",
   "moves": [["machine chest press", "mk/chest-press", "2 × 4–8"], ["pec deck", "mk/pec-deck", "2 × 4–8"]]}
     (@bluebro.fit "how many exercises every muscle actually needs", 122K, founder 28 Dec: "make a couple versions")
Poses: 01-app/brand/earnie-v3/<pose>.png (white background, cut out by colour distance).
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
W, H = 1080, 1350
BG = (255, 255, 255); INK = (17, 17, 19); GREY = (120, 122, 128); LINE = (228, 228, 231); CARD = (246, 246, 247)
YEL = (255, 214, 10)   # Ryo's only accent
BL = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; BO = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
SE = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
F = ImageFont.truetype


def cutout(name, box):
    """Pose on transparent: near-white pixels become transparent, soft edge."""
    path = (os.path.join(ROOT, "01-app", "brand", "movekit-poses", "ryo", name[3:] + ".png") if name.startswith("mk/")   # MoveKit poses (founder 27 Dec)
            else os.path.join(ROOT, "01-app", "brand", "earnie-v3", f"{name}.png"))
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(np.int16); dist = (255 - a).max(axis=2)
    alpha = np.clip((dist - 6) * 16, 0, 255).astype(np.uint8)
    rgba = im.convert("RGBA"); rgba.putalpha(Image.fromarray(alpha).filter(ImageFilter.GaussianBlur(0.8)))
    bb = rgba.getbbox(); rgba = rgba.crop(bb); rgba.thumbnail(box, Image.LANCZOS); return rgba


def fit(d, text, path, size, maxw):
    f = F(path, size)
    while d.textlength(text, font=f) > maxw and size > 20: size -= 2; f = F(path, size)
    return f


def badge(d, x, y, s, t):
    """Tier badge: S = yellow with black letter, others black with white letter."""
    fill, fg = (YEL, INK) if t == "S" else (INK, (255, 255, 255))
    d.rounded_rectangle([x, y, x + s, y + s], int(s * 0.22), fill=fill)
    f = F(BL, int(s * 0.62)); bb = d.textbbox((0, 0), t, font=f)
    d.text((x + (s - (bb[2] - bb[0])) / 2 - bb[0], y + (s - (bb[3] - bb[1])) / 2 - bb[1]), t, font=f, fill=fg)


def highlight(d, cx, y, text, f):
    tw = d.textlength(text, font=f); bb = d.textbbox((0, 0), text, font=f)
    d.rectangle([cx - tw / 2 - 16, y + bb[1] + (bb[3] - bb[1]) * 0.35, cx + tw / 2 + 16, y + bb[3] + 8], fill=YEL)
    d.text((cx - tw / 2, y), text, font=f, fill=INK)


def cover(s):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img); y = 90
    f = F(BO, 52); d.text(((W - d.textlength(s["kicker"], font=f)) / 2, y), s["kicker"], font=f, fill=GREY); y += 74
    f = fit(d, s["title"], BL, 118, W - 90); d.text(((W - d.textlength(s["title"], font=f)) / 2, y), s["title"], font=f, fill=INK); y += f.size + 30
    f = fit(d, s["sorry"], BL, 70, W - 160); highlight(d, W / 2, y, s["sorry"], f); y += f.size + 50
    p = cutout(s.get("pose", "cover-arms-crossed"), (W - 120, H - y)); img.paste(p, ((W - p.width) // 2, H - p.height), p)
    return img


def board(s):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    f = F(BL, 64); d.text((60, 70), s["title"], font=f, fill=INK)
    if s.get("sub"): d.text((60, 150), s["sub"], font=F(SE, 34), fill=GREY)
    rows = s["rows"]; top = 220; gap = 22; rh = (H - top - 50 - gap * (len(rows) - 1)) // len(rows); y = top
    for t, items in rows:
        badge(d, 60, y + (rh - 120) // 2, 120, t)
        x0 = 210; n = max(2, max(len(r[1]) for r in rows)); cw = (W - 60 - x0 - 16 * (n - 1)) // n
        for k, (name, pose) in enumerate(items):
            x = x0 + k * (cw + 16)
            d.rounded_rectangle([x, y, x + cw, y + rh], 22, fill=CARD, outline=(YEL if t == "S" else LINE), width=4 if t == "S" else 2)
            fn = F(BO, 30 if cw > 300 else 25); lines = wrap(d, name, fn, cw - 24); ty = y + rh - 18 - 34 * len(lines)
            if pose:
                p = cutout(pose, (cw - 20, ty - y - 16)); img.paste(p, (x + (cw - p.width) // 2, ty - 8 - p.height), p)
            else:
                ty = y + (rh - 30 * len(lines)) // 2
            for i, ln in enumerate(lines): d.text((x + (cw - d.textlength(ln, font=fn)) / 2, ty + i * 34), ln, font=fn, fill=INK)
        y += rh + gap
    return img


def wrap(d, text, f, maxw):
    out, cur = [], ""
    for w_ in text.split():
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw or not cur: cur = t
        else: out.append(cur); cur = w_
    return out + [cur]


def app(s):
    from store_card import paste_card
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img); y = 70
    for i, ln in enumerate(s["title"]):
        f = fit(d, ln, BL, 60, W - 120)
        if i == len(s["title"]) - 1 and s.get("hl", True): highlight(d, W / 2, y, ln, f)
        else: d.text(((W - d.textlength(ln, font=f)) / 2, y), ln, font=f, fill=INK)
        y += f.size + 18
    sh = Image.open(os.path.join(ROOT, s["shot"])).convert("RGB"); c = s.get("crop", [0, 0, 1, 1])
    sh = sh.crop((int(c[0] * sh.width), int(c[1] * sh.height), int(c[2] * sh.width), int(c[3] * sh.height)))
    sh.thumbnail((700, H - y - 330), Image.LANCZOS); x = (W - sh.width) // 2; yy = y + 90
    m = Image.new("L", sh.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0) + sh.size, 40, fill=255)
    img.paste(sh, (x, yy), m); d.rounded_rectangle([x - 9, yy - 9, x + sh.width + 9, yy + sh.height + 9], 48, outline=(42, 45, 48), width=8)
    if s.get("example"):
        f = F(BO, 28); tw = d.textlength("example", font=f); d.rounded_rectangle([W / 2 - tw / 2 - 18, yy - 58, W / 2 + tw / 2 + 18, yy - 14], 22, fill=INK)
        d.text((W / 2 - tw / 2, yy - 53), "example", font=f, fill="white")
    paste_card(img, H - 40, "light", 880)
    return img


def card(s):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    x0, y0, x1, y1 = 60, 60, W - 60, H - 330
    d.rounded_rectangle([x0, y0, x1, y1], 44, fill=CARD, outline=(YEL if s["tier"] == "S" else LINE), width=6 if s["tier"] == "S" else 3)
    p = cutout(s["pose"], (x1 - x0 - 80, y1 - y0 - 60)); img.paste(p, ((W - p.width) // 2, y1 - 20 - p.height), p)
    badge(d, x0 + 30, y0 + 30, 150, s["tier"])
    if s.get("n"): f = F(BO, 32); d.text((x1 - 30 - d.textlength(s["n"], font=f), y0 + 40), s["n"], font=f, fill=GREY)
    f = fit(d, s["name"], BL, 76, W - 120); d.text((60, y1 + 36), s["name"], font=f, fill=INK)
    fy = y1 + 36 + f.size + 26; fl = F(SE, 40)
    for i, ln in enumerate(wrap(d, s["line"], fl, W - 120)[:3]): d.text((60, fy + i * 52), ln, font=fl, fill=GREY)
    return img


def muscle(s):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    f = F(BL, 96); d.text((60, 56), s["name"], font=f, fill=INK)
    if s.get("n"): fn = F(BO, 32); d.text((W - 60 - d.textlength(s["n"], font=fn), 80), s["n"], font=fn, fill=GREY)
    y = 196; r = 74; cx = 60 + r
    d.ellipse([cx - r, y, cx + r, y + 2 * r], fill=YEL)
    fc = fit(d, s["count"], BL, 92, 2 * r - 20); bb = d.textbbox((0, 0), s["count"], font=fc)
    d.text((cx - (bb[2] - bb[0]) / 2 - bb[0], y + r - (bb[3] - bb[1]) / 2 - bb[1]), s["count"], font=fc, fill=INK)
    d.text((cx + r + 26, y + r - 30), s.get("unit", "exercises"), font=F(BO, 50), fill=INK)
    fl = F(SE, 38); ly = y + 2 * r + 26
    for i, ln in enumerate(wrap(d, "✓ " + s["line"], fl, W - 120)[:2]): d.text((60, ly + i * 48), ln, font=fl, fill=GREY)
    mv = s["moves"]; top = ly + 2 * 48 + 30; n = len(mv); gap = 22; cw = (W - 120 - gap * (n - 1)) // n; ch = H - 50 - top
    for k, (nm, pose, rx) in enumerate(mv):
        x = 60 + k * (cw + gap)
        d.rounded_rectangle([x, top, x + cw, top + ch], 26, fill=CARD, outline=LINE, width=2)
        fn = fit(d, nm, BO, 36, cw - 30); fr = F(BL, 34)
        ty = top + ch - 110
        p = cutout(pose, (cw - 30, ty - top - 30)); img.paste(p, (x + (cw - p.width) // 2, ty - 12 - p.height), p)
        d.text((x + (cw - d.textlength(nm, font=fn)) / 2, ty + 4), nm, font=fn, fill=INK)
        tw = d.textlength(rx, font=fr); d.rounded_rectangle([x + (cw - tw) / 2 - 14, ty + 52, x + (cw + tw) / 2 + 14, ty + 96], 12, fill=YEL)
        d.text((x + (cw - tw) / 2, ty + 54), rx, font=fr, fill=INK)
    return img


def render(set_dir):
    sp = json.load(open(os.path.join(set_dir, "rank.json")))
    import no_example; sp = no_example.strip(sp)  # founder 16 Dec: no "example" tags
    out = os.path.join(set_dir, "final", "preview"); os.makedirs(out, exist_ok=True)
    for f_ in os.listdir(out): os.remove(os.path.join(out, f_))
    pages = []
    for n, s in enumerate(sp["slides"], 1):
        img = {"cover": cover, "board": board, "app": app, "card": card, "muscle": muscle}[s["type"]](s)
        img.save(os.path.join(out, f"slide-{n:02d}.jpg"), quality=93); pages.append(img)
    sh = Image.new("RGB", (len(pages) * 310, 400), (230, 230, 230))
    for i, p in enumerate(pages): sh.paste(p.resize((300, 375)), (5 + i * 310, 12))
    sh.save(os.path.join(set_dir, "final", "contact-sheet.jpg"), quality=90)
    print(f"rendered {len(pages)} slides -> {set_dir}/final")


if __name__ == "__main__":
    render(sys.argv[1])
