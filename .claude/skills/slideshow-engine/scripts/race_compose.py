#!/usr/bin/env python3
"""Short study race in the @appforthegym layout (founder links 3 Dec 2026: their 1.2–5.5M videos), for @lift.studies.

  python3 race_compose.py <set_dir>      # reads <set_dir>/race.json -> <set_dir>/<out> (1080x1920, 30 fps, music)

race.json: {"out": "x.mp4", "clip": "hf/clip.mp4", "music": "audio/music.mp3", "music_db": -6, "dur": 15.5,
  "title": [[["Half reps", "white"]], [["vs ", "grey"], ["full reps.", "acc"]]],   # lines of [text, colour] runs
  "sub": "Which grows more calf?",                     # under the title from 0.9 s
  "labels": [["Top half", 250, "blue"], ["Full reps", 540, "white"], ["Bottom half", 830, "acc"]], "label_y": 300,
  "weeks": {"t": [2.6, 9.4], "n": 8},                  # "WEEK n OF N" + tick bar
  "bars": {"x": [250, 540, 830], "values": [3.4, 6.7, 15.2], "cols": ["blue", "white", "acc"], "base": 1580, "h": 230,
           "label": "INNER CALF GROWTH", "fmt": "+{:.0f}%", "show": 9.6},   # vertical bars that grow with the weeks
  "metrics": {"y": 1330, "rows": [["Muscle", [1.0, 1.0]], ["Strength", [0.45, 1.0]]], "cols": ["blue", "acc"]},   # OR horizontal paired bars
  "beats": [{"t": [9.6, 12.2], "lines": [[["Half reps won.", "white"]]]},
            {"t": [12.2, 14.2], "lines": [[["But only the", "white"]], [["bottom half.", "acc"]]]}],
  "cite": "Kassiano et al. 2023 · 42 young women · 8 weeks", "cite_t": 9.6,
  "loop_t": 14.2}                                      # back to the title so the video loops; App Store card under it
No voice (their videos are music only). Real study numbers only.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from drama_compose import frames
from store_card import card as store_card

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
W, H, FPS = 1080, 1920, 30
IB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; IS = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; IM = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
COL = {"white": (244, 246, 250), "grey": (150, 156, 166), "blue": (112, 192, 255), "acc": (255, 150, 60), "dim": (90, 96, 106)}
F = lambda p, s: ImageFont.truetype(p, s)


def runs(d, lines, y, size, alpha=1.0):
    f = F(IB, size)
    for line in lines:
        tw = sum(d.textlength(t, font=f) for t, _ in line); x = (W - tw) / 2
        for t, c in line:
            col = tuple(int(v * alpha) for v in COL[c]); d.text((x, y), t, font=f, fill=col); x += d.textlength(t, font=f)
        y += int(size * 1.12)
    return y


def ease(p): return p * p * (3 - 2 * p)


def render(set_dir):
    sp = json.load(open(os.path.join(set_dir, "race.json"))); T = sp.get("dur", 15.5); n = int(T * FPS)
    out = os.path.join(set_dir, sp["out"]); tmpv = out + ".video.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", tmpv], stdin=subprocess.PIPE)
    it = frames(os.path.join(set_dir, sp["clip"]), T)
    wk = sp.get("weeks"); bars = sp.get("bars"); met = sp.get("metrics"); lt = sp.get("loop_t", T - 1.3)
    sc = store_card("dark", 640)
    for k in range(n):
        t = k / FPS; img = next(it).copy(); d = ImageDraw.Draw(img)
        in_weeks = wk and wk["t"][0] <= t < wk["t"][1]
        prog = 0.0 if not wk else max(0.0, min(1.0, (t - wk["t"][0]) / (wk["t"][1] - wk["t"][0])))
        beat = next((b for b in sp.get("beats", []) if b["t"][0] <= t < b["t"][1]), None)
        # header: title -> weeks -> beats -> title again (loop)
        if t < (wk["t"][0] if wk else 2.6) or t >= lt:
            y = runs(d, sp["title"], 120, 84)
            if sp.get("sub") and (0.9 <= t < (wk["t"][0] if wk else 2.6)): f = F(IS, 40); d.text(((W - d.textlength(sp["sub"], font=f)) / 2, y + 8), sp["sub"], font=f, fill=COL["white"])
            if t >= lt: img.paste(sc, ((W - sc.width) // 2, H - sc.height - 90), sc if sc.mode == "RGBA" else None)
        elif in_weeks:
            wn = min(wk["n"], 1 + int(prog * wk["n"]))
            fs, fb = F(IS, 34), F(IB, 96); a, b = "WEEK", f"OF {wk['n']}"
            tw = d.textlength(a, font=fs) + d.textlength(str(wn), font=fb) + d.textlength(b, font=fs) + 60; x = (W - tw) / 2
            d.text((x, 160), a, font=fs, fill=COL["grey"]); x += d.textlength(a, font=fs) + 30
            d.text((x, 118), str(wn), font=fb, fill=COL["white"]); x += d.textlength(str(wn), font=fb) + 30
            d.text((x, 160), b, font=fs, fill=COL["grey"])
            seg = 300 / wk["n"]
            for i in range(wk["n"]):
                c = COL["white"] if i < wn else COL["dim"]; x0 = (W - 300) / 2 + i * seg
                d.rectangle([x0 + 3, 236, x0 + seg - 3, 242], fill=c)
        elif beat:
            runs(d, beat["lines"], 120, 76)
            if sp.get("cite") and t >= sp.get("cite_t", 99): f = F(IM, 26); d.text(((W - d.textlength(sp["cite"], font=f)) / 2, sp.get("cite_y", 1690)), sp["cite"], font=f, fill=COL["grey"])
        if t >= 0.0 and t < lt:
            f = F(IS, 34)
            for lab in sp.get("labels", []):
                txt, x, c = lab[:3]; ly = lab[3] if len(lab) > 3 else sp.get("label_y", 300)
                d.text((x - d.textlength(txt, font=f) / 2, ly), txt, font=f, fill=COL[c])
        # vertical bars
        if bars and wk and t >= wk["t"][0] and t < lt:
            mx = max(bars["values"]); p = ease(prog) if t < bars.get("show", 99) else 1.0
            if bars.get("label"): f = F(IS, 26); d.text(((W - d.textlength(bars["label"], font=f)) / 2, bars["base"] - bars["h"] - 70), bars["label"], font=f, fill=COL["grey"])
            for x, v, c in zip(bars["x"], bars["values"], bars["cols"]):
                h = max(6, int(bars["h"] * v / mx * p)); d.rounded_rectangle([x - 52, bars["base"] - h, x + 52, bars["base"]], 8, fill=COL[c])
                if t >= bars.get("show", 99):
                    s = bars.get("fmt", "+{:.1f}%").format(v); f = F(IB, 56 if c == "acc" else 46); d.text((x - d.textlength(s, font=f) / 2, bars["base"] - h - 68), s, font=f, fill=COL[c])
        # horizontal paired metric bars (e.g. light vs heavy)
        if met and wk and t >= wk["t"][0] and t < lt:
            p = ease(prog); y = met["y"]; f = F(IS, 30)
            for name, vals in met["rows"]:
                d.text((90, y + 6), name, font=f, fill=COL["grey"])
                for j, (v, c) in enumerate(zip(vals, met["cols"])):
                    yy = y + j * 26; d.rounded_rectangle([300, yy, 300 + 620, yy + 16], 8, fill=(40, 44, 52))
                    d.rounded_rectangle([300, yy, 300 + max(16, int(620 * v * p)), yy + 16], 8, fill=COL[c])
                y += 92
        pr.stdin.write(img.tobytes())
    pr.stdin.close(); pr.wait()
    mus = os.path.join(set_dir, sp["music"])
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, "-i", mus, "-filter_complex",
                    f"[1:a]volume={sp.get('music_db', -6)}dB,afade=t=in:st=0:d=0.3,afade=t=out:st={T-1.2:.2f}:d=1.2,apad,atrim=0:{T:.3f},alimiter=limit=0.89[a]",
                    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(tmpv); print("DONE", out, T, "s")


if __name__ == "__main__":
    render(sys.argv[1])
