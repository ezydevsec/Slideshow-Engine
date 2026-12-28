#!/usr/bin/env python3
"""Cleaner version: @earndapp X-ray study duel, leg extension vs leg press (Kinoshita, Maeo et al. 2026).
One consistent figure (Nano Banana 3, 2k): hf2/ext.png, hf2/ext_glow.png, hf2/press.png, hf2/press_glow.png.
No AI motion: zoom/pan, glow fade, numbers, captions drawn here. Narration ElevenLabs (Marcus).
  python3 compose2.py [--stills t1,t2,...]
"""
import os, sys, subprocess, json
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, os.path.join(ROOT, ".claude/skills/slideshow-engine/scripts"))
from store_card import paste_card

W, H, FPS = 1080, 1920, 30
LIME = (198, 255, 61); WHITE = (245, 244, 240); GREY = (138, 142, 146); DIM = (92, 97, 101); BG = (9, 13, 16)
OSW = os.path.join(ROOT, "01-app/brand/fonts/Oswald.ttf")
INTER_M = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"; INTER_SB = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
VO = os.path.join(HERE, "voice/vo.mp3"); V0 = 0.2
MUSIC = os.path.join(ROOT, "04-sets/2026-12-17-liftstudies-duel-leg-ext-drop-sets/audio/music.mp3")
OUT = os.path.join(HERE, "ext-vs-press.mp4")
HOT = {"EXTENSION": None, "RECTUS": None, "FEMORIS,": None, "13%": None, "GLUTES,": None, "15%.": None, "BOTH.": None}
HOT_PHRASES = [("leg extension or", ["LEG", "EXTENSION"]), ("rectus femoris", ["RECTUS", "FEMORIS,"]), ("grew 13", ["13%"]),
               ("glutes", ["GLUTES,"]), ("15%", ["15%."]), ("do both", ["BOTH."])]
_fc = {}


def osw(size, wt="Bold"):
    k = (size, wt)
    if k not in _fc:
        f = ImageFont.truetype(OSW, size)
        try: f.set_variation_by_name(wt)
        except Exception:
            try: f.set_variation_by_name(wt.encode())
            except Exception: pass
        _fc[k] = f
    return _fc[k]


def inter(size, sb=False): return ImageFont.truetype(INTER_SB if sb else INTER_M, size)


def load(n): return Image.open(os.path.join(HERE, "hf2", n)).convert("RGB")
EXT, EXT_G, PRESS, PRESS_G = load("ext.png"), load("ext_glow.png"), load("press.png"), load("press_glow.png")


def lerp(a, b, p): return a + (b - a) * max(0.0, min(1.0, p))
def ease(p): p = max(0.0, min(1.0, p)); return p * p * (3 - 2 * p)


def view(im, w, h, z, cx, cy):
    s = max(w / im.width, h / im.height) * z
    r = im.resize((int(im.width * s), int(im.height * s)), Image.BICUBIC)
    x = int(min(max(cx * r.width - w / 2, 0), r.width - w)); y = int(min(max(cy * r.height - h / 2, 0), r.height - h))
    return r.crop((x, y, x + w, y + h))


def glow_mix(a, b, p): return a if p <= 0 else (b if p >= 1 else Image.blend(a, b, p))


def spaced(d, text, cx, y, f, fill, track=6):
    ws = [d.textlength(c, font=f) + track for c in text]; x = cx - (sum(ws) - track) / 2
    for c, w in zip(text, ws): d.text((x, y), c, font=f, fill=fill); x += w


def centred(d, text, y, f, fill, cx=W / 2): d.text((cx - d.textlength(text, font=f) / 2, y), text, font=f, fill=fill)


def caption(d, text, low):
    words = text.upper().split(); f = osw(84); sp = d.textlength(" ", font=f)
    hot = set(); [hot.update(ws) for k, ws in HOT_PHRASES if k in low]
    widths = [d.textlength(w, font=f) for w in words]; x = (W - sum(widths) - sp * (len(words) - 1)) / 2
    for w, ww in zip(words, widths):
        d.text((x + 3, 163), w, font=f, fill=(0, 0, 0)); d.text((x, 160), w, font=f, fill=LIME if w in hot else WHITE); x += ww + sp


