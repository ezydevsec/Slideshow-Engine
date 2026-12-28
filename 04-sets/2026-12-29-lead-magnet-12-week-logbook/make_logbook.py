"""Lead magnet: "The 12-Week Logbook" (A4, printable). Hormozi $100M Leads: solve one narrow problem
(what to write down, when to add weight) and reveal the next one (528 sets to log by hand) -> EARND.
Rebuild: python3 make_logbook.py"""
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os
FD = "/usr/share/fonts/opentype/inter/"
# reportlab needs TrueType outlines; Inter OTF is CFF, so fall back to bundled TTFs if present
def font(name, files):
    for f in files:
        if os.path.exists(f):
            try: pdfmetrics.registerFont(TTFont(name, f)); return name
            except Exception: pass
    return None
B = font("B", [os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts/Inter-Bold.ttf")]) or "Helvetica-Bold"
R = font("R", [os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts/Inter-Regular.ttf")]) or "Helvetica"
W, H = A4; M = 40
INK, SOFT, LINE, LIME, DARK = (0.04, 0.05, 0.05), (0.45, 0.47, 0.49), (0.80, 0.81, 0.82), (198/255, 1, 61/255), (11/255, 12/255, 13/255)
DAYS = [("Upper A", ["Machine chest press", "Wide / neutral pulldown", "Chest-supported row", "Y-raise / lateral raise", "Preacher curl", "Poliquin pushdown"]),
        ("Lower A", ["Calf press (3–5 s stretch)", "Seated leg curl", "Leg extension", "Adductor machine", "Hip thrust"]),
        ("Upper B", ["Machine shoulder press", "Machine / cable pullover", "Shrug", "Pec deck / cable fly", "Bayesian / hammer curl", "Triceps extension"]),
        ("Lower B", ["Calf press (3–5 s stretch)", "Single-leg curl", "Single-leg extension", "Romanian deadlift", "Pendulum / hack squat"])]
NSETS = sum(len(e) for _, e in DAYS) * 2 * 12
c = canvas.Canvas("earnd-12-week-logbook.pdf", pagesize=A4)
c.setTitle("The 12-Week Logbook · EARND")
def col(rgb, fill=True): (c.setFillColorRGB if fill else c.setStrokeColorRGB)(*rgb)
def txt(x, y, s, f=R, size=11, rgb=INK, right=False):
    col(rgb); c.setFont(f, size); (c.drawRightString if right else c.drawString)(x, y, s)
def hl(x, y, s, size):  # lime highlight behind text
    w = c.stringWidth(s, B, size); col(LIME); c.rect(x - 6, y - size * 0.25, w + 12, size * 1.15, fill=1, stroke=0); txt(x, y, s, B, size, DARK)
def footer(n):
    txt(M, 24, "EARND · Earn every kilo.", B, 9, SOFT); txt(W - M, 24, str(n), R, 9, SOFT, right=True)
# 1 cover
col(DARK); c.rect(0, 0, W, H, fill=1, stroke=0)
txt(M, H - 70, "EARND", B, 18, (0.96, 0.96, 0.94))
txt(M, H - 260, "The 12-Week", B, 54, (0.96, 0.96, 0.94)); txt(M, H - 322, "Logbook", B, 54, (0.96, 0.96, 0.94))
txt(M, H - 372, "Upper / Lower · 4 days · 2 hard sets · 4–8 reps", R, 15, (0.54, 0.56, 0.57))
hl(M + 6, H - 460, "write every set. beat last week.", 24)
txt(M, 120, "Print it, or fill it in on your phone.", R, 12, (0.54, 0.56, 0.57))
txt(M, 100, "Week 0 to find your weights, then 12 weeks of the same plan.", R, 12, (0.54, 0.56, 0.57))
c.showPage()
# 2 how it works
txt(M, H - 70, "How it works", B, 30)
y = H - 120
for name, ex in DAYS:
    txt(M, y, name, B, 13); line = ""
    for e in ex:
        t = (line + " · " + e) if line else e
        if c.stringWidth(t, R, 9.5) > W - M - (M + 90): txt(M + 90, y, line, R, 9.5, SOFT); y -= 14; line = e
        else: line = t
    txt(M + 90, y, line, R, 9.5, SOFT); y -= 22
txt(M, y - 4, "Week: Upper A · Lower A · rest · Upper B · Lower B · rest · rest. Training 2–3 days a week? The order just rolls on.", R, 9.5, SOFT)
y -= 50
txt(M, y, "Week 0: find your weights", B, 18); y -= 24
for s in ["Pick a weight you can do for at least 4 clean reps, full range.", "Do 2 working sets. Warm up as needed (warm-ups aren't written down).",
          "Rest 2–3 minutes between working sets. Stop about 1 rep before failure.", "Write what you did. That's your starting line for week 1."]:
    txt(M + 12, y, "•  " + s, R, 11); y -= 19
y -= 22
txt(M, y, "The rule: double progression", B, 18); y -= 24
for s in ["Keep the weight. Add reps, set by set (4 → 5 → 6 …).", "Both sets hit 8 clean reps → tick the box. Next week, add the smallest jump.",
          "The new weight puts you back near 4–5 reps. Build to 8 again.", "Form breaks at the new weight? You haven't earned it yet. Stay."]:
    txt(M + 12, y, "•  " + s, R, 11); y -= 19
y -= 22
txt(M, y, "How to fill in a row", B, 18); y -= 30
def row(y, name, a="", b="", tick=False, sample=False):
    txt(M, y, name, R, 9.5)
    for k, (bx, val) in enumerate([(250, a), (390, b)]):
        col(LINE, False); c.setLineWidth(0.8); c.rect(bx, y - 5, 58, 17, fill=0); c.rect(bx + 76, y - 5, 40, 17, fill=0)
        txt(bx + 64, y, "×", R, 10, SOFT)
        if val: kg, r = val.split("x"); txt(bx + 6, y, kg + " kg", B, 9.5); txt(bx + 82, y, r, B, 9.5)
    col(LINE, False); c.rect(W - M - 17, y - 5, 17, 17, fill=0)
    if tick: col(LIME); c.rect(W - M - 15, y - 3, 13, 13, fill=1, stroke=0); txt(W - M - 13, y, "✓" if B != "Helvetica-Bold" else "x", B, 10, DARK)
txt(250, y + 18, "SET 1   kg × reps", B, 8, SOFT); txt(390, y + 18, "SET 2   kg × reps", B, 8, SOFT); txt(W - M, y + 18, "8 + 8", B, 8, SOFT, right=True)
row(y, "Week 3 · Machine chest press", "60x8", "60x7"); y -= 24
row(y, "Week 4 · Machine chest press", "60x8", "60x8", tick=True); y -= 24
row(y, "Week 5 · Machine chest press", "62.5x5", "62.5x5"); y -= 30
txt(M, y, "Week 4 hit 8 + 8, so week 5 goes up 2.5 kg and drops back to 5 reps. That's earned.", R, 10, SOFT)
footer(2); c.showPage()
# 3-14 weeks
for wk in range(1, 13):
    txt(M, H - 62, f"Week {wk}", B, 28); txt(W - M, H - 58, "2 × 4–8 · 2–3 min rest · ~1 rep left", R, 10, SOFT, right=True)
    y = H - 100
    for name, ex in DAYS:
        y -= 10; col(LIME); c.rect(M, y - 4, 4, 16, fill=1, stroke=0); txt(M + 12, y, name, B, 13)
        txt(250, y, "SET 1   kg × reps", B, 7.5, SOFT); txt(390, y, "SET 2   kg × reps", B, 7.5, SOFT); txt(W - M, y, "8 + 8", B, 7.5, SOFT, right=True)
        y -= 24
        for e in ex: row(y, e); y -= 23
    footer(wk + 2); c.showPage()
# 15 compare + bridge
txt(M, H - 70, "Week 1 vs week 12", B, 30); txt(M, H - 96, "Top set on each exercise. This is where you see it.", R, 11, SOFT)
y = H - 130; txt(330, y, "WEEK 1", B, 8, SOFT); txt(440, y, "WEEK 12", B, 8, SOFT); y -= 22
for name, ex in DAYS:
    for e in ex:
        txt(M, y, e, R, 9.5); col(LINE, False); c.setLineWidth(0.8); c.rect(330, y - 5, 80, 15, fill=0); c.rect(440, y - 5, 80, 15, fill=0); y -= 19
y -= 26
col(DARK); c.roundRect(M, 40, W - 2 * M, y - 40, 14, fill=1, stroke=0)
yy = y - 40
txt(M + 24, yy, f"That's {NSETS} sets to write down, look up and compare.", B, 15, (0.96, 0.96, 0.94)); yy -= 26
for s in ["EARND does it for you:", "· shows the weight and reps to beat on every set", "· logs a set in one tap, even from your Lock Screen",
          "· adds weight only when you've earned it"]:
    txt(M + 24, yy, s, R, 11.5, (0.96, 0.96, 0.94)); yy -= 19
yy -= 8; hl(M + 30, yy, "Search EARND Hypertrophy on the App Store", 13)
c.showPage(); c.save(); print("pages written, sets:", NSETS, "font:", B)
