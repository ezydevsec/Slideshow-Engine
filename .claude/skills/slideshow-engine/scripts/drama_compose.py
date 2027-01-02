#!/usr/bin/env python3
"""Animated mini-drama compositor (Imprint-style, founder link 1 Dec 2026).

  python3 drama_compose.py <set_dir>        # reads <set_dir>/drama.json -> <set_dir>/<out> (1080x1920, 30 fps, with audio)

drama.json: {"out": "x.mp4", "music": "audio/music.mp3", "music_db": -20,
  "segments": [
    {"clip": "hf/c1.mp4", "dur": 4.0, "audio": "clip", "caption": true},          # talking shot: keeps its own lip-synced audio, word captions
    {"clip": "hf/c0.mp4", "dur": 4.0, "hook": ["line 1", "line 2"]},              # big hook text on the top third from frame 1
    {"app": "01-app/assets/demos/one-tap.mp4", "dur": 4.2, "voice": "voice/d6.mp3", "caption": true},  # REAL app recording in a stroked phone frame
    {"clip": "hf/c7.mp4", "dur": 3.0, "title": "3 weeks later"},
    {"image": "hf/card.png", "dur": 3.0}                                           # end card
  ],
  "overlays": [{"image": "01-app/assets/demos/earned-card.png", "t0": 22.0, "t1": 24.5, "tag": "example"},   # REAL screen in a stroked frame, over the shot, audio keeps playing
               {"text": "12 WEEKS LATER", "t0": 13.0, "t1": 15.0}]}                # big centred title over the shot
A clip segment may take "start" (seconds into the clip) so one long clip can be split around inserts.
Top-level "captions": [[t0, t1, "text", y?], ...] replaces the whisper chunks when set (use whisper word times to place them).
Captions: 1–3 words at a time from faster-whisper word timings, Inter Black with outline, lower third (above TikTok's caption strip).
"""
import json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
W, H, FPS = 1080, 1920, 30
BLACK = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
BG = (11, 12, 13); LIME = (198, 255, 61); INK = (245, 244, 240)
FW = "/tmp/claude-0/-home-user-Slideshow-Engine/564c7696-d111-5c8e-a191-1f0deb9a1a5d/scratchpad/fw/bin/python"


def frames(path, dur, size=(W, H), fit="cover", start=0.0):
    w, h = size
    vf = f"fps={FPS},scale={w}:{h}:force_original_aspect_ratio={'increase' if fit == 'cover' else 'decrease'}," + (f"crop={w}:{h}" if fit == "cover" else f"pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=black")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(start), "-i", path, "-t", str(dur), "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    last = None
    while True:
        b = p.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        last = Image.frombytes("RGB", (w, h), b); yield last
    while True: yield last


def words_for(audio_path, offset):
    """Word timings via faster-whisper (separate venv), shifted by offset seconds."""
    raw = tempfile.mktemp(suffix=".raw")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", audio_path, "-ar", "16000", "-ac", "1", "-f", "f32le", raw], check=True)
    code = ("import numpy as np, json, sys\nfrom faster_whisper import WhisperModel\n"
            "m=WhisperModel('small.en',compute_type='int8')\nx=np.fromfile(sys.argv[1],dtype=np.float32)\n"
            "s,_=m.transcribe(x,word_timestamps=True)\nprint(json.dumps([[w.start,w.end,w.word.strip()] for g in s for w in g.words]))")
    out = subprocess.run([FW, "-I", "-c", code, raw], capture_output=True, text=True).stdout
    os.remove(raw)
    ws = json.loads(out.strip().splitlines()[-1]) if out.strip() else []
    merged = []
    for a, b, t in ws:   # whisper splits "warm-up" into "warm" + "-up": glue them back
        if merged and t.startswith("-"): merged[-1] = [merged[-1][0], b, merged[-1][2] + t]
        else: merged.append([a, b, t])
    ws = merged
    chunks, cur = [], []
    for a, b, t in ws:
        cur.append((a, b, t))
        if len(cur) == 3 or t.endswith((".", ",", "?", "!")):
            chunks.append((cur[0][0] + offset, cur[-1][1] + offset, " ".join(x[2] for x in cur))); cur = []
    if cur: chunks.append((cur[0][0] + offset, cur[-1][1] + offset, " ".join(x[2] for x in cur)))
    return [(a, max(b, a + 0.35), t) for a, b, t in chunks]


def draw_center(d, text, y, size, fill, stroke=8):
    f = ImageFont.truetype(BLACK, size)
    while d.textlength(text, font=f) > W - 120: f = ImageFont.truetype(BLACK, f.size - 4)
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))


def phone_frame(app_frame):
    img = Image.new("RGB", (W, H), BG); ph = int(H * 0.72); pw = int(ph * 1080 / 1920)
    a = app_frame.resize((pw, ph), Image.LANCZOS)
    m = Image.new("L", (pw, ph), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, pw - 1, ph - 1], 60, fill=255)
    x, y = (W - pw) // 2, int(H * 0.12); img.paste(a, (x, y), m)
    ImageDraw.Draw(img).rounded_rectangle([x - 12, y - 12, x + pw + 12, y + ph + 12], 70, outline=(42, 45, 48), width=12)
    return img


