#!/usr/bin/env python3
"""Black tweet-card carousel (Alex Hormozi's top IG carousel format, studied 27 Dec 2026):
pure black, round avatar + name + handle, one big white line per slide, vertically centred, nothing else.
No verified badge, no platform logo.

  python3 tweetdark_render.py 04-sets/<set>      # reads tweetdark.json -> final/preview/slide-NN.jpg (1080x1350)

tweetdark.json: {"name": "ezyxbt", "handle": "@ezyxbt", "avatar": "01-app/founder-photos/p021.jpg", "avatar_crop": [x0,y0,x1,y1],
  "slides": [{"text": "..."}, {"text": "...", "size": 64},
             {"text": "...", "shot": "01-app/assets/demos/one-tap-frame0.png", "shot_crop": [l,t,r,b], "store_card": true}]}
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
W, H = 1080, 1350
B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; M = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F = lambda p, s: ImageFont.truetype(p, s)

def wrap(d, text, f, maxw):
    out = []
    for para in text.split("\n"):
        line = ""
        for w in para.split():
            t = (line + " " + w).strip()
            if d.textlength(t, font=f) <= maxw: line = t
            else: out.append(line); line = w
        out.append(line)
    return out

def render(sp, s, set_dir):
    im = Image.new("RGB", (W, H), (0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(M, s.get("size", 66)); lines = wrap(d, s["text"], f, W - 140); lh = int(f.size * 1.28)
    shot = None
    if s.get("shot"):
        shot = Image.open(os.path.join(ROOT, s["shot"])).convert("RGB")
        if s.get("shot_crop"):
            l, t, r, b = s["shot_crop"]; w, h = shot.size; shot = shot.crop((int(l*w), int(t*h), int(r*w), int(b*h)))
        card_h = 0
        if s.get("store_card"):
            from store_card import card; sc = card("dark", 900); card_h = sc.height + 30
        maxh = H - 260 - 70 - lh * len(lines) - 60 - card_h - 40
        shot.thumbnail((W - 200, maxh), Image.LANCZOS)
    block = 150 + 50 + lh * len(lines) + ((60 + shot.height + (card_h if s.get("store_card") else 0)) if shot else 0)
    y0 = max(60, (H - block) // 2)
    av = Image.open(os.path.join(ROOT, sp["avatar"])).convert("RGB")
    if sp.get("avatar_crop"): av = av.crop(tuple(sp["avatar_crop"]))
    av = av.resize((120, 120), Image.LANCZOS); m = Image.new("L", (120, 120), 0); ImageDraw.Draw(m).ellipse((0, 0, 119, 119), fill=255)
    im.paste(av, (70, y0), m)
    d.text((215, y0 + 18), sp["name"], font=F(B, 46), fill=(245, 245, 245)); d.text((215, y0 + 72), sp["handle"], font=F(M, 36), fill=(130, 132, 138))
    y = y0 + 170
    for ln in lines: d.text((70, y), ln, font=f, fill=(245, 245, 245)); y += lh
    if shot:
        y += 40; x = (W - shot.width) // 2
        mk = Image.new("L", shot.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0) + shot.size, radius=34, fill=255); im.paste(shot, (x, y), mk)
        y += shot.height + 30
        if s.get("store_card"): im.paste(sc, ((W - sc.width) // 2, y))
    return im

if __name__ == "__main__":
    set_dir = sys.argv[1]; sp = json.load(open(os.path.join(set_dir, "tweetdark.json")))
    out = os.path.join(set_dir, "final", "preview"); os.makedirs(out, exist_ok=True)
    ims = [render(sp, s, set_dir) for s in sp["slides"]]
    for i, im in enumerate(ims, 1): im.save(os.path.join(out, f"slide-{i:02d}.jpg"), quality=92)
    sheet = Image.new("RGB", (len(ims) * 310, 390), "white")
    for i, im in enumerate(ims): t = im.copy(); t.thumbnail((300, 380)); sheet.paste(t, (i * 310 + 5, 5))
    sheet.save(os.path.join(set_dir, "final", "contact-sheet.jpg")); print("rendered", len(ims), "slides ->", out)
