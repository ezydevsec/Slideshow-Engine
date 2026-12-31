#!/usr/bin/env python3
"""Dumbbell curl reel (rung 1: opens on the result, week 52 last rep, then flashback to week 1) (same fast-cut engine as the chest press reel).
Fast-cut version (founder 29 Dec: "sped up… quick cuts… good sound effects… basically like the videos attached").
Next_Gen references: 43–65 cuts in 31–34 s (one shot every ~0.5–0.8 s), one short caps line per beat, live rep counter,
X-ray / face / poster close-ups, total card, "same room" ghost, question at the end. Founder adds the music; we bake SFX only.
  python3 build2.py full|hybrid [t1,t2,...]   (times -> stills sheet instead of a render)"""
import sys, os, math, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "/home/user/Slideshow-Engine/.claude/skills/slideshow-engine/scripts")

D = os.path.dirname(os.path.abspath(__file__)); HF = f"{D}/hf"
W, H, FPS = 1080, 1920, 30
BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"; BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
Y = (255, 214, 10); R = (255, 70, 70); Wt = (255, 255, 255); C = (110, 220, 255); G = (60, 220, 110)
APP = "/home/user/Slideshow-Engine/01-app/assets"
cut = sys.argv[1] if len(sys.argv) > 1 else "full"; full = cut == "full"
F = lambda p, s: ImageFont.truetype(p, s)

def fit(im):
    im = im.convert("RGB"); r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2; return im.crop((x, y, x + W, y + H))
_S = {}
def still(n):
    if n not in _S:
        _S[n] = fit(Image.open(f"{HF}/{n}.png"))
    return _S[n]
_C = {}
def clipf(n):
    if n not in _C:
        p = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", f"{HF}/k{n}.mp4", "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}",
                            "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        _C[n] = np.frombuffer(p, np.uint8).reshape(-1, H, W, 3)
    return _C[n]

def zoom(im, k, cx=0.5, cy=0.5):
    if k <= 1.0001: return im.copy()
    w, h = W / k, H / k; x = min(max(cx * W - w / 2, 0), W - w); y = min(max(cy * H - h / 2, 0), H - h)
    return im.crop((x, y, x + w, y + h)).resize((W, H), Image.BILINEAR)

def earned_frame():
    im = still("L07").copy(); s = Image.open(f"{HF}/earned-crop.png").convert("RGB")
    w = int(0.62 * W); h = int(w * s.height / s.width); s = s.resize((w, h), Image.LANCZOS); pad = 18
    fr = Image.new("RGBA", (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0)); d = ImageDraw.Draw(fr)
    d.rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), 70, fill=(12, 12, 14), outline=(42, 45, 48), width=4)
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 54, fill=255); fr.paste(s, (pad, pad), m)
    im.paste(fr, (int(0.32 * W - fr.width / 2), int(0.46 * H - fr.height / 2)), fr); return im

def poster_title(im):   # our own words on the blank poster band (s13)
    d = ImageDraw.Draw(im); f1 = F(BLACK, 62); f2 = F(BOLD, 30)
    for txt, f, y, col in (("DUMBBELL CURLS", f1, 0.212, (20, 20, 22)), ("2 SETS · 2× A WEEK · 1 YEAR", f2, 0.262, (200, 30, 30))):
        w = d.textlength(txt, font=f); d.text(((W - w) / 2, y * H), txt, font=f, fill=col)
    return im

def ghost(base, g, a=0.38):
    return Image.blend(base, g, a)

# ---------- overlays ----------
def cap(img, lines, k=1.0):
    d = ImageDraw.Draw(img); y = 175
    for item in lines:
        txt, col = item[0], item[1]; size = int((item[2] if len(item) > 2 else 118) * k)
        f = F(BLACK, size); w = d.textlength(txt, font=f)
        d.text(((W - w) / 2, y), txt, font=f, fill=col, stroke_width=9, stroke_fill=(0, 0, 0)); y += int(size * 1.08)