def render(set_dir):
    sp = json.load(open(os.path.join(set_dir, "drama.json")))
    import no_example; sp = no_example.strip(sp)  # founder 16 Dec: no "example" tags
    global LIME
    LIME = tuple(sp.get("accent", LIME))  # account palette: lime is @earndapp's; @ezyxbt = white
    out = os.path.join(set_dir, sp["out"]); tmpv = out + ".video.mp4"
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", tmpv], stdin=subprocess.PIPE)
    T = 0.0; audio_parts = []; caps = []
    fixed = [(c[0], c[1], c[2], c[3] if len(c) > 3 else None) for c in sp.get("captions", [])]   # hand-set [t0, t1, text, y?] beat whisper chunking
    ovs = []
    for o in sp.get("overlays", []):
        if o.get("image"):
            im = Image.open(os.path.join(ROOT, o["image"])).convert("RGB"); w = int(W * o.get("w", 0.62)); h = int(im.height * w / im.width)
            if h > int(H * o.get("h", 0.62)): h = int(H * o.get("h", 0.62)); w = int(im.width * h / im.height)
            im = im.resize((w, h), Image.LANCZOS); ovs.append((o, im))
        else: ovs.append((o, None))
    for sg in sp["segments"]:
        dur = sg["dur"]; n = int(round(dur * FPS))
        if sg.get("clip"):
            src = os.path.join(set_dir, sg["clip"]); st0 = sg.get("start", 0.0); it = frames(src, dur, start=st0)
            if sg.get("audio") == "clip": audio_parts.append((src, T, dur, st0))
            if sg.get("caption") and sg.get("audio") == "clip" and not sp.get("captions"): caps += [(a, b, t) for a, b, t in words_for(src, T - st0) if T <= a < T + dur]
        elif sg.get("app"):
            src = os.path.join(ROOT, sg["app"]); it = (phone_frame(f) for f in frames(src, dur, (1080, 1920), start=sg.get("start", 0.0)))
        else:
            card = Image.open(os.path.join(set_dir, sg["image"])).convert("RGB").resize((W, H)); it = iter(lambda: card, None)
        if sg.get("voice"):
            vp = os.path.join(set_dir, sg["voice"]); audio_parts.append((vp, T + 0.2, dur - 0.2))
            if sg.get("caption"): caps += words_for(vp, T + 0.2)
        for k in range(n):
            t = T + k / FPS; img = next(it).copy(); d = ImageDraw.Draw(img)
            if sg.get("hook"):
                for i, line in enumerate(sg["hook"]): draw_center(d, line, 230 + i * 120, 84, LIME if i == 0 else INK)
            if sg.get("title") and k < int(1.6 * FPS): draw_center(d, sg["title"], 260, 96, INK)
            for o, im in ovs:
                if not (o["t0"] <= t < o["t1"]): continue
                if im is None: draw_center(d, o["text"], o.get("y", 260), o.get("size", 96), INK); continue
                x = int(W * o.get("cx", 0.5) - im.width / 2); y = int(H * o["cy"] - im.height / 2) if "cy" in o else (H - im.height) // 2 - 60
                d.rounded_rectangle([x - 14, y - 14, x + im.width + 14, y + im.height + 14], 40, fill=BG, outline=(42, 45, 48), width=10)
                img.paste(im, (x, y)); d = ImageDraw.Draw(img)
                if o.get("tag"): draw_center(d, o["tag"], y + im.height + 34, 34, (138, 142, 146), stroke=4)
            for a, b, txt, cy in fixed:
                if a <= t < b: draw_center(d, txt, int(H * (cy if cy is not None else sp.get("caption_y", 0.66))), 88, INK)
            for a, b, txt in caps:
                if a <= t < b and not any(o["t0"] <= t < o["t1"] and im is not None for o, im in ovs): draw_center(d, txt, int(H * sp.get("caption_y", 0.66)), 88, INK)
            pr.stdin.write(img.tobytes())
        T += dur
    pr.stdin.close(); pr.wait()
    # audio: each part placed at its start, plus a quiet music bed
    inputs, filt = [], []
    for i, part in enumerate(audio_parts):
        p, st, du = part[:3]; s0 = part[3] if len(part) > 3 else 0.0
        inputs += ["-i", p]; filt.append(f"[{i+1}:a]atrim={s0:.3f}:{s0+du:.3f},asetpts=PTS-STARTPTS,adelay={int(st*1000)}|{int(st*1000)},apad[a{i}]")
    mix = "".join(f"[a{i}]" for i in range(len(audio_parts)))
    n_in = len(audio_parts)
    if sp.get("music"):
        inputs += ["-i", os.path.join(set_dir, sp["music"])]
        filt.append(f"[{n_in+1}:a]volume={sp.get('music_db', -20)}dB,afade=t=out:st={T-2.5:.2f}:d=2.5,apad[m]"); mix += "[m]"; n_in += 1
    filt.append(f"{mix}amix=inputs={n_in}:normalize=0,atrim=0:{T:.3f},alimiter=limit=0.89[out]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmpv, *inputs, "-filter_complex", ";".join(filt), "-map", "0:v", "-map", "[out]",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", out], check=True)
    os.remove(tmpv); print("DONE", out, round(T, 1), "s")


if __name__ == "__main__":
    render(sys.argv[1])
