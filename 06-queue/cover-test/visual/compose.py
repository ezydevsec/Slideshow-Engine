# Cover-visual mockups: generated figure + our title text, 1080x1440 (3:4, same as our slides)
from PIL import Image, ImageDraw, ImageFont
import sys, os
D = os.path.dirname(os.path.abspath(__file__)); W, H = 1080, 1440
FB = '/usr/share/fonts/opentype/inter/Inter-Black.otf'; FI = '/usr/share/fonts/opentype/inter/Inter-Italic.otf'
def fit(img, bg):
    c = Image.new('RGB', (W, H), bg); im = img.convert('RGB').resize((W, int(W * img.height / img.width)))
    c.paste(im, (0, H - im.height)); return c
def centre(d, y, txt, f, fill):
    w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=fill)
def earndapp(name):
    c = fit(Image.open(f'{D}/earndapp-{name}.png'), '#0B0C0D'); d = ImageDraw.Draw(c)
    centre(d, 110, 'how to build the', ImageFont.truetype(FB, 92), '#F5F4F0')
    centre(d, 215, 'perfect leg day', ImageFont.truetype(FB, 104), '#C6FF3D')
    centre(d, 340, '(pick 1 exercise per slide → your full workout)', ImageFont.truetype(FI, 34), '#8A8E92')
    c.save(f'{D}/mock-earndapp-{name}.jpg', quality=90)
def ryo(name):
    c = fit(Image.open(f'{D}/ryo-{name}.png'), '#FFFFFF'); d = ImageDraw.Draw(c)
    centre(d, 100, 'your whole body', ImageFont.truetype(FB, 96), '#111111')
    f = ImageFont.truetype(FB, 112); t = 'in 8 exercises.'; w = d.textlength(t, font=f)
    d.rectangle(((W - w) / 2 - 18, 212, (W + w) / 2 + 18, 350), fill='#FFD60A'); centre(d, 218, t, f, '#111111')
    centre(d, 372, 'screenshot this.', ImageFont.truetype(FI, 38), '#5C6165')
    c.save(f'{D}/mock-ryo-{name}.jpg', quality=90)
for n in ('b-glow', 'c-split'): earndapp(n); ryo(n)
