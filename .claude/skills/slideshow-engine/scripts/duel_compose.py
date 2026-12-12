#!/usr/bin/env python3
"""Narrated study-duel video in the @dialed.lift layout (founder link 3 Dec 2026), for @lift.studies.

  python3 duel_compose.py <set_dir>      # reads <set_dir>/duel.json -> <set_dir>/<out> (1080x1920, 30 fps, with audio)

duel.json: {"out": "x.mp4", "clip": "hf/clip.mp4", "voice": "voice/vo.mp3", "voice_start": 0.2, "music": "audio/music.mp3", "music_db": -17,
  "tail": 2.5,                                   # seconds of end card after the voice
  "highlight": {"squeeze": "acc", "twice": "yellow", "8 weeks": "yellow"},   # caption words that get a coloured box
  "labels": [["JUST LIFT", 300, 590, "white"], ["SQUEEZE", 780, 590, "acc"]],  # boxed labels over the figures (x centre, y)
  "week": [3.5, 9.0, 8],                         # counter "WEEK n" from t0 to t1 up to n
  "scan": [11.5, 13.5],                           # horizontal scan sweep over the figures
  "bars": {"t": [15.0, 17.5], "x": [300, 780], "base": 1500, "h": 260, "values": [6.9, 12.4], "cols": ["grey", "acc"], "badge": "×2"},
  "accent": "#2F5BEA",                           # optional: replaces the orange accent with the account colour
  "cite": "Schoenfeld et al. 2018, Eur J Sport Sci · 30 men new to lifting · 8 weeks"}
Captions are 1–3 words from faster-whisper, condensed bold caps (Oswald) at the top. Real study numbers only; the end card carries the App Store card.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drama_compose import frames, words_for
from store_card import paste_card

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
W, H, FPS = 1080, 1920, 30
OSW = os.path.join(ROOT, "01-app/brand/fonts/Oswald.ttf")
COL = {"white": (240, 244, 248), "acc": (255, 122, 48), "blue": (80, 190, 255), "yellow": (255, 214, 64), "grey": (150, 156, 164)}


def osw(size, bold=True):
    f = ImageFont.truetype(OSW, size)
    try: f.set_variation_by_name(b"Bold" if bold else b"Medium")
    except Exception:
        try: f.set_variation_by_name("Bold" if bold else "Medium")
        except Exception: pass
    return f


def boxed(d, text, cx, y, size, col, filled=False):
    f = osw(size); tw = d.textlength(text, font=f); x = cx - tw / 2
    c = COL.get(col, col)
    ink = (10, 10, 12) if (0.3 * c[0] + 0.59 * c[1] + 0.11 * c[2]) > 140 else (245, 246, 250)
    if filled: d.rectangle([x - 10, y - 4, x + tw + 10, y + size * 1.18], fill=c); d.text((x, y - size * 0.08), text, font=f, fill=ink)
    else: d.rectangle([x - 10, y - 4, x + tw + 10, y + size * 1.18], outline=c, width=4); d.text((x, y - size * 0.08), text, font=f, fill=c)


def caption(d, text, hl):
    """centred 1–3 word caption; highlighted words get a coloured box"""
    words = text.upper().split(); f = osw(86); sp = d.textlength(" ", font=f)
    widths = [d.textlength(w, font=f) for w in words]; x = (W - sum(widths) - sp * (len(words) - 1)) / 2; y = 150
    low = text.lower()
    hot = {w for k, c in hl.items() if k in low for w in k.upper().split()}
    colour = next((c for k, c in hl.items() if k in low), None)
    for w, ww in zip(words, widths):
        clean = w.strip(".,?!:")
        if colour and any(clean.startswith(h) for h in hot):
            d.rectangle([x - 8, y + 6, x + ww + 8, y + 110], outline=COL[colour], width=5); d.text((x, y), w, font=f, fill=COL[colour])
        else:
            d.text((x, y), w, font=f, fill=COL["white"])
        x += ww + sp


def render(set_dir):
    sp = json.load(open(os.path.join(set_dir, "duel.json")))
    if sp.get("accent"):  # account palette (e.g. @lift.studies study blue #2F5BEA)
        h = sp["accent"].lstrip("#"); COL["acc"] = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    if sp.get("accent2"):  # replaces the yellow highlight / week / badge colour, so the video stays in one palette
        h = sp["accent2"].lstrip("#"); COL["yellow"] = tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
    vo = os.path.join(set_dir, sp["voice"]); v0 = sp.get("voice_start", 0.2)
    vdur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", vo], capture_output=True, text=True).stdout)
    body = v0 + vdur + 0.4; T = body + sp.get("tail", 2.5); n = int(T * FPS)
    caps = words_for(vo, v0)
    fixes = sp.get("caption_fix", {})  # e.g. {"3 .7%": "3.7%"}: whisper splits decimals
    caps = [(a, b, next((txt.replace(k, v) for k, v in fixes.items() if k in txt), txt)) for a, b, txt in caps]
    out = os.path.join(set_dir, sp["out"]); tmpv = out + ".video.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", tmpv], stdin=subprocess.PIPE)
    it = frames(os.path.join(set_dir, sp["clip"]), body)
    end = Image.new("RGB", (W, H), (8, 9, 11)); de = ImageDraw.Draw(end)
    for i, (t_, c_) in enumerate([("GET THE EARND APP.", "acc"), ("SEARCH EARND HYPERTROPHY", "white"), ("ON THE APP STORE", "white")]):
        f = osw(70 if i == 0 else 56); de.text(((W - de.textlength(t_, font=f)) / 2, 640 + i * 95), t_, font=f, fill=COL[c_])
    paste_card(end, 1240, "dark", 900)
    bars = sp.get("bars"); wk = sp.get("week"); sc = sp.get("scan")
    for k in range(n):
        t = k / FPS
        if t >= body: pr.stdin.write(end.tobytes()); continue
        img = next(it).copy(); d = ImageDraw.Draw(img)
        d.rounded_rectangle([W - 190, 40, W - 50, 84], 22, fill=COL["acc"]); f = osw(30); d.text((W - 120 - d.textlength("SCIENCE", font=f) / 2, 42), "SCIENCE", font=f, fill=(245, 246, 250) if sum(COL["acc"]) < 420 else (10, 10, 12))
        for txt, x, y, c in sp.get("labels", []): boxed(d, txt, x, y, 40, c)
        if wk and wk[0] <= t <= wk[1] + 0.8:
            nwk = min(wk[2], 1 + int((t - wk[0]) / max(1e-3, (wk[1] - wk[0])) * (wk[2] - 1)))
            f = osw(44); s = f"WEEK {nwk}"; tw = d.textlength(s, font=f); d.rectangle([(W - tw) / 2 - 18, 470, (W + tw) / 2 + 18, 530], outline=COL["white"], width=3); d.text(((W - tw) / 2, 470), s, font=f, fill=COL["yellow"])
        if sc and sc[0] <= t <= sc[1]:
            y = int(620 + (t - sc[0]) / (sc[1] - sc[0]) * 700)
            for g in range(14): d.line([(60, y + g), (W - 60, y + g)], fill=(int(80 * (1 - g / 14)) + 40, int(200 * (1 - g / 14)) + 40, 255), width=1)
        if bars and t >= bars["t"][0]:
            mx = max(bars["values"])
            for i, (x, v, c) in enumerate(zip(bars["x"], bars["values"], bars["cols"])):
                t0 = bars["t"][i]; p = max(0.0, min(1.0, (t - t0) / 1.0))
                if t < t0: continue
                h = int(bars["h"] * v / mx * p); base = bars["base"]
                bw = 60 if len(bars["x"]) > 2 else 70
                d.rectangle([x - bw, base - bars["h"], x + bw, base], outline=(70, 74, 80), width=2)
                d.rectangle([x - bw, base - h, x + bw, base], fill=COL[c])
                boxed(d, f"+{v * p:.1f}{bars.get('unit', '%')}", x, base - h - 90, 50 if len(bars["x"]) > 2 else 56, c, filled=(c != "grey"))
            if bars.get("badge") and t >= bars["t"][-1] + 1.2:
                bx, by = bars.get("badge_xy", (min(bars["x"][-1] + 150, W - 70), bars["base"] - bars["h"] - 40))
                boxed(d, bars["badge"], bx, by, 60, "yellow", filled=True)
        for a, b, txt in caps:
            if a <= t < b: caption(d, txt, sp.get("highlight", {}))
        if sp.get("cite"):
            f = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf", 26); d.text(((W - d.textlength(sp["cite"], font=f)) / 2, 1560), sp["cite"], font=f, fill=(120, 126, 134))
        pr.stdin.write(img.tobytes())
    pr.stdin.close(); pr.wait()
    mus = os.path.join(set_dir, sp["music"])
    filt = (f"[1:a]adelay={int(v0*1000)}|{int(v0*1000)},apad[v];[2:a]volume={sp.get('music_db', -17)}dB,afade=t=out:st={T-2:.2f}:d=2,apad[m];"
            f"[v][m]amix=inputs=2:normalize=0,atrim=0:{T:.3f},alimiter=limit=0.89[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-i", vo, "-i", mus, "-filter_complex", filt, "-map", "0:v", "-map", "[out]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(tmpv); print("DONE", out, round(T, 1), "s")


if __name__ == "__main__":
    render(sys.argv[1])