def card(img, top, big):
    d = ImageDraw.Draw(img, "RGBA"); d.rounded_rectangle((56, 1510, 476, 1662), 22, fill=(18, 19, 22, 225))
    d.text((84, 1526), top, font=F(BOLD, 30), fill=(160, 160, 165)); d.text((84, 1564), big, font=F(BLACK, 62), fill=Wt)
    n = int(top.split()[1]) if top.startswith("WEEK") else 52
    d.rounded_rectangle((84, 1642, 448, 1650), 4, fill=(60, 62, 66)); d.rounded_rectangle((84, 1642, 84 + int(364 * n / 52), 1650), 4, fill=Y)

def total_card(img):
    im = img.filter(ImageFilter.GaussianBlur(6)); im = Image.blend(im, Image.new("RGB", (W, H), (120, 120, 125)), 0.45)
    d = ImageDraw.Draw(im); d.rounded_rectangle((70, 70, W - 70, H - 70), 30, outline=Wt, width=6)
    for txt, f, y, col in (("DUMBBELL CURL", F(BLACK, 106), 220, Wt), ("TOTAL", F(BOLD, 44), 1390, (230, 230, 235)),
                           ("+5 KG", F(BLACK, 150), 1450, Y), ("10 → 15 kg a hand · 104 sessions", F(BOLD, 44), 1630, Wt)):
        w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=col, stroke_width=6 if f.size > 60 else 0, stroke_fill=(0, 0, 0))
    return im

