#!/usr/bin/env python3
""""2x8 chest press, 1 year" reel (IG, rebuilt Ryo account). Two cuts from the same stills/clips:
  python3 build.py full    -> full.mp4   (6 Kling clips)
  python3 build.py hybrid  -> hybrid.mp4 (3 Kling clips, the rest stills with slow zoom)
Text, cards, counters, magnifier, real app screen and end card are drawn here (never generated)."""
import sys, subprocess, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

D = os.path.dirname(os.path.abspath(__file__)); HF = f"{D}/hf"
W, H, FPS = 1080, 1920, 30
BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
Y = (255, 214, 10); RED = (255, 72, 72); WHITE = (255, 255, 255); GREEN = (60, 220, 110)
APP = "/home/user/Slideshow-Engine/01-app/assets"
cut = sys.argv[1] if len(sys.argv) > 1 else "full"

def font(p, s): return ImageFont.truetype(p, s)

def fit(im):
    im = im.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))

STILL = {}
def still(n):
    if n not in STILL: STILL[n] = fit(Image.open(f"{HF}/s{n}.png"))
    return STILL[n]

def zoom(im, k, cx=0.5, cy=0.5):
    if k <= 1.0001: return im.copy()
    w, h = W / k, H / k; x = (W - w) * cx; y = (H - h) * cy
    return im.crop((x, y, x + w, y + h)).resize((W, H), Image.BILINEAR)

CLIP = {}
def clip_frames(n):
    if n in CLIP: return CLIP[n]
    p = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"{HF}/k{n}.mp4", "-vf",
                        f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3); CLIP[n] = a; return a

def clip_at(n, t, speed=1.0, start=0.0):
    a = clip_frames(n); i = min(len(a) - 1, int((start + t * speed) * FPS))
    return Image.fromarray(a[i])

# ---------- overlays ----------
def ctext(d, txt, y, size, fill, stroke=8, f=BLACK):
    fo = font(f, size); w = d.textlength(txt, font=fo)
    d.text(((W - w) / 2, y), txt, font=fo, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))

def pop(t, t0, dur=0.18):  # scale-in factor for captions
    x = (t - t0) / dur
    if x >= 1: return 1.0
    if x <= 0: return 0.0
    return 1.0 + 0.25 * math.sin(x * math.pi) * (1 - x) + (x - 1) * 0  # quick overshoot

def caption(img, t, t0, lines):
    """lines: [(text, colour, size)] stacked from y=170. Pops in at t0."""
    k = pop(t, t0)
    if k == 0: return img
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(layer); y = 170
    for txt, col, size in lines:
        ctext(d, txt, y, size, col); y += int(size * 1.08)
    img.paste(layer, (0, 0), layer); return img

def week_card(img, top, big, frac=None):
    d = ImageDraw.Draw(img, "RGBA")
    d.rounded_rectangle((56, 1500, 486, 1660), 22, fill=(18, 19, 22, 225))
    d.text((84, 1516), top, font=font(BOLD, 30), fill=(160, 160, 165))
    d.text((84, 1556), big, font=font(BLACK, 64), fill=WHITE)
    if frac is not None:
        d.rounded_rectangle((84, 1636, 458, 1644), 4, fill=(60, 62, 66))
        d.rounded_rectangle((84, 1636, 84 + int(374 * max(0.02, frac)), 1644), 4, fill=Y)
    return img

def weekdays(img, lit=(0, 3), y=470):
    d = ImageDraw.Draw(img, "RGBA"); s = 74; gap = 12; x0 = (W - (7 * s + 6 * gap)) // 2
    for i, ch in enumerate("MTWTFSS"):
        x = x0 + i * (s + gap); on = i in lit
        d.rounded_rectangle((x, y, x + s, y + s), 14, fill=Y if on else (255, 255, 255, 215))
        fo = font(BLACK, 40); w = d.textlength(ch, font=fo)
        d.text((x + (s - w) / 2, y + 12), ch, font=fo, fill=(0, 0, 0))
    return img

def mark(img, cx, cy, ok, k=1.0):
    d = ImageDraw.Draw(img, "RGBA"); r = int(78 * k); col = GREEN if ok else RED
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col + (235,), outline=WHITE, width=8)
    if ok: d.line([(cx - r * .45, cy), (cx - r * .1, cy + r * .38), (cx + r * .48, cy - r * .35)], fill=WHITE, width=int(16 * k), joint="curve")
    else:
        q = r * .42; d.line([(cx - q, cy - q), (cx + q, cy + q)], fill=WHITE, width=int(16 * k)); d.line([(cx - q, cy + q), (cx + q, cy - q)], fill=WHITE, width=int(16 * k))
    return img

