#!/usr/bin/env python3
"""0-credit reel from rendered card slides (founder 20 Dec: "try not to use higgsfield as much").
Each 1080x1350 slide sits on a 1080x1920 canvas, pops in on its cut, then drifts in slowly; music bed we already own.

  python3 cards_reel.py <set_dir> --music <mp3> [--bg 255,255,255] [--durs 2.2,2.4,...] [--out reel.mp4]
Reads <set_dir>/final/preview/slide-*.jpg in order.
"""
import argparse, glob, os, subprocess
from PIL import Image

W, H, FPS = 1080, 1920, 30
ap = argparse.ArgumentParser(); ap.add_argument("set_dir"); ap.add_argument("--music", required=True)
ap.add_argument("--bg", default="255,255,255"); ap.add_argument("--durs", default=""); ap.add_argument("--out", default="reel.mp4")
a = ap.parse_args()
bg = tuple(int(x) for x in a.bg.split(","))
slides = sorted(glob.glob(os.path.join(a.set_dir, "final", "preview", "slide-*.jpg")))
durs = [float(x) for x in a.durs.split(",")] if a.durs else [2.4] * len(slides)
assert len(durs) == len(slides), (len(durs), len(slides))
total = sum(durs); out = os.path.join(a.set_dir, a.out); tmp = out + ".silent.mp4"
p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                      "-i", "-", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18", tmp], stdin=subprocess.PIPE)
for path, d in zip(slides, durs):
    im = Image.open(path).convert("RGB"); n = int(round(d * FPS))
    for i in range(n):
        t = i / FPS
        pop = min(1.0, t / 0.18); s = (0.95 + 0.05 * (1 - (1 - pop) ** 3)) * (1 + 0.035 * (t / d))
        w, h = int(im.width * s), int(im.height * s)
        fr = Image.new("RGB", (W, H), bg); fr.paste(im.resize((w, h), Image.BILINEAR), ((W - w) // 2, (H - h) // 2 - 40))
        if pop < 1: fr = Image.blend(Image.new("RGB", (W, H), bg), fr, 0.35 + 0.65 * pop)
        p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-i", a.music, "-filter_complex",
                f"[1:a]atrim=0:{total},afade=t=in:d=0.3,afade=t=out:st={total-1.2}:d=1.2,volume=0.9[m]",
                "-map", "0:v", "-map", "[m]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", out], check=True)
os.remove(tmp); print("wrote", out, f"{total:.1f}s")