def split(t, t0, t1, gl=0.0, gr=0.0):
    p = ease((t - t0) / (t1 - t0)); z = lerp(1.0, 1.05, p)
    img = Image.new("RGB", (W, H), BG)
    img.paste(view(glow_mix(EXT, EXT_G, gl), 540, 1300, 1.0 * z, 0.5, 0.5), (0, 330))
    img.paste(view(glow_mix(PRESS, PRESS_G, gr), 540, 1300, 1.0 * z, 0.56, 0.5), (540, 330))
    return img


_GRAD = None
def grad():
    global _GRAD
    if _GRAD is None:
        m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
        for y in range(H):
            a = 0
            if y < 330: a = int(235 * (1 - y / 330) ** 0.8)
            if y > 1330: a = int(235 * min(1, (y - 1330) / 260))
            dm.line([(0, y), (W, y)], fill=a)
        _GRAD = m
    return _GRAD


def full(base, glow, t, t0, t1, gp, z0, z1, c0, c1):
    p = ease((t - t0) / (t1 - t0))
    img = view(glow_mix(base, glow, gp), W, H, lerp(z0, z1, p), lerp(c0[0], c1[0], p), lerp(c0[1], c1[1], p))
    img.paste(Image.new("RGB", (W, H), BG), (0, 0), grad())
    return img


def count(v, t, t0, dur=0.9): return v * ease((t - t0) / dur)


def end_card():
    end = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(end)
    centred(d, "DO BOTH.", 170, osw(110), WHITE); centred(d, "BEAT LAST WEEK.", 300, osw(110), LIME)
    shot = Image.open(os.path.join(ROOT, "01-app/assets/demos/earned-frame5.png")).convert("RGB")
    shot = shot.crop((0, int(shot.height * 0.2), shot.width, int(shot.height * 0.62)))
    sw = 740; shot = shot.resize((sw, int(shot.height * sw / shot.width)), Image.LANCZOS)
    x0, y0 = (W - sw) // 2, 500
    m = Image.new("L", shot.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, sw - 1, shot.height - 1], 44, fill=255)
    end.paste(shot, (x0, y0), m); d.rounded_rectangle([x0 - 4, y0 - 4, x0 + sw + 3, y0 + shot.height + 3], 48, outline=(42, 45, 48), width=5)
    paste_card(end, 1500, "dark", 900)
    return end


CITE_TOP = "KINOSHITA, MAEO ET AL. 2026"
CITE = "Kinoshita, Maeo et al. 2026 · Med Sci Sports Exerc · 17 untrained adults · 12 weeks · one leg each · MRI"


