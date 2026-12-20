"""One-page plan PDF sent by the IG comment-to-DM ("comment PLAN"). Brand: #0B0C0D, Inter, one lime accent per block."""
import os
from PIL import Image, ImageDraw, ImageFont
W, H = 1240, 1754
BG, INK, SOFT, LIME, CARD, STROKE = (11,12,13), (245,244,240), (138,142,146), (198,255,61), (28,30,32), (42,45,48)
B = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"; S = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"; R = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
F = lambda p, s: ImageFont.truetype(p, s)
im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im); M = 80
d.text((M, 70), "EARND", font=F(B, 34), fill=INK)
d.text((M, 120), "The 4-day Upper / Lower plan", font=F(B, 64), fill=INK)
d.text((M, 205), "2 hard sets of 4–8 on every exercise · 3 min rest · ~1 rep in reserve", font=F(S, 28), fill=SOFT)
d.text((M, 255), "Mon Upper A · Tue Lower A · Wed rest · Thu Upper B · Fri Lower B · Sat–Sun rest", font=F(S, 26), fill=INK)
days = [("Upper A", ["Machine chest press", "Wide-grip pulldown", "Chest-supported row", "Lateral raise", "Preacher curl", "Triceps pushdown"]),
        ("Lower A", ["Calf press (3–5 s stretch)", "Seated leg curl", "Leg extension", "Adductor machine", "Hip thrust"]),
        ("Upper B", ["Machine shoulder press", "Pullover", "Shrug", "Pec deck", "Bayesian curl", "Overhead triceps extension"]),
        ("Lower B", ["Calf press (3–5 s stretch)", "Single-leg curl", "Single-leg extension", "Romanian deadlift", "Pendulum / hack squat"])]
cw, ch, gap, y0 = (W - 2*M - 40)//2, 400, 40, 330
for i, (name, ex) in enumerate(days):
    x = M + (i % 2) * (cw + gap); y = y0 + (i // 2) * (ch + 30)
    d.rounded_rectangle([x, y, x+cw, y+ch], 24, fill=CARD, outline=STROKE, width=2)
    d.text((x+32, y+28), name, font=F(B, 40), fill=INK)
    d.text((x+cw-32, y+40), "2 × 4–8", font=F(S, 26), fill=SOFT, anchor="ra")
    for j, e in enumerate(ex):
        d.text((x+32, y+100+j*46), f"{j+1}.  {e}", font=F(R, 27), fill=INK)
y = y0 + 2*(ch+30) + 10
d.text((M, y), "The rule: double progression", font=F(B, 40), fill=INK); y += 62
rule = ["Keep the weight. Add reps, set by set.",
        "Every set hits 8 clean reps → add weight.",
        "The new weight puts you back near 4–5. Build to 8 again.",
        "If the extra weight breaks your form, you haven't earned it yet."]
for r in rule:
    d.text((M, y), "•  " + r, font=F(R, 29), fill=INK); y += 46
y += 20
d.text((M, y), "Week 0: one practice week to find your starting weights.  Warm-ups: 45–60 s rest, not counted.", font=F(S, 23), fill=SOFT)
d.rounded_rectangle([M, H-230, W-M, H-80], 24, fill=CARD, outline=STROKE, width=2)
d.text((M+36, H-205), "Want the weight for every set worked out for you?", font=F(S, 30), fill=INK)
d.text((M+36, H-150), "Search EARND Hypertrophy on the App Store", font=F(B, 36), fill=LIME)
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "earnd-4-day-plan.pdf"), "PDF", resolution=150)
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "earnd-4-day-plan.png"))
