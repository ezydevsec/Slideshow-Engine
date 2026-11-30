#!/usr/bin/env python3
"""Long-form narrated explainer in the "fixed title card + scene panel" layout (founder link 30 Nov,
shadowgrind11 "How to get a sleeper build"): a static title card on top, a 16:9 scene panel below it,
word-by-word captions on the panel, an optional label chip per scene, dark textured background.

  python3 panel_compose.py <set_dir>     # reads <set_dir>/panel.json -> <set_dir>/<out> (1080x1920, 30 fps, silent)

panel.json: {"out": "x.mp4", "title": "hf/title-card.png",          # 1080 x <=800 image placed at y=60
             "panel_y": 880,
             "scenes": [{"clip": "hf/s01.mp4", "dur": 6.2, "label": "REAR DELTS"}, {"image": "x.png", "dur": 4}],
             "captions": [{"t0": 0.2, "t1": 0.6, "text": "word", "color": [245,244,240]}],
             "end": {"image": "hf/card.png", "dur": 4.0}}
A clip is time-stretched to fill its scene (slow motion if it is shorter). Captions use Inter Black with a black outline.
"""
import json, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1080, 1920, 30
PW, PH = 1080, 608
BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"


def bg():
    rng = np.random.default_rng(3)
    n = rng.normal(0, 6, (H // 4, W // 4)).astype(np.float32)
    n = np.asarray(Image.fromarray(n + 128).resize((W, H), Image.BICUBIC)).astype(np.float32) - 128
    base = np.full((H, W, 3), 17, np.float32) + n[..., None]
    return Image.fromarray(base.clip(0, 255).astype(np.uint8))


def frames(path, dur):
    src = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                               capture_output=True, text=True).stdout)
    f = max(dur / src, 1.0)
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", path, "-vf",
                          f"setpts={f:.4f}*PTS,fps={FPS},scale={PW}:{PH}:force_original_aspect_ratio=increase,crop={PW}:{PH}",
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    last = None
    while True:
        b = p.stdout.read(PW * PH * 3)
        if len(b) < PW * PH * 3: break
        last = Image.frombytes("RGB", (PW, PH), b); yield last
    while True: yield last


def chip(d, text, x, y):
    f = ImageFont.truetype(BLACK, 30); tw = d.textlength(text, font=f)
    d.rounded_rectangle([x, y, x + tw + 32, y + 50], 10, fill=(255, 176, 32)); d.text((x + 16, y + 7), text, font=f, fill=(12, 12, 12))


def render(set_dir):
    sp = json.load(open(os.path.join(set_dir, "panel.json")))
    out = os.path.join(set_dir, sp["out"]); os.makedirs(os.path.join(set_dir, "preview"), exist_ok=True)
    base = bg(); t = Image.open(os.path.join(set_dir, sp["title"])).convert("RGB"); base.paste(t, ((W - t.width) // 2, 60))
    py = sp.get("panel_y", 880)
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    caps = sp.get("captions", []); fc = ImageFont.truetype(BLACK, sp.get("caption_size", 62)); fi = 0; T = 0.0
    for sc in sp["scenes"]:
        n = int(round(sc["dur"] * FPS))
        it = frames(os.path.join(set_dir, sc["clip"]), sc["dur"]) if sc.get("clip") else None
        still = None
        if sc.get("image"):
            still = Image.open(os.path.join(set_dir, sc["image"])).convert("RGB")
            r = max(PW / still.width, PH / still.height); still = still.resize((int(still.width * r), int(still.height * r)), Image.LANCZOS)
        for k in range(n):
            t_ = fi / FPS; img = base.copy()
            if it: img.paste(next(it), (0, py))
            elif still is not None:
                z = 1 + 0.06 * k / max(1, n - 1); s2 = still.resize((int(still.width * z), int(still.height * z)))
                img.paste(s2.crop(((s2.width - PW) // 2, (s2.height - PH) // 2, (s2.width + PW) // 2, (s2.height + PH) // 2)), (0, py))
            d = ImageDraw.Draw(img)
            d.rectangle([0, py - 4, W, py - 1], fill=(40, 42, 44)); d.rectangle([0, py + PH, W, py + PH + 3], fill=(40, 42, 44))
            if sc.get("label"): chip(d, sc["label"], 24, py + 22)
            for c in caps:
                if c["t0"] <= t_ < c["t1"]:
                    tw = d.textlength(c["text"], font=fc)
                    d.text(((W - tw) / 2, py + PH - 130), c["text"], font=fc, fill=tuple(c.get("color", (245, 244, 240))), stroke_width=7, stroke_fill=(0, 0, 0))
            pr.stdin.write(img.tobytes())
            if fi % (FPS * 8) == 0: img.resize((360, 640)).save(os.path.join(set_dir, "preview", f"f{fi:05d}.jpg"), quality=82)
            fi += 1
        T += sc["dur"]
    e = sp.get("end")
    if e:
        card = Image.open(os.path.join(set_dir, e["image"])).convert("RGB").resize((W, H))
        for k in range(int(round(e["dur"] * FPS))): pr.stdin.write(card.tobytes())
        T += e["dur"]
    pr.stdin.close(); pr.wait(); print("DONE", out, round(T, 1), "s")


if __name__ == "__main__":
    render(sys.argv[1])
