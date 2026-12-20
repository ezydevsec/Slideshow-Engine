/* Ryo · same 6 reps for months. Prop: a lined log page that repeats itself, then the target line. Approved: "Know exactly what to lift on every set." Numbers are a sample. */
(function () {
"use strict";
const { W, H, lerp, seg, ss, E, fade, clamp } = VK; const { C, caption, barbell, ruler, RX, chip, drawPose, ending } = RK;
const END = 27.8, TITLE = "same six reps";
const DATES = ["3 nov", "10 nov", "17 nov", "24 nov", "1 dec", "8 dec", "15 dec"];
const SUBS = [[0.4, 3.6, "your log, every week:", "your log"], [3.8, 7.4, "80 × 6. again. and again.", "again"], [7.6, 11.4, "a log you don't use isn't a plan.", "a plan"], [11.6, 16.0, "the next set needs a target.", "a target"], [16.2, 20.6, "both sets hit 8? the weight goes up.", "goes up"]];
function page(fr, t) {
  const a = fade(t, 0.2, 20.8, .4, .4); if (a <= 0) return;
  const x0 = 110, x1 = W - 110, y0 = 300, dim = ss(t, 7.8, 8.4), lift = E.io3(seg(t, 11.6, 12.4));
  fr.g({ a }, () => {
    fr.rect(x0, y0, x1 - x0, 900, { fill: C.CARD, r: 28 });
    fr.text("BENCH PRESS", x0 + 50, y0 + 70, { font: "inter", size: 44, color: C.INK, align: "l" });
    DATES.forEach((d, i) => { const k = E.out3(seg(t, .6 + i * .45, .9 + i * .45)); if (k <= 0) return; const y = y0 + 170 + i * 92 - lift * 92 * 2;
      if (y < y0 + 120) return;
      fr.g({ a: k * (1 - .6 * dim) }, () => { fr.text(d, x0 + 50, y, { font: "interb", size: 38, color: C.GREY, align: "l" }); fr.text("80 kg × 6", x1 - 50, y, { font: "inter", size: 46, color: C.INK, align: "r" }); fr.line(x0 + 40, y + 40, x1 - 40, y + 40, { color: C.LINE, w: 2 }); });
      fr.sfx(.6 + i * .45, "tick", { pitch: 3 }); });
    if (t > 11.8) { const k = E.outBack(seg(t, 12.2, 12.7)), y = y0 + 170 + 5 * 92;
      fr.g({ a: k }, () => { fr.rect(x0 + 30, y - 52, x1 - x0 - 60, 104, { fill: C.YEL, r: 20 }); fr.text("today: 80 kg × 7", W / 2, y, { font: "inter", size: 52, color: C.INK }); });
      fr.sfx(12.2, "chord", { root: 5 }); }
    if (t > 16.4) { const k = E.outBack(seg(t, 16.6, 17.1)), y = y0 + 170 + 6 * 92 + 20;
      fr.g({ a: k }, () => { fr.text("8 + 8 →  82.5 kg", W / 2, y, { font: "inter", size: 52, color: C.INK }); }); fr.sfx(16.6, "thud"); }
  });
}
VK.film({ dur: END, theme: "flat", bloom: 0, grain: .025, meta: { title: TITLE },
  draw(fr, t) { fr.look.bgo = { color: "#FFFFFF" }; page(fr, t); ending(fr, t, 20.8, END, "a target on every set."); caption(fr, t, SUBS); } });
})();
