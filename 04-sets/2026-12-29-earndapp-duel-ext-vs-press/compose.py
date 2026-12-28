#!/usr/bin/env python3
"""@earndapp X-ray study duel: leg extension vs leg press (Kinoshita, Maeo et al. 2026).
Stills from Higgsfield (no AI motion; zoom/pan, labels, bars, captions drawn here), narration ElevenLabs (Marcus).
  python3 compose.py            -> ext-vs-press.mp4
  python3 compose.py --stills 3,13,21,27,33,39   -> stills.jpg
"""
import os, sys, subprocess, json
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "../.."))
sys.path.insert(0, os.path.join(ROOT, ".claude/skills/slideshow-engine/scripts"))
import duel_compose as dc
from drama_compose import words_for
from store_card import paste_card

W, H, FPS = 1080, 1920, 30
LIME = (198, 255, 61); GREY = (138, 142, 146); WHITE = (245, 244, 240); BG = (11, 12, 13)
dc.COL.update({"acc": LIME, "yellow": LIME, "white": WHITE, "grey": GREY})
osw = dc.osw
INTER = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"

VO = os.path.join(HERE, "voice/vo.mp3"); V0 = 0.2
MUSIC = os.path.join(ROOT, "04-sets/2026-12-17-liftstudies-duel-leg-ext-drop-sets/audio/music.mp3")
OUT = os.path.join(HERE, "ext-vs-press.mp4")
CITE = "Kinoshita, Maeo et al. 2026 · 17 untrained adults · 12 weeks · one leg each · MRI"
HL = {"leg extension": "acc", "rectus femoris": "acc", "13 %": "acc", "glutes": "acc", "15%": "acc", "do both": "acc",
      "about the same": "white", "one.": "white"}

ext = Image.open(os.path.join(HERE, "hf/ext.png")).convert("RGB")
press = Image.open(os.path.join(HERE, "hf/press3.png")).convert("RGB")
grey = lambda im: ImageOps.grayscale(im).convert("RGB")
ext_g, press_g = grey(ext), grey(press)


def fit_half(im, z=1.0, cx=0.5, cy=0.55):
    """scale a 768x1376 still to fill a 540x980 panel, zoom z around (cx, cy)"""
    pw, ph = 540, 980
    s = max(pw / im.width, ph / im.height) * z
    r = im.resize((int(im.width * s), int(im.height * s)), Image.BICUBIC)
    x = int(min(max(cx * r.width - pw / 2, 0), r.width - pw)); y = int(min(max(cy * r.height - ph / 2, 0), r.height - ph))
    return r.crop((x, y, x + pw, y + ph))


def fit_full(im, z=1.0, cx=0.5, cy=0.5):
    s = max(W / im.width, H / im.height) * z
    r = im.resize((int(im.width * s), int(im.height * s)), Image.BICUBIC)
    x = int(min(max(cx * r.width - W / 2, 0), r.width - W)); y = int(min(max(cy * r.height - H / 2, 0), r.height - H))
    return r.crop((x, y, x + W, y + H))


def lerp(a, b, p): return a + (b - a) * max(0.0, min(1.0, p))


def split(t, t0, t1, left, right, lz=(1.0, 1.06)):
    p = (t - t0) / (t1 - t0); z = lerp(*lz, p)
    img = Image.new("RGB", (W, H), BG)
    img.paste(fit_half(left, z, 0.56, 0.56), (0, 360)); img.paste(fit_half(right, z, 0.5, 0.58), (540, 360))
    d = ImageDraw.Draw(img); d.line([(540, 380), (540, 1320)], fill=(42, 45, 48), width=2)
    return img


