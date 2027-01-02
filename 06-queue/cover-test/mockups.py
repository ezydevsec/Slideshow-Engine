"""Cover-visual test mock-ups (founder 29 Dec: "make the cover mockups"). Same hook per account, 3 looks:
a = current cover (our renderer), b = huge heavy caps title + figure filling the frame, c = muscle map hero.
python3 06-queue/cover-test/mockups.py -> 06-queue/cover-test/*.jpg + sheet.jpg"""
import os, sys, json, shutil, subprocess, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageOps
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "06-queue", "cover-test"); B = os.path.join(ROOT, "01-app", "brand")
OSW = os.path.join(B, "fonts", "Oswald.ttf"); INB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; INS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
LIME = (198, 255, 61); DARK = (11, 12, 13); TXT = (245, 244, 240); GREY = (138, 142, 146); YEL = (255, 214, 10); INK = (17, 17, 19)
SCR = os.path.join(ROOT, ".claude", "skills", "slideshow-engine", "scripts")

def osw(size, weight=700):
    f = ImageFont.truetype(OSW, size)
    try: f.set_variation_by_axes([weight])
    except Exception: pass
    return f

def fit_lines(d, lines, font_fn, maxw, start):
    s = start
    while s > 40:
        f = font_fn(s)
        if all(d.textlength(l, font=f) <= maxw for l, _ in lines): return f, s
        s -= 4
    return font_fn(s), s

def caps_block(img, lines, top, maxw, start, col_main, col_acc, hl_bg=None, shadow=False):
    d = ImageDraw.Draw(img); f, s = fit_lines(d, lines, lambda z: osw(z), maxw, start); y = top
    for text, acc in lines:
        w = d.textlength(text, font=f); x = (img.width - w) / 2
        if acc and hl_bg:
            d.rectangle([x - 14, y + s * 0.10, x + w + 14, y + s * 1.12], fill=hl_bg)
        if shadow: d.text((x + 4, y + 5), text, font=f, fill=(0, 0, 0))
        d.text((x, y), text, font=f, fill=(col_acc if acc and not hl_bg else (INK if acc and hl_bg else col_main)))
        y += s * 1.08
    return y

def cutout_white(path):   # earnie-v3: white bg -> alpha
    im = Image.open(path).convert("RGBA"); a = np.array(im).astype(int)
    dist = 255 * 3 - a[..., :3].sum(-1); alpha = np.clip(dist * 6, 0, 255)
    a[..., 3] = np.minimum(a[..., 3], alpha); return Image.fromarray(a.astype("uint8"))

def trim(im):
    bb = im.getchannel("A").getbbox(); return im.crop(bb) if bb else im

def tint_anatomy(path, col, bg):
    """anatomy art: white bg, grey body, red muscle -> recolour the red to col, put on bg."""
    im = Image.open(path).convert("RGBA"); a = np.array(im).astype(float)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    red = np.clip((r - (g + b) / 2) / 120, 0, 1)
    out = a.copy()
    shade = np.clip((r / 255) * 0.35 + 0.65, 0, 1)
    for i, c in enumerate(col): out[..., i] = a[..., i] * (1 - red) + c * red * shade
    if bg == DARK:   # dark theme: white paper -> transparent, grey body darkened
        lum = (r + g + b) / 3; paper = np.clip((lum - 225) / 25, 0, 1) * (1 - red)
        out[..., 3] = a[..., 3] * (1 - paper)
        for i in range(3): out[..., i] = out[..., i] * (1 - 0.55 * (1 - red))
    return trim(Image.fromarray(np.clip(out, 0, 255).astype("uint8")))

def render_current(kind, spec, name):
    d = tempfile.mkdtemp(); json.dump(spec, open(os.path.join(d, kind[1]), "w"))
    subprocess.run([sys.executable, os.path.join(SCR, kind[0]), d], check=True, capture_output=True)
    shutil.copy(os.path.join(d, "final", "preview", "slide-01.jpg"), os.path.join(OUT, name))

# ---------------- @earndapp: "how to build the perfect leg day"
render_current(("arrow_render.py", "arrow.json"), {"account": "@earndapp", "slides": [{"type": "cover", "title": [["how to build the", False], ["perfect leg day", True]],
    "sub": "(pick 1 exercise per slide → your full workout)", "pose": "pointing"}]}, "earndapp-a.jpg")
