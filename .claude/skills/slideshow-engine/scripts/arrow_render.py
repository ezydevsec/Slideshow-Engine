#!/usr/bin/env python3
"""@earndapp "pick 1 per slide" slideshow, the current @arrowfitnessapp / @bluebro.fit structure (checked 2026-11-15),
on @earndapp's black + lime brand. Real EARND exercises, our graphite mascot, real app screen. No invented reviews.

  python3 arrow_render.py <set_dir>     # reads <set_dir>/arrow.json, writes final/preview/slide-NN.jpg (1080x1350)

arrow.json slides:
  {"type": "cover", "title": [["the science of the", false], ["perfect upper day", true]], "sub": "(pick 1 exercise per slide → your full workout)", "pose": "cover-arms-open"}
  {"type": "structure", "title": "the structure", "sub": "...", "items": ["chest (pressing)", ...]}
  {"type": "pick", "n": 1, "muscle": "chest (pressing)", "sets": "2 × 4–8", "anatomy": "chest", "options": [["machine chest press", "chest-press"], ["pec deck", "pec-deck"]], "note": "optional cue"}
  {"type": "app", "title": [["EARND shows you", false], ["what to beat", true], ["on every set", false]], "shot": "01-app/assets/x.png", "crop": [l,t,r,b], "example": true, "footer": "launches soon. follow for the launch."}
"""
import json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
W, H, M = 1080, 1350, 80
BG, INK, SOFT, LIME, DARK = (11, 12, 13), (245, 244, 240), (138, 142, 146), (198, 255, 61), (11, 12, 13)   # content brief 2026-11-24
BLACK = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; BOLD = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"   # brief: Inter Bold 700 headlines, SemiBold 600 subheads
ITAL = "/usr/share/fonts/opentype/inter/Inter-MediumItalic.otf"
if not os.path.exists(ITAL): ITAL = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F = lambda p, s: ImageFont.truetype(p, s)


def hl_line(d, x, y, text, size, hl, center=False):
    f = F(BLACK, size); tw = d.textlength(text, font=f)
    if center: x = (W - tw) / 2
    if hl:
        d.rounded_rectangle([x - 10, y + size * 0.12, x + tw + 10, y + size * 1.08], 10, fill=LIME)
        d.text((x, y), text, font=f, fill=DARK)
    else:
        d.text((x, y), text, font=f, fill=INK)
    return y + size * 1.12


def pose(name):
    if name.startswith(("3d/", "mk/")):   # 3d/ = ivory 3D still; mk/ = graphite mascot in MoveKit poses (founder 27 Dec); rounded card
        sub = ("mascot-3d", "stills") if name.startswith("3d/") else ("movekit-poses", "mascot")
        im = Image.open(os.path.join(ROOT, "01-app", "brand", *sub, name[3:] + ".png")).convert("RGB")
        if im.width >= im.height:   # square stills: trim the empty sides so the figure fills a taller card
            cw = int(im.height * 0.82); im = im.crop(((im.width - cw) // 2, 0, (im.width + cw) // 2, im.height))
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0) + im.size, int(im.width * 0.05), fill=255)
        im = im.convert("RGBA"); im.putalpha(m); return im
    return Image.open(os.path.join(ROOT, "01-app", "brand", "poses", f"{name}-cutout.png")).convert("RGBA")


def anatomy(name, size):
    """Red-muscle anatomy art recoloured to lime on a light card (Arrow's green-muscle look)."""
    im = Image.open(os.path.join(ROOT, "01-app", "brand", "anatomy", f"{name}.png")).convert("RGB")
    a = np.asarray(im).astype(np.float32); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = np.clip((r - (g + b) / 2) / 120, 0, 1)[..., None]
    a = a * (1 - red) + np.array(LIME, np.float32) * red * (0.55 + 0.45 * (a.mean(axis=2, keepdims=True) / 255))
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); im.thumbnail((size, size))
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0) + im.size, 26, fill=255)
    return im, m