def rep_ring(img, n, total=8, cx=W // 2, cy=1240):
    d = ImageDraw.Draw(img, "RGBA"); R = 150
    for i in range(total):
        a = -math.pi / 2 + 2 * math.pi * i / total; x, y = cx + R * math.cos(a), cy + R * math.sin(a); r = 16
        d.ellipse((x - r, y - r, x + r, y + r), fill=Y if i < n else (255, 255, 255, 120))
    fo = font(BLACK, 170); s = str(n); w = d.textlength(s, font=fo)
    d.text((cx - w / 2, cy - 110), s, font=fo, fill=Y, stroke_width=8, stroke_fill=(0, 0, 0))
    return img

def magnifier(img, xray, cx, cy, r, src_cx, src_cy, zoomk=1.7):
    box = int(r * 2 / zoomk); sx, sy = int(src_cx - box / 2), int(src_cy - box / 2)
    part = xray.crop((sx, sy, sx + box, sy + box)).resize((2 * r, 2 * r), Image.BICUBIC)
    m = Image.new("L", (2 * r, 2 * r), 0); ImageDraw.Draw(m).ellipse((0, 0, 2 * r, 2 * r), fill=255)
    img.paste(part, (cx - r, cy - r), m); d = ImageDraw.Draw(img)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=(212, 175, 55), width=18)
    a = math.pi / 4; x1, y1 = cx + r * math.cos(a), cy + r * math.sin(a)
    d.line([(x1 + 10, y1 + 10), (x1 + 150, y1 + 150)], fill=(40, 30, 20), width=40)
    return img

