#!/usr/bin/env python3
"""Slideshows for the 3 theme accounts created 1 Dec 2026, 1080x1920, text in the top 80% (TikTok's caption strip stays clear).

  python3 card_render.py <set_dir>      # reads <set_dir>/card.json -> final/preview/slide-NN.jpg + final/contact-sheet.jpg

card.json: {"theme": "women" | "science" | "notebook", "slides": [...]}
  themes: women    = @heavy.and.soft  cream + terracotta, Fraunces headlines, illustrated lifter
          science  = @lift.studies    white paper card, one blue number, citation line
          notebook = @first12weeks    lined notebook paper, red margin, Caveat handwriting, yellow highlighter
slide types:
  {"type": "cover", "title": [["line", accent_bool], ...], "sub": "...", "image": "path"}
  {"type": "list",  "title": "...", "rows": [["hip thrust", "9/10"], ...], "note": "..."}
  {"type": "item",  "n": "1", "title": "hip thrust", "score": "9/10", "body": ["line", ...], "image": "path"}
  {"type": "study", "q": "...", "meta": ["21 trained men", "8 weeks"], "bars": [["3 min rest", 13.3], ["1 min rest", 6.9]], "unit": "%", "label": "muscle growth", "caveat": "...", "cite": "..."}
  {"type": "app",   "title": [["line", accent]], "shot": "01-app/assets/demos/x.png", "crop": [l,t,r,b], "example": true, "lines": ["..."]}
  {"type": "text",  "title": [["line", accent]], "body": ["line", ...]}
App slides carry the App Store card (store_card.py, light theme). The app is the next step of the post, never a pitch.
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from store_card import paste_card

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../../.."))
W, H = 1080, 1920
INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
FONTS = os.path.join(ROOT, "01-app/brand/fonts")
TH = {
    "women":    {"bg": (243, 237, 228), "ink": (43, 33, 28), "soft": (122, 104, 92), "acc": (196, 98, 64), "card": (252, 248, 242), "head": "fraunces"},
    "science":  {"bg": (236, 236, 232), "ink": (20, 22, 26), "soft": (110, 114, 120), "acc": (37, 99, 235), "card": (255, 255, 253), "head": "inter"},
    "notebook": {"bg": (252, 250, 242), "ink": (30, 34, 48), "soft": (90, 96, 112), "acc": (255, 226, 80), "card": (252, 250, 242), "head": "caveat"},
}


def font(kind, size, weight="Bold"):
    if kind == "fraunces":
        f = ImageFont.truetype(os.path.join(FONTS, "Fraunces.ttf"), size)
        try: f.set_variation_by_name(b"Bold" if weight == "Bold" else b"Regular")
        except Exception:
            try: f.set_variation_by_name("Bold" if weight == "Bold" else "Regular")
            except Exception: pass
        return f
    if kind == "caveat":
        f = ImageFont.truetype(os.path.join(FONTS, "Caveat.ttf"), size)
        try: f.set_variation_by_name(b"Bold" if weight == "Bold" else b"Regular")
        except Exception:
            try: f.set_variation_by_name("Bold" if weight == "Bold" else "Regular")
            except Exception: pass
        return f
    return ImageFont.truetype(INTER % weight, size)


def wrap(d, t, f, mw):
    out, line = [], ""
    for w in t.split():
        x = (line + " " + w).strip()
        if d.textlength(x, font=f) <= mw: line = x
        else: out.append(line); line = w
    return out + [line]


class Page:
    def __init__(self, th):
        self.t = TH[th]; self.name = th
        self.img = Image.new("RGB", (W, H), self.t["bg"]); self.d = ImageDraw.Draw(self.img)
        if th == "notebook":
            for y in range(260, H, 64): self.d.line([(0, y), (W, y)], fill=(178, 205, 232), width=2)
            self.d.line([(118, 0), (118, H)], fill=(232, 120, 120), width=3)
        if th == "science":
            self.d.rounded_rectangle([40, 60, W - 40, H - 330], 36, fill=self.t["card"], outline=(214, 214, 208), width=2)
        self.x0 = 160 if th == "notebook" else 100
        self.mw = W - self.x0 - 90

    def head(self, lines, y, size=96, center=False):
        hk = self.t["head"]; size = int(size * 1.3) if hk == "caveat" else size
        for txt, acc in lines:
            f = font(hk, size)
            for ln in wrap(self.d, txt, f, self.mw):
                tw = self.d.textlength(ln, font=f); x = (W - tw) / 2 if center else self.x0
                if acc and self.name == "notebook":
                    self.d.rectangle([x - 8, y + size * 0.35, x + tw + 8, y + size * 0.95], fill=self.t["acc"])
                col = self.t["acc"] if (acc and self.name != "notebook") else self.t["ink"]
                self.d.text((x, y), ln, font=f, fill=col); y += int(size * 1.12)
        return y

    def body(self, lines, y, size=44, col=None, weight="Medium", center=False):
        f = font("caveat", int(size * 1.35), "Regular") if self.name == "notebook" else font("inter", size, weight)
        for t in lines:
            for ln in wrap(self.d, t, f, self.mw):
                x = (W - self.d.textlength(ln, font=f)) / 2 if center else self.x0
                self.d.text((x, y), ln, font=f, fill=col or self.t["ink"]); y += int(f.size * 1.3)
            y += int(f.size * 0.35)
        return y

    def picture(self, path, top, max_h, max_w=W - 120):
        im = Image.open(os.path.join(ROOT, path)).convert("RGB")
        im.thumbnail((max_w, max_h), Image.LANCZOS)
        x = (W - im.width) // 2
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0) + im.size, 36, fill=255)
        self.img.paste(im, (x, top), m)
        return top + im.height


def render(set_dir):
    sp = json.load(open(os.path.join(set_dir, "card.json"))); th = sp["theme"]
    out = os.path.join(set_dir, "final", "preview"); os.makedirs(out, exist_ok=True); pages = []
    for n, s in enumerate(sp["slides"], 1):
        p = Page(th); t = s["type"]; d = p.d
        if t == "cover":
            y = 170
            if s.get("bignum"):   # cover style: giant number first (cover tests, founder 3 Dec)
                fb = font(p.t["head"] if th != "science" else "inter", s.get("bignum_size", 380)); tw = d.textlength(s["bignum"], font=fb)
                d.text(((W - tw) / 2, 120), s["bignum"], font=fb, fill=p.t["acc"] if th != "notebook" else p.t["ink"]); y = 120 + int(s.get("bignum_size", 380) * 1.05)
            y = p.head(s["title"], y, s.get("size", 104))
            if s.get("sub"): y = p.body([s["sub"]], y + 20, s.get("sub_size", 44), p.t["soft"])
            if s.get("image"): p.picture(s["image"], max(y + 40, 820), H - 330 - max(y + 40, 820))
        elif t == "list":
            y = p.head([[s["title"], False]], 150, s.get("size", 84))
            f = font("caveat", 66) if th == "notebook" else font("inter", 50, "SemiBold")
            fs = font("caveat", 66) if th == "notebook" else font("inter", 50, "Bold")
            y += 40
            for left, right in s["rows"]:
                if th != "notebook": d.rounded_rectangle([p.x0 - 24, y - 14, W - 76, y + 82], 22, fill=p.t["card"] if th == "women" else (244, 244, 240))
                d.text((p.x0, y), left, font=f, fill=p.t["ink"])
                if right:
                    rw = d.textlength(right, font=fs)
                    if th == "notebook": d.rectangle([W - 110 - rw - 8, y + 24, W - 110 + 8, y + 64], fill=p.t["acc"])
                    d.text((W - 110 - rw, y), right, font=fs, fill=p.t["acc"] if th != "notebook" else p.t["ink"])
                y += 120 if th != "notebook" else 128
            if s.get("note"): p.body([s["note"]], y + 30, 42, p.t["soft"])
        elif t == "item":
            fn = font("inter", 40, "Bold"); d.text((p.x0, 150), f"#{s['n']}", font=fn, fill=p.t["soft"])
            y = p.head([[s["title"], False]], 210, s.get("size", 92))
            if s.get("score"):
                fsc = font(p.t["head"], 150 if th != "notebook" else 190)
                d.text((p.x0, y + 4), s["score"], font=fsc, fill=p.t["acc"] if th != "notebook" else p.t["ink"]); y += int(fsc.size * 1.15)
            y = p.body(s.get("body", []), y + 10, 44)
            if s.get("image"): p.picture(s["image"], max(y + 30, 760), H - 330 - max(y + 30, 760))
        elif t == "study":
            y = p.head([[s["q"], False]], 160, s.get("size", 80))
            y = p.body(s.get("meta", []), y + 20, 46, p.t["soft"], "SemiBold")
            mx = max(v for _, v in s["bars"]); y += 50
            for i, (lab, v) in enumerate(s["bars"]):
                col = p.t["acc"] if i == 0 else (176, 180, 188)
                d.text((p.x0, y), lab, font=font("inter", 44, "SemiBold"), fill=p.t["ink"]); y += 66
                bw = int((W - p.x0 - 430) * v / mx); d.rounded_rectangle([p.x0, y, p.x0 + bw, y + 84], 18, fill=col)
                d.text((p.x0 + bw + 24, y - 6), f"+{v:g}{s.get('unit', '%')}", font=font("inter", 84, "Bold"), fill=col if i == 0 else p.t["soft"]); y += 140
            if s.get("label"): y = p.body([s["label"]], y - 10, 38, p.t["soft"])
            if s.get("caveat"): y = p.body([s["caveat"]], y + 20, 40)
            if s.get("cite"): p.body([s["cite"]], H - 470, 30, p.t["soft"], "Medium")
        elif t == "app":
            y = p.head(s["title"], 150, s.get("size", 80))
            if s.get("lines"): y = p.body(s["lines"], y + 10, 40, p.t["soft"])
            sh = Image.open(os.path.join(ROOT, s["shot"])).convert("RGB"); c = s.get("crop", [0, 0, 1, 1])
            sh = sh.crop((int(c[0] * sh.width), int(c[1] * sh.height), int(c[2] * sh.width), int(c[3] * sh.height)))
            top = y + 40; card_top = H - 330 - 260
            sh.thumbnail((720, card_top - top - 60), Image.LANCZOS)
            x = (W - sh.width) // 2; m = Image.new("L", sh.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0) + sh.size, 44, fill=255)
            d.rounded_rectangle([x - 14, top - 14, x + sh.width + 14, top + sh.height + 14], 56, fill=(28, 30, 32))
            p.img.paste(sh, (x, top), m)
            if s.get("example"):
                f = font("inter", 30, "Bold"); tw = d.textlength("example", font=f)
                d.rounded_rectangle([x + sh.width - tw - 40, top - 64, x + sh.width, top - 16], 12, fill=p.t["ink"]); d.text((x + sh.width - tw - 20, top - 60), "example", font=f, fill=p.t["bg"])
            paste_card(p.img, H - 330, "light", 900)
        elif t == "swap":   # {"type": "swap", "n": "1", "from": "donkey kicks", "to": "hip thrust", "img_from": path, "img_to": path, "body": [...]}
            fn = font("inter", 40, "Bold"); d.text((p.x0, 150), f"swap #{s['n']}", font=fn, fill=p.t["soft"])
            fh = font(p.t["head"], 72)
            d.text((p.x0, 210), s["from"], font=fh, fill=p.t["soft"]); tw = d.textlength(s["from"], font=fh)
            d.line([(p.x0, 258), (p.x0 + tw, 258)], fill=p.t["soft"], width=5)
            y = p.head([[s["to"], True]], 300, 84)
            y = p.body(s.get("body", []), y + 10, 44)
            top = max(y + 30, 760); hh = H - 330 - top
            if s.get("img_from") and s.get("img_to"):
                for i, (k, mark) in enumerate((("img_from", "✗"), ("img_to", "✓"))):
                    im = Image.open(os.path.join(ROOT, s[k])).convert("RGB"); im.thumbnail((450, hh), Image.LANCZOS)
                    x = 80 + i * 480 + (450 - im.width) // 2
                    if i == 0: im = Image.blend(im, Image.new("RGB", im.size, p.t["bg"]), 0.45)
                    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0) + im.size, 30, fill=255); p.img.paste(im, (x, top), m)
                    d.ellipse([x + 16, top + 16, x + 96, top + 96], fill=p.t["soft"] if i == 0 else p.t["acc"])
                    fm = font("inter", 52, "Bold"); d.text((x + 56 - d.textlength(mark, font=fm) / 2, top + 22), mark, font=fm, fill=(255, 255, 255))
            elif s.get("img_to"): p.picture(s["img_to"], top, hh)
        elif t == "text":
            y = p.head(s["title"], 200, s.get("size", 96))
            p.body(s.get("body", []), y + 30, s.get("body_size", 46))
        p.img.save(os.path.join(out, f"slide-{n:02d}.jpg"), quality=93); pages.append(p.img)
    sh = Image.new("RGB", (len(pages) * 290, 520), (30, 30, 30))
    for i, pg in enumerate(pages): sh.paste(pg.resize((281, 500)), (5 + i * 290, 10))
    sh.save(os.path.join(set_dir, "final", "contact-sheet.jpg"), quality=88)
    print(f"rendered {len(pages)} slides -> {set_dir}/final")


if __name__ == "__main__":
    render(sys.argv[1])