def bars(d, t, t0, items, base=1700, h=250):
    """items: [(x, value, colour, label)], value None = no bar, label text instead"""
    mx = max(v for _, v, _, _ in items if v is not None)
    for i, (x, v, c, lab) in enumerate(items):
        ti = t0 + i * 0.5; p = max(0.0, min(1.0, (t - ti) / 0.9))
        if t < ti: continue
        f = osw(34, False); d.text((x - d.textlength(lab, font=f) / 2, base + 14), lab, font=f, fill=GREY)
        d.rectangle([x - 75, base - h, x + 75, base], outline=(42, 45, 48), width=2)
        if v is None:
            f2 = osw(40); s = "NOT SIGNIFICANT"; d.text((x - d.textlength(s, font=f2) / 2, base - h / 2 - 25), s, font=f2, fill=GREY); continue
        bh = int(h * v / mx * p); d.rectangle([x - 75, base - bh, x + 75, base], fill=dc.COL[c])
        dc.boxed(d, f"+{v * p:.1f}%", x, base - bh - 90, 56, c, filled=(c != "grey"))


def week(d, t, t0, t1, n=12):
    if not (t0 <= t <= t1 + 0.8): return
    k = min(n, 1 + int((t - t0) / (t1 - t0) * (n - 1)))
    f = osw(48); s = f"WEEK {k}"; tw = d.textlength(s, font=f)
    d.rectangle([(W - tw) / 2 - 20, 1400, (W + tw) / 2 + 20, 1466], outline=WHITE, width=3); d.text(((W - tw) / 2, 1400), s, font=f, fill=LIME)


def scan(d, t, t0, t1):
    if not (t0 <= t <= t1): return
    y = int(380 + (t - t0) / (t1 - t0) * 920)
    for g in range(16): d.line([(30, y + g), (W - 30, y + g)], fill=(int(40 + 158 * (1 - g / 16)), int(40 + 215 * (1 - g / 16)), int(40 + 21 * (1 - g / 16))), width=1)


def make_end():
    end = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(end)
    f = osw(92); s1, s2 = "DO BOTH.", "BEAT LAST WEEK."
    d.text(((W - d.textlength(s1, font=f)) / 2, 150), s1, font=f, fill=WHITE)
    d.text(((W - d.textlength(s2, font=f)) / 2, 262), s2, font=f, fill=LIME)
    shot = Image.open(os.path.join(ROOT, "01-app/assets/demos/earned-frame5.png")).convert("RGB")
    shot = shot.crop((0, int(shot.height * 0.2), shot.width, int(shot.height * 0.62)))
    sw = 760; shot = shot.resize((sw, int(shot.height * sw / shot.width)))
    x0, y0 = (W - sw) // 2, 470
    mask = Image.new("L", shot.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, sw - 1, shot.height - 1], 44, fill=255)
    end.paste(shot, (x0, y0), mask)
    d.rounded_rectangle([x0 - 4, y0 - 4, x0 + sw + 3, y0 + shot.height + 3], 48, outline=(42, 45, 48), width=5)
    paste_card(end, 1500, "dark", 900)
    return end


def shade(img, y0, y1, a=0.72):
    box = img.crop((0, y0, W, y1)); img.paste(Image.blend(box, Image.new("RGB", box.size, BG), a), (0, y0))