def phone(img, scr, cx, cy, h):
    s = Image.open(scr).convert("RGB"); w = int(h * s.width / s.height)
    s = s.resize((w, h), Image.LANCZOS); pad = 18
    fr = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); fd = ImageDraw.Draw(fr)
    fd.rounded_rectangle((0, 0, w + 2 * pad - 1, h + 2 * pad - 1), 70, fill=(12, 12, 14), outline=(42, 45, 48), width=4)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 54, fill=255)
    fr.paste(s, (pad, pad), m)
    sh = Image.new("RGBA", (fr.width + 80, fr.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((40, 50, fr.width + 40, fr.height + 50), 70, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(22))
    img.paste(sh, (int(cx - sh.width / 2), int(cy - sh.height / 2)), sh)
    img.paste(fr, (int(cx - fr.width / 2), int(cy - fr.height / 2)), fr); return img

def end_card(t, t0):
    img = Image.new("RGB", (W, H), (11, 12, 13)); d = ImageDraw.Draw(img)
    pfp = Image.open(f"{HF}/s12.png").convert("RGB").resize((300, 300), Image.LANCZOS)
    m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).ellipse((0, 0, 299, 299), fill=255)
    img.paste(pfp, ((W - 300) // 2, 300), m)
    ctext(d, "Every set has a", 700, 82, WHITE, 0, BLACK); ctext(d, "number to beat.", 800, 82, Y, 0, BLACK)
    ctext(d, "Get the EARND app", 960, 52, (200, 200, 205), 0, BOLD)
    card = Image.open(f"{APP}/app-store-card-dark.png").convert("RGBA"); cw = 900; card = card.resize((cw, int(card.height * cw / card.width)), Image.LANCZOS)
    img.paste(card, ((W - cw) // 2, 1110), card)
    ctext(d, "Search EARND Hypertrophy", 1110 + card.height + 50, 46, (160, 160, 165), 0, BOLD)
    a = min(1, (t - t0) / 0.35)
    return img if a >= 1 else Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), img, a)

# ---------- timeline ----------
X_CX, X_CY = 0.655 * W, 0.534 * H  # chest in s03/s04 after fit (both 1530x2720 -> same crop)
full = cut == "full"

def frame(t):
    if t < 2.6:   # cover
        img = clip_at(1, t, start=0.3)
        caption(img, t, 0.0, [("2X8", WHITE, 170), ("CHEST PRESS", Y, 104)])
        weekdays(img); week_card(img, "WEEK 1 / 52", "60 kg × 6", 1 / 52)
    elif t < 5.0:  # mistake
        u = t - 2.6
        img = clip_at(2, u, start=0.2) if full else zoom(still("01"), 1 + 0.03 * u)
        caption(img, t, 2.6, [("1 MISTAKE.", RED, 140)])
        if t > 3.7: caption(img, t, 3.7, [("", WHITE, 140), ("SAME PIN. FOR MONTHS.", WHITE, 74)])
        week_card(img, "WEEK 14 / 52", "60 kg × 6", 14 / 52)
    elif t < 6.8:  # stack
        u = t - 5.0; img = zoom(still("02"), 1.02 + 0.05 * u, 0.6, 0.55)
        caption(img, t, 5.0, [("SAME WEIGHT.", WHITE, 120)])
    elif t < 8.6:  # half reps
        u = t - 6.8; img = zoom(still("05"), 1.02 + 0.03 * u)
        caption(img, t, 6.8, [("HALF REPS.", RED, 130)]); mark(img, int(0.78 * W), int(0.62 * H), False, min(1, u / 0.2))
    elif t < 11.6:  # full range + magnifier xray
        u = t - 8.6; img = zoom(still("03"), 1.0 + 0.02 * u)
        caption(img, t, 8.6, [("FULL RANGE.", GREEN, 130)])
        if u > 0.3: mark(img, int(0.8 * W), int(0.34 * H), True, min(1, (u - .3) / 0.2))
        if u > 1.0:
            r = int(185 * min(1, (u - 1.0) / 0.3) + 1)
            magnifier(img, still("04"), int(0.40 * W), int(0.575 * H), max(r, 20), X_CX, X_CY)
            if u > 1.5: caption(img, t, 10.1, [("", WHITE, 130), ("CHEST ON FIRE.", Y, 92)])
    elif t < 14.4:  # rep count to 8
        u = t - 11.6; img = zoom(still("04"), 1.0 + 0.04 * u, 0.62, 0.5)
        n = min(8, 1 + int(u / 0.3)); rep_ring(img, n, cx=int(0.27 * W), cy=int(0.62 * H))
        if n >= 8: caption(img, t, 11.6 + 7 * 0.3, [("8 AND 8.", Y, 150)])
        week_card(img, "WEEK 15 / 52", "60 kg × 8", 15 / 52)
    elif t < 17.6:  # pin moves
        u = t - 14.4; img = clip_at(3, u, start=0.0, speed=1.4)
        caption(img, t, 14.6, [("+2.5 KG.", Y, 160)])
        week_card(img, "WEEK 15 / 52", "62.5 kg × 6", 15 / 52)
    elif t < 20.6:  # phone, real EARNED screen
        u = t - 17.6; img = zoom(still("07"), 1.0 + 0.02 * u)
        phone(img, f"{APP}/stills-2026-12-29/05-earned.png", 0.37 * W, 0.53 * H, int(0.44 * H))
        caption(img, t, 17.8, [("EARNED.", Y, 150)])
    elif t < 23.2:  # week 12 -> 26
        u = t - 20.6; img = clip_at(4, u, start=0.3) if full else zoom(still("08"), 1 + 0.03 * u)
        caption(img, t, 20.6, [("WEEK 26.", WHITE, 150)]); week_card(img, "WEEK 26 / 52", "72.5 kg × 7", 26 / 52)
    elif t < 25.2:  # week 40
        u = t - 23.2; img = zoom(still("09"), 1 + 0.03 * u)
        caption(img, t, 23.2, [("WEEK 40.", WHITE, 150)]); week_card(img, "WEEK 40 / 52", "80 kg × 8", 40 / 52)
    elif t < 28.4:  # last one
        u = t - 25.2; img = clip_at(5, u, start=0.4)
        caption(img, t, 25.2, [("1 WEEK LEFT.", WHITE, 130)])
        if u > 1.4: caption(img, t, 26.6, [("", WHITE, 130), ("LAST REP.", Y, 110)])
        week_card(img, "WEEK 52 / 52", "87.5 kg × 8", 1.0)
    elif t < 30.8:  # sessions
        u = t - 28.4; img = clip_at(6, u, start=0.5) if full else zoom(still("11"), 1 + 0.03 * u)
        caption(img, t, 28.4, [("104 SESSIONS.", Y, 130)])
        if u > 0.9: caption(img, t, 29.3, [("", WHITE, 130), ("+27.5 KG ON THE STACK.", WHITE, 70)])
    else:
        img = end_card(t, 30.8)
    return img

DUR = 34.0
if len(sys.argv) > 2:
    ts=[float(x) for x in sys.argv[2].split(",")]
    ims=[frame(x).convert("RGB").resize((270,480)) for x in ts]
    sh=Image.new("RGB",(270*len(ims),480));[sh.paste(m,(i*270,0)) for i,m in enumerate(ims)]
    sh.save(f"{D}/{cut}_stills.jpg",quality=85); sys.exit()
out = f"{D}/{cut}_silent.mp4"
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
for i in range(int(DUR * FPS)):
    p.stdin.write(frame(i / FPS).convert("RGB").tobytes())
p.stdin.close(); p.wait(); print(out)
