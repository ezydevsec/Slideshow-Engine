#!/usr/bin/env python3
"""Narrated "under the hood" explainer reel (founder link 11 Dec 2026: @speedy_devv, 13.7M / 10.2M reels; we build
our own instead of buying the Keyframes pack). Dark cinematic stills with slow camera moves, labels / counters / bars
drawn by code, word-by-word captions at the top with the spoken word boxed, real app screen + App Store card at the end.

  python3 explainer_compose.py <set_dir>       # reads <set_dir>/explainer.json -> <set_dir>/<out>

explainer.json:
{"out": "x.mp4", "voice": "audio/voice.mp3", "words": "audio/words.json",      # words = [[start, end, "word"], ...]
 "music": "audio/music.mp3", "music_db": -20,                                    # optional quiet bed under the voice
 "scenes": [{"image": "path.png", "t0": 0, "t1": 3.2, "zoom": [1.0, 1.12], "pan": [[.5,.5],[.5,.45]]},
            {"app": "01-app/assets/demos/one-tap-frame0.png", "t0": 40, "t1": 46, "tag": "example"}],
 "overlays": [{"type": "label", "text": "MYOFIBRILS", "x": .62, "y": .55, "to": [.45, .5], "t0": 9, "t1": 13},
              {"type": "stat", "big": "+109%", "small": "protein building at 24 h", "x": .5, "y": .62, "t0": 22, "t1": 26, "count": [0, 109]},
              {"type": "cross", "x": .5, "y": .5, "t0": 5, "t1": 7},
              {"type": "cite", "text": "MacDougall et al. 1995 · 6 men", "t0": 22, "t1": 30}],
 "end": 48.0}
Paths are relative to the repo root (or the set dir). Text: Inter, off-white; the spoken word sits in a lime box.
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
W, H, FPS = 1080, 1920, 30
BG, INK, MUTED, LIME, STROKE = (11, 12, 13), (245, 244, 240), (138, 142, 146), (198, 255, 61), (42, 45, 48)
ACTIVE_INK = (11, 12, 13)  # text colour inside the active-word box
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
F = lambda p, s: ImageFont.truetype(p, s)


def path(p, set_dir):
    for base in (set_dir, ROOT):
        q = os.path.join(base, p)
        if os.path.exists(q): return q
    return p


def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def scene_frame(img, sc, t):
    k = ease((t - sc["t0"]) / max(0.01, sc["t1"] - sc["t0"]))
    z0, z1 = sc.get("zoom", [1.0, 1.1]); z = z0 + (z1 - z0) * k
    (x0, y0), (x1, y1) = sc.get("pan", [[.5, .5], [.5, .5]]); cx, cy = x0 + (x1 - x0) * k, y0 + (y1 - y0) * k
    iw, ih = img.size; s = max(W / iw, H / ih) * z
    cw, ch = W / s, H / s
    left = min(max(cx * iw - cw / 2, 0), iw - cw); top = min(max(cy * ih - ch / 2, 0), ih - ch)
    return img.resize((W, H), Image.BICUBIC, box=(left, top, left + cw, top + ch))


VIDS = {}


def load_clip(p, set_dir):   # leanbulkgod format (19 Dec): animated rep clips as scenes {"video": "clips/x.mp4", "speed": 1, "loop": true, "ss": 0}
    if p not in VIDS:
        q = path(p, set_dir)
        w, h = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", q]).decode().strip().split(","))
        raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", q, "-vf", f"fps={FPS}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"])
        n = len(raw) // (w * h * 3); VIDS[p] = [Image.frombytes("RGB", (w, h), raw[i * w * h * 3:(i + 1) * w * h * 3]) for i in range(n)]
    return VIDS[p]


def src(sc, t, imgs):
    if sc.get("video"):
        fr = VIDS[sc["video"]]; k = int((t - sc["t0"] + sc.get("ss", 0)) * FPS * sc.get("speed", 1))
        return scene_frame(fr[k % len(fr)] if sc.get("loop", True) else fr[min(k, len(fr) - 1)], sc, t)
    return scene_frame(imgs[sc["image"]], sc, t)


def app_frame(sc, set_dir, cache):
    if "app_img" not in cache:
        base = Image.new("RGB", (W, H), BG)
        shot = Image.open(path(sc["app"], set_dir)).convert("RGB")
        sw = 700; sh = int(shot.height * sw / shot.width)
        cy = int(sh * sc.get("crop_top", 0)); crop = shot.resize((sw, sh), Image.LANCZOS).crop((0, cy, sw, min(sh, cy + 1000)))
        m = Image.new("L", crop.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *crop.size), 56, fill=255)
        x, y = (W - sw) // 2, 430
        base.paste(crop, (x, y), m)
        d = ImageDraw.Draw(base); d.rounded_rectangle((x - 8, y - 8, x + sw + 8, y + crop.height + 8), 62, outline=STROKE, width=8)
        if sc.get("tag"):
            f = F(SEMI, 34); tw = d.textlength(sc["tag"], font=f)
            d.rounded_rectangle((W / 2 - tw / 2 - 18, y - 70, W / 2 + tw / 2 + 18, y - 18), 26, fill=(28, 30, 32)); d.text((W / 2, y - 44), sc["tag"], font=f, fill=MUTED, anchor="mm")
        card = Image.open(os.path.join(ROOT, "01-app/assets/app-store-card-dark.png")).convert("RGB")
        cw = 820; card = card.resize((cw, int(card.height * cw / card.width)), Image.LANCZOS)
        base.paste(card, ((W - cw) // 2, min(H - card.height - 330, y + crop.height + 60)))
        cache["app_img"] = base
    return cache["app_img"].copy()


def card_frame(sc):
    """Full-screen title card (swolotips 'Week One'): first line ink, second line accent."""
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img); lines = sc["card"].split("\n"); f = F(BOLD, 190)
    y0 = H / 2 - (len(lines) - 1) * 110
    for i, ln in enumerate(lines): d.text((W / 2, y0 + i * 220), ln, font=f, fill=LIME if i == len(lines) - 1 else INK, anchor="mm")
    return img


def captions_word(d, words, t):
    """One word at a time, big, top centre (swolotips)."""
    w = next((w for w in words if w[0] - 0.02 <= t < w[1] + 0.12), None)
    if not w: return
    f = F(BOLD, 96); d.text((W / 2, 270), w[2].strip(), font=f, fill=INK, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))


def captions_caps(d, words, t, keys=(), y=1180):
    """@aestheticguyofficial style (founder link 13 Dec): all caps, lower middle, words appear as they are spoken,
    key words in the account accent, heavy black outline. Groups of up to 4 words, broken at punctuation."""
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 4 or w[2].rstrip().endswith((".", ",", "?", "!", ":")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = next((g for g in groups if g[0][0] - 0.05 <= t <= g[-1][1] + 0.3), None)
    if not g: return
    f = F(BOLD, 82); sp = 22
    toks = [w[2].strip().strip(".,!?:").upper() for w in g]
    widths = [d.textlength(x, font=f) for x in toks]; total = sum(widths) + sp * (len(g) - 1)
    if total > W - 120: f = F(BOLD, int(82 * (W - 120) / total)); widths = [d.textlength(x, font=f) for x in toks]; total = sum(widths) + sp * (len(g) - 1)
    x = (W - total) / 2
    for w, tok, wd in zip(g, toks, widths):
        if t >= w[0] - 0.03:
            col = LIME if tok.lower().strip("'") in keys else INK
            d.text((x, y), tok, font=f, fill=col, anchor="lm", stroke_width=8, stroke_fill=(0, 0, 0))
        x += wd + sp


def captions(d, words, t):
    # groups of up to 3 words, broken at punctuation; the group containing t is shown, the spoken word boxed
    groups, cur = [], []
    for w in words:
        cur.append(w)
        if len(cur) == 3 or w[2].rstrip().endswith((".", ",", "?", "!", "...")): groups.append(cur); cur = []
    if cur: groups.append(cur)
    g = next((g for g in groups if g[0][0] - 0.05 <= t <= g[-1][1] + 0.25), None)
    if not g: return
    f = F(BOLD, 72); sp = 20
    widths = [d.textlength(w[2].strip(), font=f) for w in g]; total = sum(widths) + sp * (len(g) - 1)
    x = (W - total) / 2; y = 250
    for w, wd in zip(g, widths):
        active = w[0] <= t <= w[1] + 0.08
        if active: d.rounded_rectangle((x - 12, y - 46, x + wd + 12, y + 40), 14, fill=LIME)
        d.text((x, y), w[2].strip(), font=f, fill=ACTIVE_INK if active else INK, anchor="lm",
               stroke_width=0 if active else 5, stroke_fill=(0, 0, 0))
        x += wd + sp


def overlay(img, d, o, t):
    a = ease((t - o["t0"]) / 0.35) * ease((o["t1"] - t) / 0.3)
    if a <= 0: return
    if o["type"] == "label":
        x, y = o["x"] * W, o["y"] * H; f = F(BOLD, 46)
        if o.get("to"):
            tx, ty = o["to"][0] * W, o["to"][1] * H; k = ease((t - o["t0"]) / 0.6)
            d.line((x, y, x + (tx - x) * k, y + (ty - y) * k), fill=LIME, width=4); d.ellipse((tx - 9, ty - 9, tx + 9, ty + 9), fill=LIME) if k > 0.95 else None
        tw = d.textlength(o["text"], font=f)
        d.rounded_rectangle((x - tw / 2 - 20, y - 36, x + tw / 2 + 20, y + 36), 12, fill=(11, 12, 13), outline=LIME, width=3)
        d.text((x, y), o["text"], font=f, fill=INK, anchor="mm")
    elif o["type"] == "stat":
        x, y = o["x"] * W, o["y"] * H; big = o["big"]
        if o.get("count"):
            c0, c1 = o["count"]; v = c0 + (c1 - c0) * ease((t - o["t0"]) / 1.2); big = o["big"].replace(str(c1), str(int(round(v))))
        fb = F(BOLD, o.get("size", 150)); hw = max(330, d.textlength(big, font=fb) / 2 + 50, d.textlength(o.get("small", ""), font=F(SEMI, 40)) / 2 + 40)
        d.rounded_rectangle((x - hw, y - 150, x + hw, y + 120), 28, fill=(11, 12, 13, 230))
        d.text((x, y - 40), big, font=fb, fill=LIME, anchor="mm")
        d.text((x, y + 70), o.get("small", ""), font=F(SEMI, 40), fill=INK, anchor="mm")
    elif o["type"] == "cross":
        x, y, r = o["x"] * W, o["y"] * H, 170
        d.line((x - r, y - r, x + r, y + r), fill=(255, 77, 77), width=28); d.line((x - r, y + r, x + r, y - r), fill=(255, 77, 77), width=28)
    elif o["type"] == "cite":
        f = F(SEMI, 30); tw = d.textlength(o["text"], font=f)
        d.rounded_rectangle((W / 2 - tw / 2 - 16, 1440, W / 2 + tw / 2 + 16, 1490), 12, fill=(11, 12, 13))
        d.text((W / 2, 1465), o["text"], font=f, fill=MUTED, anchor="mm")
    elif o["type"] == "chips":   # numbered progress chips at the top: states = [[t, done]], current = done+1 glows
        n = o.get("n", 3); done = 0
        for ts, k in o["states"]:
            if t >= ts: done = k
        sz, gap = 96, 26; x0 = W / 2 - (n * sz + (n - 1) * gap) / 2; y = o.get("y", 190); f = F(BOLD, 58)
        for i in range(n):
            x = x0 + i * (sz + gap); box = (x, y, x + sz, y + sz)
            if i < done:
                d.rounded_rectangle(box, 20, fill=LIME); d.text((x + sz / 2, y + sz / 2), str(i + 1), font=f, fill=ACTIVE_INK, anchor="mm")
            else:
                d.rounded_rectangle(box, 20, fill=(28, 30, 38), outline=(70, 74, 86), width=3); d.text((x + sz / 2, y + sz / 2), "?", font=f, fill=(120, 124, 136), anchor="mm")
    elif o["type"] == "header":   # @ab.maxx.app routine (founder link 14 Dec): small accent kicker + big white name, top
        y = o.get("y", .14) * H
        if o.get("kicker"):
            fk = F(BOLD, o.get("kicker_size", 40)); kt = " ".join(o["kicker"]); d.text((W / 2, y - o.get("kicker_gap", 70)), kt, font=fk, fill=LIME, anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
        if o.get("text") and t >= o.get("t_text", o["t0"]):
            fb = F(BOLD, o.get("size", 96)); d.text((W / 2, y + 10), o["text"], font=fb, fill=INK, anchor="mm", stroke_width=6, stroke_fill=(0, 0, 0))
    elif o["type"] == "reps":   # big number + small accent unit
        x, y = o.get("x", .5) * W, o.get("y", .2) * H; fb = F(BOLD, o.get("size", 130)); fs = F(BOLD, 46)
        bw = d.textlength(o["big"], font=fb); sw = d.textlength(o["small"], font=fs); x0 = x - (bw + 18 + sw) / 2
        d.text((x0, y), o["big"], font=fb, fill=INK, anchor="ls", stroke_width=6, stroke_fill=(0, 0, 0))
        d.text((x0 + bw + 18, y), o["small"], font=fs, fill=LIME, anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0))
    elif o["type"] == "toplabel":   # leanbulkgod: small condensed caps at the very top, light grey (or accent)
        f = F(BOLD, o.get("size", 58)); d.text((W / 2, o.get("y", .085) * H), o["text"], font=f, fill=LIME if o.get("accent") else (190, 192, 204), anchor="mm", stroke_width=4, stroke_fill=(0, 0, 0))
    elif o["type"] == "bigword":
        x, y = o.get("x", .5) * W, o.get("y", .2) * H; sc_ = 1 + 0.25 * (1 - ease((t - o["t0"]) / 0.25))
        f = F(BOLD, int(o.get("size", 150) * sc_)); d.text((x, y), o["text"], font=f, fill=LIME if o.get("accent") else INK, anchor="mm", stroke_width=8, stroke_fill=(0, 0, 0))
    elif o["type"] == "arrows":   # accent arrows showing the direction of the movement, drifting along it
        dy = -1 if o.get("dir", "up") == "up" else 1; ph = ((t - o["t0"]) * 1.6) % 1.0
        for (ax, ay) in o["at"]:
            x, y = ax * W, ay * H + dy * (ph - .5) * 80; L = 120
            al = int(255 * (1 - abs(ph - .5) * 1.6))
            d.line((x, y - dy * L / 2, x, y + dy * L / 2), fill=LIME + (al,), width=22)
            d.polygon([(x - 44, y + dy * (L / 2 - 4)), (x + 44, y + dy * (L / 2 - 4)), (x, y + dy * (L / 2 + 52))], fill=LIME + (al,))
    elif o["type"] == "ring":   # circle on the detail that matters
        x, y, r = o["x"] * W, o["y"] * H, o.get("r", 90); k = ease((t - o["t0"]) / 0.3); r2 = r * (1.4 - .4 * k)
        d.ellipse((x - r2, y - r2, x + r2, y + r2), outline=INK, width=8)
    elif o["type"] == "timer":   # ring that fills, number + unit inside
        x, y, r = o.get("x", .5) * W, o.get("y", .2) * H, o.get("r", 120); k = ease((t - o["t0"]) / max(.1, o.get("fill", 1.2)))
        d.ellipse((x - r, y - r, x + r, y + r), fill=(11, 12, 13, 220), outline=STROKE, width=12)
        d.arc((x - r, y - r, x + r, y + r), -90, -90 + 360 * k, fill=LIME, width=12)
        d.text((x, y - 12), o["big"], font=F(BOLD, 100), fill=INK, anchor="mm"); d.text((x, y + 62), o["small"], font=F(BOLD, 30), fill=LIME, anchor="mm")
    elif o["type"] == "week":   # M T W T F S S dots, the training days lit, a label under each lit day
        days = "MTWTFSS"; y = o.get("y", .22) * H; gap = 120; x0 = W / 2 - 3 * gap
        for i, ch in enumerate(days):
            x = x0 + i * gap; on = i in o["on"] and t >= o["t0"] + 0.25 * o["on"].index(i)
            d.ellipse((x - 34, y - 34, x + 34, y + 34), fill=LIME if on else (28, 30, 32), outline=None if on else STROKE, width=4)
            d.text((x, y + 70), ch, font=F(BOLD, 36), fill=INK if on else MUTED, anchor="mm")
            if on and o.get("labels"): d.text((x, y + 120), o["labels"][o["on"].index(i)], font=F(SEMI, 30), fill=LIME, anchor="mm")
    elif o["type"] == "steps":   # the number climbing: list of strings revealed one by one
        f = F(BOLD, 60); n = len(o["items"])
        for i, s in enumerate(o["items"]):
            ti = o["t0"] + i * o.get("each", 0.8)
            if t < ti: break
            y = o.get("y", .55) * H + i * 96
            d.rounded_rectangle((W / 2 - 300, y - 40, W / 2 + 300, y + 40), 16, fill=(11, 12, 13), outline=LIME if i == n - 1 else STROKE, width=4)
            d.text((W / 2, y), s, font=f, fill=LIME if i == n - 1 else INK, anchor="mm")


def main(set_dir):
    sp = json.load(open(os.path.join(set_dir, "explainer.json")))
    import no_example; sp = no_example.strip(sp)  # founder 16 Dec: no "example" tags
    global LIME, ACTIVE_INK
    LIME = tuple(sp.get("accent", LIME))              # account palette: lime = @earndapp; @lift.studies = #2F5BEA
    ACTIVE_INK = tuple(sp.get("accent_ink", ACTIVE_INK))
    words = json.load(open(path(sp["words"], set_dir)))
    imgs = {}
    for sc in sp["scenes"]:
        if sc.get("image") and sc["image"] not in imgs: imgs[sc["image"]] = Image.open(path(sc["image"], set_dir)).convert("RGB")
        if sc.get("video"): load_clip(sc["video"], set_dir)
    end = sp["end"]; n = int(end * FPS); cache = {}
    tmp = os.path.join(set_dir, "_silent.mp4"); out = os.path.join(set_dir, sp["out"])
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "19", "-preset", "medium", tmp], stdin=subprocess.PIPE)
    scenes = sp["scenes"]
    for i in range(n):
        t = i / FPS
        cur = [s for s in scenes if s["t0"] <= t < s["t1"]] or [scenes[-1]]
        sc = cur[-1]
        fr = app_frame(sc, set_dir, cache) if sc.get("app") else card_frame(sc) if sc.get("card") else src(sc, t, imgs)
        idx = scenes.index(sc)
        if idx > 0 and t - sc["t0"] < 0.25 and not scenes[idx - 1].get("app") and not scenes[idx - 1].get("card") and not sc.get("card"):   # short crossfade from the previous scene
            prev = scenes[idx - 1]; pf = src(prev, t, imgs) if (prev.get("image") or prev.get("video")) else app_frame(prev, set_dir, cache)
            fr = Image.blend(pf, fr, (t - sc["t0"]) / 0.25)
        if not sc.get("app") and not sc.get("card") and not sp.get("light"):   # darken the top for captions ("light": true keeps light stills clean, Symmetry-style 16 Dec)
            grad = Image.new("L", (1, H)); [grad.putpixel((0, y), int(170 * max(0, 1 - y / 560))) for y in range(H)]
            fr = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), fr, grad.resize((W, H)))
        d = ImageDraw.Draw(fr, "RGBA")
        for o in sp.get("overlays", []):
            if o["t0"] <= t <= o["t1"]: overlay(fr, d, o, t)
        if not sc.get("card") and not sc.get("no_caps") and sp.get("caption_mode") != "none": 
            if sp.get("caption_mode") == "caps": captions_caps(d, words, t, set(sp.get("caption_keys", [])), sc.get("caps_y", sp.get("caption_y", 1180)))
            else: (captions_word if sp.get("caption_mode") == "word" else captions)(d, words, t)
        pr.stdin.write(fr.tobytes())
    pr.stdin.close(); pr.wait()
    v = path(sp["voice"], set_dir); args = ["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", v]
    if sp.get("music"):
        args += ["-i", path(sp["music"], set_dir), "-filter_complex",
                 f"[2:a]volume={sp.get('music_db', -20)}dB,afade=t=out:st={end - 1.5}:d=1.5[m];[1:a][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{end}[a]",
                 "-map", "0:v", "-map", "[a]"]
    else:
        args += ["-map", "0:v", "-map", "1:a", "-af", f"apad,atrim=0:{end}"]
    subprocess.run(args + ["-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-t", str(end), out], check=True)
    os.remove(tmp); print("DONE", out, end, "s")


if __name__ == "__main__":
    main(sys.argv[1])
