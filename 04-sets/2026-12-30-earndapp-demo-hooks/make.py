"""@earndapp real-app demo, 5 hook versions (only the first 3 s change). Founder 29 Dec: "run this for us" (@milesdeutscher AI UGC roadmap, path 2 = own pages, own product; step 3 = 5+ versions by changing the first 3 seconds). Real screen recordings only, 0 credits.
python3 04-sets/2026-12-30-earndapp-demo-hooks/make.py"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
D = os.path.join(ROOT, "01-app/assets/demos"); B = os.path.join(HERE, "build"); F = os.path.join(HERE, "final")
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
LIME = (198, 255, 61, 255); TXT = (245, 244, 240, 255); BG = (11, 12, 13)
W, H = 1080, 1920
HOOKS = [  # (line, lime word)
    ("log your set without unlocking your phone.", "unlocking"),
    ("same weight for 3 months? here's the fix.", "3 months?"),
    ("every set has a number to beat.", "number to beat."),
    ("one tap. set logged. phone still locked.", "one tap."),
    ("stop typing your sets into notes.", "notes."),
]
LABELS = [(3.0, 8.0, "log it from the Lock Screen"), (8.0, 12.0, "your number to beat is already there"), (12.0, 14.0, "hit it. the weight goes up.")]
def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines
def card(text, lime, size, path, top=210, pad=True):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(BOLD, size)
    lines = wrap(d, text, f, W - 180); lh = int(size * 1.15); y = top
    box_h = lh * len(lines) + 70
    if pad: d.rounded_rectangle([60, y - 35, W - 60, y - 35 + box_h], 36, fill=(11, 12, 13, 225))
    for ln in lines:
        x = (W - d.textlength(ln, font=f)) / 2
        for word in ln.split(" "):
            col = LIME if word in lime.split(" ") else TXT
            d.text((x, y), word, font=f, fill=col); x += d.textlength(word + " ", font=f)
        y += lh
    im.save(path)
def label(text, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); f = ImageFont.truetype(SEMI, 50)
    tw = d.textlength(text, font=f); d.rounded_rectangle([(W - tw) / 2 - 34, 150, (W + tw) / 2 + 34, 240], 45, fill=(11, 12, 13, 230))
    d.text(((W - tw) / 2, 168), text, font=f, fill=TXT); im.save(path)
def endcard(path):
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(BOLD, 92); t1, t2 = "every set has a", "number to beat."
    d.text(((W - d.textlength(t1, font=f)) / 2, 520), t1, font=f, fill=TXT); d.text(((W - d.textlength(t2, font=f)) / 2, 630), t2, font=f, fill=LIME)
    c = Image.open(os.path.join(ROOT, "01-app/assets/app-store-card-dark.png")).convert("RGBA"); c.thumbnail((900, 600))
    im.paste(c, ((W - c.width) // 2, 860), c)
    f2 = ImageFont.truetype(SEMI, 52); t3 = "🔎 Search EARND Hypertrophy".replace("🔎 ", "")
    d.text(((W - d.textlength(t3, font=f2)) / 2, 860 + c.height + 60), t3, font=f2, fill=TXT); im.save(path)
os.makedirs(B, exist_ok=True); os.makedirs(F, exist_ok=True)
for i, (s, e, t) in enumerate(LABELS): label(t, f"{B}/label{i}.png")
endcard(f"{B}/end.png")
run = lambda c: subprocess.run(c, shell=True, check=True)
# body (same for every version): 3-14 s demo + 14-16 s end card, plus the 0-3 s background (the EARNED card)
run(f'ffmpeg -loglevel error -y -ss 10.7 -t 3 -i {D}/earned.mp4 -vf "fps=30,scale=780:1387,pad=1080:1920:150:520:color=0x0B0C0D,setsar=1" -an {B}/bg.mp4')
run(f'ffmpeg -loglevel error -y -t 5 -i {D}/lock-screen-tap.mp4 -ss 1.5 -t 4 -i {D}/one-tap.mp4 -ss 3.5 -t 2 -i {D}/earned.mp4 -loop 1 -t 2 -i {B}/end.png '
    f'-i {B}/label0.png -i {B}/label1.png -i {B}/label2.png -filter_complex '
    '"[0:v]fps=30,scale=1080:1920,setsar=1[a];[1:v]fps=30,scale=1080:1920,setsar=1[b];[2:v]fps=30,scale=1080:1920,setsar=1[c];[3:v]fps=30,scale=1080:1920,setsar=1[d];'
    '[a][4:v]overlay[a2];[b][5:v]overlay[b2];[c][6:v]overlay[c2];[a2][b2][c2][d]concat=n=4:v=1:a=0[v]" -map "[v]" -an -pix_fmt yuv420p '
    f'{B}/body.mp4')
music = os.path.join(ROOT, "04-sets/2026-12-04-earndapp-hero3-method/audio/music.mp3")
for k, (hook, lime) in enumerate(HOOKS, 1):
    card(hook, lime, 96, f"{B}/hook{k}.png")
    run(f'ffmpeg -loglevel error -y -i {B}/bg.mp4 -i {B}/hook{k}.png -i {B}/body.mp4 -stream_loop -1 -i "{music}" -filter_complex '
        '"[0:v][1:v]overlay,fps=30,setsar=1[h];[2:v]fps=30,setsar=1[bd];[h][bd]concat=n=2:v=1:a=0[v];[3:a]atrim=0:16,afade=t=out:st=15:d=1,volume=0.8[aud]" '
        f'-map "[v]" -map "[aud]" -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -t 16 -movflags +faststart {F}/hook-{k}.mp4')
print("ok")