def frame(t, caps, end, body):
    if t >= body: return end
    if t < 11.3:
        img = split(t, 0, 11.3, ext_g, press_g); d = ImageDraw.Draw(img)
        dc.boxed(d, "LEG EXTENSION", 270, 300, 40, "white"); dc.boxed(d, "LEG PRESS", 810, 300, 40, "white")
        week(d, t, 5.1, 8.9); scan(d, t, 9.3, 11.1)
    elif t < 15.95:
        img = split(t, 11.3, 15.95, ext_g, press_g, (1.06, 1.1)); d = ImageDraw.Draw(img)
        dc.boxed(d, "LEG EXTENSION", 270, 300, 40, "white"); dc.boxed(d, "LEG PRESS", 810, 300, 40, "white")
        f = osw(40, False); s = "WHOLE QUAD"; d.text(((W - d.textlength(s, font=f)) / 2, 1360), s, font=f, fill=GREY)
        bars(d, t, 13.9, [(270, 7.1, "white", "LEG EXTENSION"), (810, 4.9, "white", "LEG PRESS")])
    elif t < 24.85:
        p = (t - 15.95) / 8.9
        img = fit_full(ext, lerp(1.0, 1.32, p), lerp(0.5, 0.62, p), lerp(0.46, 0.42, p)); shade(img, 0, 300); shade(img, 1380, 1920, 0.8); d = ImageDraw.Draw(img)
        if t >= 18.2: dc.boxed(d, "RECTUS FEMORIS", W / 2, 1290, 52, "acc")
        bars(d, t, 19.8, [(300, 13.2, "acc", "LEG EXTENSION"), (780, 1.1, "grey", "LEG PRESS")])
    elif t < 30.4:
        p = (t - 24.85) / 5.55
        img = fit_full(press, lerp(1.0, 1.25, p), lerp(0.5, 0.42, p), lerp(0.5, 0.6, p)); shade(img, 0, 300); shade(img, 1380, 1920, 0.8); d = ImageDraw.Draw(img)
        if t >= 26.3: dc.boxed(d, "GLUTE MAX", W / 2, 560, 52, "acc")
        bars(d, t, 27.2, [(300, None, "grey", "LEG EXTENSION"), (780, 15.4, "acc", "LEG PRESS")])
    else:
        img = split(t, 30.4, body, ext, press, (1.0, 1.08)); d = ImageDraw.Draw(img)
        dc.boxed(d, "LEG EXTENSION", 270, 300, 40, "acc"); dc.boxed(d, "LEG PRESS", 810, 300, 40, "acc")
        if t >= 32.3:
            f = osw(120); s = "DO BOTH."; d.text(((W - d.textlength(s, font=f)) / 2, 1440), s, font=f, fill=LIME)
        if t >= 33.2:
            f = osw(48, False); s = "2 HARD SETS EACH · 4–8 REPS"; d.text(((W - d.textlength(s, font=f)) / 2, 1620), s, font=f, fill=WHITE)
    for a, b, txt in caps:
        if a <= t < b: dc.caption(d, txt, HL)
    f = ImageFont.truetype(INTER, 24); d.text(((W - d.textlength(CITE, font=f)) / 2, 1850), CITE, font=f, fill=(110, 115, 120))
    return img


def main():
    vdur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", VO], capture_output=True, text=True).stdout)
    body = V0 + vdur + 0.4; T = body + 3.2
    cache = os.path.join(HERE, "voice/words.json")
    if os.path.exists(cache): caps = json.load(open(cache))
    else: caps = words_for(VO, V0); json.dump(caps, open(cache, "w"))
    caps = [(a, b, txt.replace("13 %", "13%").replace("7 %", "7%")) for a, b, txt in caps]
    end = make_end()
    if "--stills" in sys.argv:
        ts = [float(x) for x in sys.argv[sys.argv.index("--stills") + 1].split(",")]
        ims = [frame(t, caps, end, body).resize((360, 640)) for t in ts]
        s = Image.new("RGB", (360 * len(ims), 640)); [s.paste(im, (i * 360, 0)) for i, im in enumerate(ims)]
        s.save(os.path.join(HERE, "stills.jpg")); print("stills"); return
    tmp = OUT + ".v.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", tmp], stdin=subprocess.PIPE)
    for k in range(int(T * FPS)): pr.stdin.write(frame(k / FPS, caps, end, body).tobytes())
    pr.stdin.close(); pr.wait()
    filt = (f"[1:a]adelay={int(V0*1000)}|{int(V0*1000)},apad[v];[2:a]volume=-15dB,afade=t=out:st={T-2:.2f}:d=2,apad[m];"
            f"[v][m]amix=inputs=2:normalize=0,atrim=0:{T:.3f},loudnorm=I=-15:TP=-1.5:LRA=11[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", VO, "-i", MUSIC, "-filter_complex", filt, "-map", "0:v", "-map", "[out]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-shortest", "-movflags", "+faststart", OUT], check=True)
    os.remove(tmp); print("DONE", OUT, round(T, 1))


if __name__ == "__main__":
    main()