def end_card():
    img = Image.new("RGB", (W, H), (11, 12, 13)); d = ImageDraw.Draw(img)
    pfp = Image.open(f"{HF}/pfp.png").convert("RGB").resize((300, 300), Image.LANCZOS)
    m = Image.new("L", (300, 300), 0); ImageDraw.Draw(m).ellipse((0, 0, 299, 299), fill=255); img.paste(pfp, ((W - 300) // 2, 300), m)
    for txt, f, y, col in (("Every set has a", F(BLACK, 82), 700, Wt), ("number to beat.", F(BLACK, 82), 800, Y), ("Get the EARND app", F(BOLD, 52), 960, (200, 200, 205))):
        w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=col)
    c = Image.open(f"{APP}/app-store-card-dark.png").convert("RGBA"); c = c.resize((900, int(c.height * 900 / c.width)), Image.LANCZOS)
    img.paste(c, (90, 1110), c); f = F(BOLD, 46); t = "Search EARND Hypertrophy"; d.text(((W - d.textlength(t, font=f)) / 2, 1110 + c.height + 50), t, font=f, fill=(160, 160, 165))
    return img

# ---------- shot list ----------
# (dur, src, caption lines, card, fx)   src: ("c", clip, start, speed, z, cx, cy) | ("s", still, z0, z1, cx, cy) | ("x", name)
FACE = (0.5, 0.40); POSTER9 = (0.85, 0.36); POSTER10 = (0.86, 0.34)
def C_(n, st, sp=1.3, z=1.0, cx=0.5, cy=0.5, alt=None):
    alt = alt or {1: "L02", 2: "L04", 3: "L06", 4: "L08", 5: "L10", 6: "L11"}[n]   # hybrid = stills only
    return ("c", n, st, sp, z, cx, cy) if full else ("s", alt, z * 1.0, z * 1.08, cx, cy)
K = "kg ×"
SH = [
 (0.9, C_(5, 0.2, 1.0), [("WEEK 52.", Y, 150), ("LAST REP.", R, 110)], ("WEEK 52 / 52", "15 kg × 8"), {"shake": 14, "sfx": "boom"}),
 (0.6, ("s", "L12", 1.05, 1.15, 0.5, 0.45), [("15 KG.", Y, 170)], ("WEEK 52 / 52", "15 kg × 8"), {"sfx": "heart"}),
 (0.6, C_(1, 0.3, 1.3), [("WEEK 1.", Wt, 150)], ("WEEK 1 / 52", "10 kg × 1"), {"sfx": "whoosh"}),

 (0.7, C_(1, 1.3, 1.3, 1.7, *FACE), [("2 HARD SETS", Wt, 118), ("DUMBBELL CURLS", Y, 92)], ("WEEK 1 / 52", "10 kg × 2"), {"sfx": "tick"}),
 (0.8, ("s", "L01", 1.08, 1.2, 0.5, 0.45), [("FOR 1 YEAR.", Wt, 130)], ("WEEK 1 / 52", "10 kg × 3"), {"sfx": "tick"}),
 (0.6, ("s", "L03", 1.0, 1.12, 0.5, 0.38), [("BICEPS BURN.", R, 104)], ("WEEK 1 / 52", "10 kg × 4"), {"sfx": "hit"}),
 (0.6, ("s", "L13", 1.0, 1.18, 0.5, 0.5), [("BICEPS BURN.", R, 104)], None, {"sfx": "crunch"}),
 (0.6, ("s", "L12", 1.0, 1.1, 0.5, 0.45), [("ARMS SHAKE.", R)], ("WEEK 1 / 52", "10 kg × 5"), {"shake": 14, "sfx": "tick"}),
 (0.7, C_(1, 3.0, 1.2, 1.2, 0.5, 0.45), [("6.", Y, 190)], ("WEEK 1 / 52", "10 kg × 6"), {"sfx": "hit"}),
 (0.7, C_(2, 0.5, 1.2), [("NO LEANING BACK.", R, 104)], None, {"sfx": "thud"}),
 (0.6, C_(2, 1.4, 1.2, 1.5, *FACE), [("NO SWINGING.", R, 116)], None, {"sfx": "thud"}),
 (0.7, ("s", "L05", 1.45, 1.55, 0.5, 0.8), [("THE RULE:", Y, 130)], None, {"sfx": "whoosh"}),
 (0.8, ("s", "L02", 1.0, 1.07, 0.5, 0.45), [("BOTH SETS HIT 8.", Wt, 104)], None, {"sfx": "pop"}),
 (0.7, ("s", "L05", 1.6, 1.7, 0.55, 0.8), [("THEN WEIGHT UP.", Y, 108)], None, {"sfx": "clank"}),
 (0.8, ("x", "poster"), [("52 WEEKS.", Wt, 130)], None, {"sfx": "pop"}),
 (0.7, ("s", "S14", 1.0, 1.08, 0.5, 0.5), [("WEEK 2.", R, 130), ("EVERYTHING HURTS.", R, 76)], None, {"sfx": "thud"}),
 (0.6, C_(1, 0.0, 1.6), [("7.", Y, 190)], ("WEEK 3 / 52", "10 kg × 7"), {"sfx": "tick"}),
 (0.6, ("s", "L12", 1.0, 1.08, 0.5, 0.45), [("8.", Y, 190)], ("WEEK 3 / 52", "10 kg × 8"), {"shake": 12, "sfx": "hit"}),
 (0.7, ("s", "L03", 1.35, 1.45, 0.5, 0.33), [("8 AND 8.", Y, 140)], ("WEEK 3 / 52", "10 kg × 8"), {"sfx": "ding"}),
 (0.9, ("s", "L05", 1.45, 1.55, 0.5, 0.8), [("BIGGER PAIR.", Wt, 120)], ("WEEK 4 / 52", "11 kg × 5"), {"sfx": "clank"}),
 (0.6, C_(3, 1.0, 1.4), [("WEIGHT UP.", Y, 140)], ("WEEK 4 / 52", "11 kg × 5"), {"sfx": "hit"}),
 (1.0, ("x", "earned"), [("EARNED.", Y, 140)], None, {"sfx": "ding"}),
 (0.6, C_(1, 2.0, 1.3, 1.6, *FACE), [("BACK TO 5.", Wt, 120)], ("WEEK 4 / 52", "11 kg × 5"), {"sfx": "pop"}),
 (0.7, C_(4, 0.3, 1.4), [("WEEK 12.", Wt, 140)], ("WEEK 12 / 52", "12 kg × 6"), {"sfx": "whoosh"}),
 (0.6, C_(4, 2.0, 1.4, 1.6, *FACE), [("STILL 2 SETS.", Wt, 112)], ("WEEK 12 / 52", "12 kg × 7"), {"sfx": "tick"}),
 (0.7, ("s", "L09", 1.0, 1.07, 0.5, 0.5), [("WEEK 26.", Wt, 140)], ("WEEK 26 / 52", "13 kg × 7"), {"sfx": "whoosh"}),
 (0.6, ("s", "L09", 2.0, 2.12, *POSTER9), [("HALF WAY.", Y, 130)], None, {"sfx": "pop"}),
 (0.6, ("s", "L09", 1.6, 1.7, *FACE), [("NO SKIPS.", Wt, 130)], ("WEEK 26 / 52", "13 kg × 8"), {"sfx": "tick"}),
 (0.7, ("s", "L10", 1.0, 1.07, 0.5, 0.5), [("WEEK 40.", Wt, 140)], ("WEEK 40 / 52", "14 kg × 8"), {"sfx": "whoosh"}),
 (0.6, ("s", "L13", 1.15, 1.3, 0.5, 0.5), [("STRONGER.", Y, 130)], None, {"sfx": "crunch"}),
 (0.6, ("s", "L10", 1.6, 1.7, *FACE), [("DON'T STOP.", Wt, 120)], ("WEEK 40 / 52", "14 kg × 8"), {"sfx": "pop", "riser": 1.6}),
 (0.8, C_(5, 0.0, 1.2), [("WEEK 52.", Y, 150)], ("WEEK 52 / 52", "15 kg × 6"), {"sfx": "boom"}),
 (0.6, C_(5, 1.2, 1.0, 1.6, *FACE), [("LAST SET.", R, 130)], ("WEEK 52 / 52", "15 kg × 7"), {"sfx": "tick"}),
 (0.7, ("s", "L12", 1.05, 1.15, 0.5, 0.45), [("ONE MORE.", R, 130)], ("WEEK 52 / 52", "15 kg × 7"), {"shake": 16, "sfx": "heart"}),
 (0.9, C_(5, 0.4, 0.8, 1.1, 0.5, 0.45), [("8.", Y, 210)], ("WEEK 52 / 52", "15 kg × 8"), {"sfx": "boom"}),
 (0.8, ("s", "L10", 2.0, 2.12, *POSTER10), [("104 SESSIONS.", Y, 120)], None, {"sfx": "pop"}),
 (1.1, ("x", "total"), [], None, {"sfx": "ding"}),
 (1.1, ("x", "ghost"), [("SAME ROOM.", Y, 130)], None, {"sfx": "whoosh"}),
 (1.3, C_(6, 0.8, 1.0), [("WHAT'S YOUR", Wt, 118), ("NUMBER?", Y, 150)], None, {"sfx": "pop"}),
 (2.3, ("x", "end"), [], None, {"sfx": "ding"}),
]
T0 = np.cumsum([0] + [s[0] for s in SH]); DUR = float(T0[-1])

_X = {}
def xsrc(name):
    if name not in _X:
        if name == "earned": _X[name] = earned_frame()
        elif name == "poster": _X[name] = poster_title(still("P13").copy())
        elif name == "total": _X[name] = total_card(still("L11") if not full else Image.fromarray(clipf(6)[30]))
        elif name == "ghost":
            base = still("L11") if not full else Image.fromarray(clipf(6)[45]); _X[name] = ghost(base, still("L01"), 0.33)
        elif name == "end": _X[name] = end_card()
    return _X[name]

def frame(t):
    i = int(np.searchsorted(T0, t, side="right") - 1); i = min(i, len(SH) - 1)
    dur, src, lines, cd, fx = SH[i]; u = t - T0[i]; p = u / dur
    if src[0] == "c":
        _, n, st, sp, z, cx, cy = src; a = clipf(n); im = Image.fromarray(a[min(len(a) - 1, int((st + u * sp) * FPS))]); im = zoom(im, z * (1 + 0.04 * p), cx, cy)
    elif src[0] == "s":
        _, n, z0, z1, cx, cy = src; im = zoom(still(n), z0 + (z1 - z0) * p, cx, cy)
    else:
        im = xsrc(src[1]).copy()
        if src[1] in ("earned", "poster", "ghost"): im = zoom(im, 1 + 0.05 * p)
    if fx.get("shake") and u < 0.35:
        a = fx["shake"] * (1 - u / 0.35); dx, dy = int(a * math.sin(u * 90)), int(a * math.cos(u * 70)); im = im.transform(im.size, Image.AFFINE, (1, 0, dx, 0, 1, dy))
    if u < 0.06 and i > 0: im = Image.blend(im, Image.new("RGB", (W, H), Wt), 0.18)   # tiny flash on the cut
    if lines: cap(im, lines, 1.12 if u < 0.07 else 1.0)
    if cd: card(im, *cd)
    return im

def sfx_track():
    sys.path.insert(0, "/home/user/Slideshow-Engine/.claude/skills/slideshow-engine/scripts")
    import sound_mix as sm
    SR = sm.SR; n = int(DUR * SR); mix = np.zeros(n)
    def pop(d=0.12):
        k = int(SR * d); tt = np.arange(k) / SR; f = 900 + 700 * np.exp(-tt / 0.02)
        return np.sin(2 * np.pi * np.cumsum(f) / SR) * sm.env(k, 0.001, 0.03)
    def crunch(d=0.35):
        k = int(SR * d); s = np.random.randn(k) * sm.env(k, 0.002, 0.08); s = np.convolve(s, np.ones(6) / 6, "same")
        return s + 0.5 * sm.boom(0.3)[:k] if len(sm.boom(0.3)) >= k else s
    def heart(d=0.6):
        b = sm.boom(0.25); s = np.zeros(int(SR * d)); s[:len(b)] += b; j = int(0.22 * SR); s[j:j + len(b)] += 0.7 * b[: len(s) - j]; return s
    def hit(): b = sm.boom(0.6); c = sm.clank(0.45); s = np.zeros(max(len(b), len(c))); s[:len(b)] += b; s[:len(c)] += 0.6 * c; return s
    G = dict(sm.GEN); G.update(pop=pop, crunch=crunch, heart=heart, hit=hit)
    lv = {"tick": -10, "pop": -9, "hit": -4, "boom": -3, "whoosh": -11, "thud": -7, "clank": -6, "ding": -7, "crunch": -8, "heart": -5}
    def add(s, t, dbv):
        s = s / (np.abs(s).max() + 1e-9) * sm.db(dbv); i = int(t * SR); j = min(n, i + len(s))
        if i < n: mix[i:j] += s[: j - i]
    np.random.seed(3)
    for k, (dur, src, lines, cd, fx) in enumerate(SH):
        t = float(T0[k])
        if k > 0: add(sm.whoosh(0.22), max(0, t - 0.05), -20)       # soft swish on every cut
        if fx.get("sfx"): add(G[fx["sfx"]](), t, lv[fx["sfx"]])
        if fx.get("riser"): add(sm.riser(fx["riser"]), t + dur - 0.1, -12)
    mix = np.tanh(mix * 1.2) / np.tanh(1.2); mix *= sm.db(-1) / (np.abs(mix).max() + 1e-9)
    wav = f"{D}/audio/sfx-fast-{cut}.wav"; os.makedirs(os.path.dirname(wav), exist_ok=True)
    st = np.stack([mix, mix], 1).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", wav], input=st.tobytes(), check=True)
    return wav

if len(sys.argv) > 2:
    ts = [float(x) for x in sys.argv[2].split(",")]; ims = [frame(x).resize((216, 384)) for x in ts]
    sh = Image.new("RGB", (216 * min(10, len(ims)), 384 * math.ceil(len(ims) / 10)))
    for k, m in enumerate(ims): sh.paste(m, ((k % 10) * 216, (k // 10) * 384))
    sh.save(f"{D}/fast_{cut}_stills.jpg", quality=85); print(DUR); sys.exit()

silent = f"{D}/fast_{cut}_silent.mp4"
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                      "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", silent], stdin=subprocess.PIPE)
for k in range(int(DUR * FPS)): p.stdin.write(frame(k / FPS).convert("RGB").tobytes())
p.stdin.close(); p.wait()
wav = sfx_track(); out = f"{D}/fast-{cut}.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", silent, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
os.remove(silent); print(out, round(DUR, 1))