def frame(t, caps, end, body):
    if t >= body: return end
    if t < 11.3:                                     # set-up: both machines, weeks, scan
        img = split(t, 0, 11.3); d = ImageDraw.Draw(img)
        spaced(d, "LEG EXTENSION", 270, 1330, inter(30, True), GREY); spaced(d, "LEG PRESS", 810, 1330, inter(30, True), GREY)
        if 5.1 <= t:
            k = min(12, 1 + int((t - 5.1) / 3.8 * 11)); f = osw(64)
            s1, s2 = f"WEEK {k}", " / 12"; w1 = d.textlength(s1, font=f); w2 = d.textlength(s2, font=f); x = (W - w1 - w2) / 2
            d.text((x, 1440), s1, font=f, fill=LIME); d.text((x + w1, 1440), s2, font=f, fill=DIM)
        if 9.3 <= t <= 11.1:
            y = int(420 + (t - 9.3) / 1.8 * 860)
            for g in range(-18, 19): d.line([(0, y + g), (W, y + g)], fill=tuple(int(BG[i] + (LIME[i] - BG[i]) * max(0, 1 - abs(g) / 18) ** 2 * 0.55) for i in range(3)))
            d.line([(0, y), (W, y)], fill=LIME, width=2)
            spaced(d, "MRI", W / 2, 1560, inter(28, True), LIME, 10)
    elif t < 15.95:                                  # whole quad: about the same
        img = split(t, 11.3, 15.95); d = ImageDraw.Draw(img)
        spaced(d, "LEG EXTENSION", 270, 1330, inter(30, True), GREY); spaced(d, "LEG PRESS", 810, 1330, inter(30, True), GREY)
        spaced(d, "WHOLE QUAD", W / 2, 1420, inter(30, True), WHITE, 8)
        if t >= 14.0: centred(d, f"+{count(7.1, t, 14.0):.1f}%", 1475, osw(140), WHITE, 270)
        if t >= 14.9: centred(d, f"+{count(4.9, t, 14.9):.1f}%", 1475, osw(140), WHITE, 810)
    elif t < 24.85:                                  # rectus femoris: the extension wins
        img = full(EXT, EXT_G, t, 15.95, 24.85, ease((t - 18.1) / 0.8), 1.0, 1.45, (0.5, 0.48), (0.45, 0.47)); d = ImageDraw.Draw(img)
        if t >= 18.4: spaced(d, "RECTUS FEMORIS", W / 2, 1500, inter(34, True), LIME, 8)
        if t >= 19.8:
            centred(d, f"+{count(13.2, t, 19.8):.1f}%", 1560, osw(190), LIME)
        if t >= 22.6:
            centred(d, f"LEG PRESS: +{count(1.1, t, 22.6, 0.6):.1f}%", 1815, inter(40, True), GREY)
    elif t < 30.4:                                   # glutes: only the press
        img = full(PRESS, PRESS_G, t, 24.85, 30.4, ease((t - 26.2) / 0.8), 1.0, 1.5, (0.52, 0.5), (0.5, 0.52)); d = ImageDraw.Draw(img)
        if t >= 26.4: spaced(d, "GLUTE MAX", W / 2, 1500, inter(34, True), LIME, 8)
        if t >= 27.3: centred(d, f"+{count(15.4, t, 27.3):.1f}%", 1560, osw(190), LIME)
        if t >= 28.6: centred(d, "LEG EXTENSION: NOT SIGNIFICANT", 1815, inter(40, True), GREY)
    else:                                            # do both
        img = split(t, 30.4, body, gl=ease((t - 30.6) / 0.8), gr=ease((t - 30.6) / 0.8)); d = ImageDraw.Draw(img)
        spaced(d, "LEG EXTENSION", 270, 1330, inter(30, True), LIME); spaced(d, "LEG PRESS", 810, 1330, inter(30, True), LIME)
        if t >= 32.3: centred(d, "DO BOTH.", 1430, osw(150), WHITE)
        if t >= 33.2: centred(d, "2 HARD SETS EACH · 4–8 REPS", 1640, inter(40, True), GREY)
    if t < body:
        spaced(d, CITE_TOP, W / 2, 80, inter(22, True), DIM, 5)
        for a, b, txt in caps:
            if a <= t < b: caption(d, txt, txt.lower())
        if t < 15.95 or t >= 30.4: centred(d, CITE, 1860, inter(21), DIM)
    return img


def main():
    vdur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VO], capture_output=True, text=True).stdout)
    body = V0 + vdur + 0.4; T = body + 3.2
    caps = json.load(open(os.path.join(HERE, "voice/words.json")))
    caps = [(a, b, txt.replace("13 %", "13%").replace("7 %", "7%")) for a, b, txt in caps]
    end = end_card()
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
        ims = [frame(t, caps, end, body).resize((360, 640)) for t in ts]
        s = Image.new("RGB", (360 * len(ims), 640)); [s.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]
        s.save(os.path.join(HERE, "stills.jpg")); print("stills"); return
    tmp = OUT + ".v.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", tmp], stdin=subprocess.PIPE)
    for k in range(int(T * FPS)): pr.stdin.write(frame(k / FPS, caps, end, body).tobytes())
    pr.stdin.close(); pr.wait()
    filt = (f"[1:a]adelay={int(V0*1000)}|{int(V0*1000)},apad[v];[2:a]volume=-15dB,afade=t=out:st={T-2:.2f}:d=2,apad[m];"
            f"[v][m]amix=inputs=2:normalize=0,atrim=0:{T:.3f},loudnorm=I=-15:TP=-1.5:LRA=11[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", VO, "-i", MUSIC, "-filter_complex", filt, "-map", "0:v", "-map", "[out]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", OUT], check=True)
    os.remove(tmp); print("DONE", OUT, round(T, 1))


if __name__ == "__main__":
    main()