W, H = 1080, 1350
im = Image.new("RGB", (W, H), DARK)
fig = trim(Image.open(os.path.join(B, "poses", "pointing-cutout.png")).convert("RGBA")); fig = fig.resize((int(fig.width * 980 / fig.height), 980))
im.paste(fig, ((W - fig.width) // 2, H - fig.height + 40), fig)
caps_block(im, [("HOW TO BUILD THE", False), ("PERFECT LEG DAY", True)], 70, W - 110, 190, TXT, LIME, shadow=True)
ImageDraw.Draw(im).text((W / 2, 432), "6 exercises. 2 hard sets each.", font=ImageFont.truetype(INS, 40), fill=GREY, anchor="ma")
im.save(os.path.join(OUT, "earndapp-b.jpg"), quality=92)
im = Image.new("RGB", (W, H), DARK)
an = tint_anatomy(os.path.join(B, "anatomy", "quads.png"), LIME, DARK); an = an.resize((int(an.width * 900 / an.height), 900))
im.paste(an, (W - an.width - 20, H - an.height - 30), an)
fg = fig.resize((int(fig.width * 0.66), int(fig.height * 0.66))); im.paste(fg, (10, H - fg.height + 30), fg)
caps_block(im, [("THE PERFECT", False), ("LEG DAY", True)], 70, W - 110, 210, TXT, LIME)
d = ImageDraw.Draw(im); f = ImageFont.truetype(INS, 38)
for i, t in enumerate(["quads", "hamstrings", "glutes", "calves"]):
    d.text((70 + 0 * W, 470 + i * 58), t, font=f, fill=LIME if i == 0 else GREY)
im.save(os.path.join(OUT, "earndapp-c.jpg"), quality=92)

# ---------------- Ryo: "your whole body in 8 exercises"
render_current(("rank_render.py", "rank.json"), {"account": "@ryo.lifts0", "slides": [{"type": "cover", "kicker": "your whole body", "title": "in 8 exercises.",
    "sorry": "screenshot this.", "pose": "cover-arms-crossed"}]}, "ryo-a.jpg")
ryo = trim(cutout_white(os.path.join(B, "earnie-v3", "cover-arms-crossed.png")))
im = Image.new("RGB", (W, H), (255, 255, 255))
r = ryo.resize((int(ryo.width * 1000 / ryo.height), 1000)); im.paste(r, ((W - r.width) // 2, H - r.height + 60), r)
caps_block(im, [("YOUR WHOLE BODY", False), ("IN 8 EXERCISES", True)], 60, W - 100, 190, INK, INK, hl_bg=YEL)
im.save(os.path.join(OUT, "ryo-b.jpg"), quality=92)
im = Image.new("RGB", (W, H), (255, 255, 255))
r2 = ryo.resize((int(ryo.width * 880 / ryo.height), 880)); im.paste(r2, (-60, H - r2.height + 40), r2)
for k, (m, y) in enumerate([("chest", 470), ("quads", 860)]):
    an = tint_anatomy(os.path.join(B, "anatomy", f"{m}.png"), YEL, (255, 255, 255)); an.thumbnail((430, 380))
    im.paste(an, (W - an.width - 40, y), an)
caps_block(im, [("WHOLE BODY.", False), ("8 EXERCISES.", True)], 60, W - 100, 200, INK, INK, hl_bg=YEL)
im.save(os.path.join(OUT, "ryo-c.jpg"), quality=92)

# ---------------- @ezyxbt: "every set, i have a number to beat."
render_current(("native_render.py", "native.json"), {"account": "@ezyxbt", "slides": [{"type": "cover", "photo": {"file": "f09.jpg", "focus": [0.5, 0.4]},
    "hook": "every set, i have a number to beat.", "sub": "", "hook_y": 0.12, "hook_size": 70}]}, "ezyxbt-a.jpg")
W2, H2 = 1080, 1920
def photo(fn, w, h, fy=0.45):
    p = Image.open(os.path.join(ROOT, "01-app", "founder-photos", fn)).convert("RGB")
    return ImageOps.fit(p, (w, h), centering=(0.5, fy))
im = Image.new("RGB", (W2, H2), (0, 0, 0)); im.paste(photo("f09.jpg", W2, 1180, 0.35), (0, H2 - 1180))
caps_block(im, [("EVERY SET,", False), ("I HAVE A", False), ("NUMBER TO BEAT.", False)], 150, W2 - 100, 200, (255, 255, 255), (255, 255, 255))
im.save(os.path.join(OUT, "ezyxbt-b.jpg"), quality=92)
im = Image.new("RGB", (W2, H2), (0, 0, 0)); im.paste(photo("f06.jpg", W2, 880), (0, 0)); im.paste(photo("f18-clean.jpg", W2, 880, 0.5), (0, H2 - 880))
d = ImageDraw.Draw(im); d.rectangle([0, 860, W2, 1060], fill=(0, 0, 0))
caps_block(im, [("EVERY SET HAS A NUMBER TO BEAT.", False)], 905, W2 - 80, 120, (255, 255, 255), (255, 255, 255))
im.save(os.path.join(OUT, "ezyxbt-c.jpg"), quality=92)

# ---------------- sheet
f = ImageFont.truetype(INB, 30); tiles = []
for acc in ["earndapp", "ryo", "ezyxbt"]:
    row = []
    for k, lab in zip("abc", ["a · current", "b · huge caps + big figure", "c · muscle map / split"]):
        t = Image.open(os.path.join(OUT, f"{acc}-{k}.jpg")).convert("RGB"); t = t.resize((360, int(360 * t.height / t.width))); row.append((t, lab))
    tiles.append((acc, row))
rh = [max(t.height for t, _ in row) + 50 for _, row in tiles]
sheet = Image.new("RGB", (3 * 380 + 20, sum(rh) + 20), "#111"); dd = ImageDraw.Draw(sheet); y = 10
for (acc, row), h in zip(tiles, rh):
    for i, (t, lab) in enumerate(row):
        dd.text((20 + i * 380, y), f"{acc} {lab}", font=ImageFont.truetype(INS, 22), fill=TXT); sheet.paste(t, (20 + i * 380, y + 34))
    y += h
sheet.save(os.path.join(OUT, "sheet.jpg"), quality=88); print("ok")
