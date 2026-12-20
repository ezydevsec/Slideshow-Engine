#!/usr/bin/env python3
"""0-credit Ryo mock-then-reveal story reel (founder 20 Dec: copy @dreamina.fit2 / @swoleboysclub, "try not to use higgsfield").
Existing Ryo pose drawings as panels on white, a small grey caps label at the top (leanbulkgod), speech bubbles from
off-screen mockers, one yellow accent, the app panel from rank_render.app, owned music bed.

  python3 story_reel.py <set_dir> --music <mp3>      # reads <set_dir>/story.json -> <set_dir>/<slug>.mp4 + framecheck.jpg
story.json: {"slug": "...", "panels": [
  {"pose": "shoulder-press", "label": "DAY 1 · 2 SETS", "bubble": "2 sets? that's it?", "dur": 2.8},
  {"big": "12 WEEKS LATER", "dur": 1.8},
  {"pose": "warm-up-plate", "label": "...", "chip": "+2.5 kg", "dur": 2.8},
  {"pose": "cover-arms-crossed", "bubble": "it's written down.", "who": "ryo", "dur": 2.6},
  {"app": {"title": ["..", ".."], "shot": "...", "crop": [0,0,1,1]}, "dur": 3.4}]}
"""
import argparse, json, os, subprocess, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rank_render as R

W, H, FPS = 1080, 1920, 30
INK, GREY, YEL, BG = R.INK, R.GREY, R.YEL, R.BG


def bubble(d, text, who):
    f = R.fit(d, text, R.BL, 62, W - 260); lines = R.wrap(d, text, f, W - 260)
    tw = max(d.textlength(l, font=f) for l in lines); th = len(lines) * (f.size + 12)
    if who == "ryo":   # Ryo speaks: yellow bubble, tail down to him, centred
        x0 = (W - tw) / 2 - 40; y0 = 330; fill, out = YEL, INK; tail = [(W / 2 - 30, y0 + th + 50), (W / 2 + 30, y0 + th + 50), (W / 2, y0 + th + 110)]
    else:              # an off-screen gym guy: white bubble, tail off the left edge
        x0 = 70; y0 = 300; fill, out = (255, 255, 255), INK; tail = [(x0 + 30, y0 + th + 30), (x0 + 110, y0 + th + 50), (0, y0 + th + 140)]
    box = [x0, y0, x0 + tw + 80, y0 + th + 50]
    d.polygon(tail, fill=fill, outline=out, width=6); d.rounded_rectangle(box, 44, fill=fill, outline=out, width=6)
    d.polygon([(p[0], p[1] - 14) for p in tail[:2]] + [(tail[0][0] + 40, tail[0][1] - 30)], fill=fill)
    for i, l in enumerate(lines): d.text((x0 + 40, y0 + 22 + i * (f.size + 12)), l, font=f, fill=INK)


def panel(p, show_overlay=True):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    if "app" in p:
        a = R.app(p["app"]); img.paste(a, (0, (H - a.height) // 2)); return img
    if "big" in p:
        f = R.fit(d, p["big"], R.BL, 120, W - 120); R.highlight(d, W / 2, H / 2 - 80, p["big"], f); return img
    pose = R.cutout(p["pose"], (W - 120, 1150)); img.paste(pose, ((W - pose.width) // 2, H - 170 - pose.height), pose)
    if p.get("label"):
        f = R.F(R.BO, 40); t = p["label"].upper(); d.text(((W - d.textlength(t, font=f)) / 2, 150), t, font=f, fill=GREY)
    if show_overlay and p.get("bubble"): bubble(d, p["bubble"], p.get("who"))
    if show_overlay and p.get("chip"):
        f = R.F(R.BL, 110); tw = d.textlength(p["chip"], font=f)
        d.rounded_rectangle([(W - tw) / 2 - 40, 300, (W + tw) / 2 + 40, 300 + 160], 40, fill=YEL); d.text(((W - tw) / 2, 318), p["chip"], font=f, fill=INK)
    return img


ap = argparse.ArgumentParser(); ap.add_argument("set_dir"); ap.add_argument("--music", required=True); a = ap.parse_args()
sp = json.load(open(os.path.join(a.set_dir, "story.json")))
out = os.path.join(a.set_dir, sp["slug"] + ".mp4"); tmp = out + ".silent.mp4"
proc = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                         "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", tmp], stdin=subprocess.PIPE)
total = 0; stills = []
for p in sp["panels"]:
    base, full = panel(p, False), panel(p, True); n = int(round(p["dur"] * FPS)); total += p["dur"]; stills.append(full)
    for i in range(n):
        t = i / FPS; src = full if t >= 0.45 or ("bubble" not in p and "chip" not in p) else base
        pop = min(1.0, t / 0.18); s = (0.96 + 0.04 * (1 - (1 - pop) ** 3)) * (1 + 0.04 * (t / p["dur"]))
        w, h = int(W * s), int(H * s); fr = src.resize((w, h), Image.BILINEAR).crop(((w - W) // 2, (h - H) // 2, (w - W) // 2 + W, (h - H) // 2 + H)) if s >= 1 else None
        if fr is None: fr = Image.new("RGB", (W, H), BG); fr.paste(src.resize((w, h), Image.BILINEAR), ((W - w) // 2, (H - h) // 2))
        proc.stdin.write(fr.tobytes())
proc.stdin.close(); proc.wait()
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-i", a.music, "-filter_complex",
                f"[1:a]atrim=0:{total},afade=t=in:d=0.3,afade=t=out:st={total-1.2}:d=1.2,volume=0.9[m]",
                "-map", "0:v", "-map", "[m]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
os.remove(tmp)
sh = Image.new("RGB", (len(stills) * 280, 500), (230, 230, 230))
for i, s in enumerate(stills): sh.paste(s.resize((270, 480)), (5 + i * 280, 10))
sh.save(os.path.join(a.set_dir, "framecheck.jpg"), quality=88); stills[0].save(os.path.join(a.set_dir, "cover.jpg"), quality=92)
print("wrote", out, f"{total:.1f}s")