def fit_in(img, im, box):
    x0, y0, x1, y1 = box; im = im.copy(); im.thumbnail((x1 - x0, y1 - y0), Image.LANCZOS)
    img.paste(im, (int(x0 + (x1 - x0 - im.width) / 2), int(y1 - im.height)), im)


def render(set_dir):
    sp = json.load(open(os.path.join(set_dir, "arrow.json")))
    import no_example; sp = no_example.strip(sp)  # founder 16 Dec: no "example" tags
    out = os.path.join(set_dir, "final", "preview"); os.makedirs(out, exist_ok=True)
    for f_ in os.listdir(out): os.remove(os.path.join(out, f_))
    pages = []
    for n, s in enumerate(sp["slides"], 1):
        img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img); t = s["type"]
        if t == "cover":
            y = 150
            if s.get("comment"):  # reply-to-comment cover: the viewer's comment in a white bubble above the title
                fl, fc = F(BOLD, 28), F(BLACK, 46); lab = s.get("comment_label", "replying to your comment")
                bw = max(d.textlength(lab, font=fl), d.textlength(s["comment"], font=fc)) + 72
                bx = (W - bw) / 2; d.rounded_rectangle([bx, 110, bx + bw, 250], 34, fill=(255, 255, 255))
                d.polygon([(bx + 60, 248), (bx + 96, 248), (bx + 66, 282)], fill=(255, 255, 255))
                d.text((bx + 36, 128), lab, font=fl, fill=(120, 120, 125)); d.text((bx + 36, 170), s["comment"], font=fc, fill=DARK)
                y = 320
            if s.get("bignum"):   # cover style C2: one giant lime number, then the hook (cover tests, founder 3 Dec)
                fb = F(BLACK, s.get("bignum_size", 420)); tw = d.textlength(s["bignum"], font=fb)
                d.text(((W - tw) / 2, y - 60), s["bignum"], font=fb, fill=LIME); y += int(s.get("bignum_size", 420) * 0.95)
            if s.get("split"):    # cover style C4: ✗ left pose / ✓ right pose under the hook
                for text, hl in s["title"]: y = hl_line(d, 0, y, text, 84, hl, center=True)
                (lp, ll), (rp, rl) = s["split"]; top = y + 60; bot = H - 120
                fit_in(img, pose(lp), (M, top, W // 2 - 20, bot)); fit_in(img, pose(rp), (W // 2 + 20, top, W - M, bot)); d = ImageDraw.Draw(img)
                d.line([(W // 2, top + 40), (W // 2, bot)], fill=LIME, width=5)
                for i, (lab, col, mark) in enumerate(((ll, SOFT, "✗"), (rl, LIME, "✓"))):
                    f2 = F(BLACK, 44); x0 = M if i == 0 else W // 2 + 20; x1 = W // 2 - 20 if i == 0 else W - M
                    t2 = f"{mark} {lab}"; d.text(((x0 + x1 - d.textlength(t2, font=f2)) / 2, bot + 20), t2, font=f2, fill=col)
                s = dict(s, title=[], pose=None)
            for text, hl in s["title"]: y = hl_line(d, 0, y, text, 92, hl, center=True)
            if s.get("sub"):
                f = F(ITAL, 34); tw = d.textlength(s["sub"], font=f); d.text(((W - tw) / 2, y + 20), s["sub"], font=f, fill=SOFT); y += 80
            if s.get("checklist"):   # cover style C6: ticked items visible on slide 1, mascot small on the right
                fc = F(BOLD, 52); yy = y + 40
                for it in s["checklist"]:
                    d.rounded_rectangle([M, yy, M + 64, yy + 64], 14, fill=LIME); d.text((M + 12, yy - 2), "✓", font=F(BLACK, 54), fill=BG)
                    d.text((M + 96, yy + 2), it, font=fc, fill=(245, 244, 240)); yy += 100
                if s.get("pose"): fit_in(img, pose(s["pose"]), (W // 2 + 100, y + 120, W - 20, H - 30))
                s = dict(s, pose=None)
            if s.get("pose"): fit_in(img, pose(s["pose"]), (M, y + 20, W - M, H - 40))   # no mascot on @earndapp since the brief (2026-11-24)
            if s.get("shot"):                          # real screen under the cover title, in a stroked phone frame (brief look)
                sh = Image.open(os.path.join(ROOT, s["shot"])).convert("RGB"); c = s.get("crop", [0, 0, 1, 1])
                sh = sh.crop((int(c[0] * sh.width), int(c[1] * sh.height), int(c[2] * sh.width), int(c[3] * sh.height)))
                sh.thumbnail((W - 2 * M - 120, H - y - 120), Image.LANCZOS)
                m = Image.new("L", sh.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0) + sh.size, 36, fill=255)
                px = (W - sh.width) // 2; py = int(y + 50); img.paste(sh, (px, py), m)
                d.rounded_rectangle([px - 10, py - 10, px + sh.width + 10, py + sh.height + 10], 44, outline=(42, 45, 48), width=8)
        elif t == "structure":
            y = 150; y = hl_line(d, M, y, s["title"], 80, False)
            if s.get("sub"):
                f = F(ITAL, 34); d.text((M, y + 10), s["sub"], font=f, fill=SOFT); y += 70
            y += 50
            for it in s["items"]:
                d.ellipse([M, y, M + 52, y + 52], fill=LIME)
                d.line([(M + 13, y + 27), (M + 23, y + 37), (M + 40, y + 16)], fill=DARK, width=6, joint="curve")
                d.text((M + 80, y + 4), it, font=F(BOLD, 44), fill=INK); y += 92
            if s.get("note"): d.text((M, y + 30), s["note"], font=F(BOLD, 38), fill=LIME)
        elif t == "swap":   # "X → Y" swap card (29 Dec): ✗ left, ✓ right, study line under the title
            y = 130; f = F(BLACK, 30); pill = f"swap {s['n']}"; pw = d.textlength(pill, font=f)
            d.rounded_rectangle([M, y, M + pw + 32, y + 50], 25, fill=LIME); d.text((M + 16, y + 7), pill, font=f, fill=DARK)
            ana, am = anatomy(s["anatomy"], 230); img.paste(ana, (W - M - ana.width, y - 10), am)
            y += 80; d.text((M, y), s["muscle"], font=F(BLACK, 66), fill=INK); y += 90
            d.text((M, y), s["result"], font=F(BOLD, 40), fill=LIME); y += 60
            if s.get("note"): d.text((M, y), s["note"], font=F(ITAL, 30), fill=SOFT); y += 50
            top = max(y + 30, 470); bot = H - 150; mid = W // 2
            for i, (name, p) in enumerate(s["options"]):
                x0 = M if i == 0 else mid + 20; x1 = mid - 20 if i == 0 else W - M
                im3 = pose(p); im3.thumbnail((x1 - x0, bot - top), Image.LANCZOS)
                ly = int(top + (bot - top - im3.height) / 2); img.paste(im3, (int(x0 + (x1 - x0 - im3.width) / 2), ly), im3)
                lab = ("✗ " if i == 0 else "✓ ") + name; f2 = F(BOLD, 36); tw = d.textlength(lab, font=f2)
                d.text(((x0 + x1 - tw) / 2, bot + 30), lab, font=f2, fill=SOFT if i == 0 else LIME)
            d = ImageDraw.Draw(img); d.line([(mid, top + 40), (mid, bot)], fill=LIME, width=5)
        elif t == "pick":
            y = 130
            pill = "pick 1" if len(s["options"]) > 1 else "do this"
            f = F(BLACK, 30); pw = d.textlength(pill, font=f)
            d.rounded_rectangle([M, y, M + pw + 32, y + 50], 25, fill=LIME); d.text((M + 16, y + 7), pill, font=f, fill=DARK)
            ana, am = anatomy(s["anatomy"], 230); img.paste(ana, (W - M - ana.width, y - 10), am)
            y += 80
            d.text((M, y), f"{s['n']} · {s['muscle']}", font=F(BLACK, 66), fill=INK); y += 90
            d.text((M, y), s["sets"], font=F(BOLD, 40), fill=SOFT); y += 70
            if s.get("note"): d.text((M, y), s["note"], font=F(ITAL, 32), fill=SOFT); y += 50
            top = max(y + 30, 450); bot = H - 150; mid = W // 2
            for i, (name, p) in enumerate(s["options"]):
                x0 = M if i == 0 else mid + 20; x1 = mid - 20 if i == 0 else W - M
                if len(s["options"]) == 1: x0, x1 = M + 120, W - M - 120
                if p.startswith(("3d/", "mk/")):   # mascot cards: as big as the column allows, centred in the free space
                    im3 = pose(p); im3.thumbnail((x1 - x0, bot - top), Image.LANCZOS)
                    ly = int(top + (bot - top - im3.height) / 2)
                    img.paste(im3, (int(x0 + (x1 - x0 - im3.width) / 2), ly), im3); ly += im3.height - (bot - 0)
                else: fit_in(img, pose(p), (x0, top, x1, bot)); ly = 0
                f2 = F(BOLD, 38); tw = d.textlength(name, font=f2)
                d.text(((x0 + x1 - tw) / 2, bot + 30 + ly), name, font=f2, fill=INK)
            d = ImageDraw.Draw(img)
            if len(s["options"]) > 1: d.line([(mid, top + 40), (mid, bot)], fill=LIME, width=5)
        elif t == "app":
            y = 120
            for text, hl in s["title"]: y = hl_line(d, 0, y, text, 76, hl, center=True)
            sh = Image.open(os.path.join(ROOT, s["shot"])).convert("RGB"); c = s.get("crop", [0, 0, 1, 1])
            sh = sh.crop((int(c[0] * sh.width), int(c[1] * sh.height), int(c[2] * sh.width), int(c[3] * sh.height)))
            if s.get("store_card"): from store_card import card as _sc; _ch = _sc("dark", 900).height
            sh.thumbnail((W - 2 * M, H - y - (_ch + 150 if s.get("store_card") else 240)), Image.LANCZOS)
            m = Image.new("L", sh.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0) + sh.size, 36, fill=255)
            px = (W - sh.width) // 2; py = int(y + 60); img.paste(sh, (px, py), m)
            d.rounded_rectangle([px - 10, py - 10, px + sh.width + 10, py + sh.height + 10], 44, outline=(42, 45, 48), width=8)   # stroked phone frame (brief)
            if s.get("example"):
                f = F(BLACK, 28); tw = d.textlength("example", font=f)
                d.rounded_rectangle([px + sh.width - tw - 40, py - 54, px + sh.width, py - 10], 10, fill=LIME); d.text((px + sh.width - tw - 20, py - 50), "example", font=f, fill=DARK)
            if s.get("store_card"):   # App Store recognition card (founder 2026-12-01): real icon + listing name, replaces the footer
                from store_card import paste_card; paste_card(img, H - 50, "dark", 900)
            elif s.get("footer"):
                f = F(BOLD, 40); tw = d.textlength(s["footer"], font=f); d.text(((W - tw) / 2, H - 110), s["footer"], font=f, fill=LIME)
        p = os.path.join(out, f"slide-{n:02d}.jpg"); img.save(p, quality=93); pages.append(img)
    tw_ = 300; sheet = Image.new("RGB", (tw_ * len(pages) + 8 * (len(pages) - 1), int(tw_ * H / W)), "white")
    for i, pg in enumerate(pages): sheet.paste(pg.resize((tw_, int(tw_ * H / W))), (i * (tw_ + 8), 0))
    sheet.save(os.path.join(set_dir, "final", "contact-sheet.jpg"), quality=88)
    print(f"rendered {len(pages)} slides -> {set_dir}/final")


if __name__ == "__main__":
    render(sys.argv[1])
