/* Ryo · 2 sets, not 5 (no junk volume). Prop: the bar + 5 set rows whose reps fall away. Brief: 2 hard sets, 4–8 reps, ~1 RIR, no junk volume. Rep numbers are a sample. */
(function () {
"use strict";
const { W, H, lerp, seg, ss, E, fade, clamp } = VK; const { C, caption, barbell, ruler, RX, chip, drawPose, ending } = RK;
const END = 27.6, TITLE = "2 sets not 5";
const REPS = [8, 7, 5, 4, 3];
const SUBS = [[0.4, 3.6, "5 sets of everything?", "5 sets"], [3.8, 8.0, "watch the reps.", "reps"], [8.2, 12.0, "sets 3, 4, 5: tired reps.", "tired reps"], [12.2, 15.8, "2 hard sets. 4–8 reps.", "2 hard sets"], [16.0, 19.8, "next week, beat them.", "beat them"]];
function rows(fr, t) {
  const a = fade(t, 3.8, 20.2, .3, .4); if (a <= 0) return;
  REPS.forEach((r0, i) => {
    const t0 = 4.0 + i * .7, k = E.out3(seg(t, t0, t0 + .5)); if (k <= 0) return;
    const junk = i >= 2, gone = junk ? ss(t, 12.2, 12.8) : 0, y = 640 + i * 110, kill = junk ? ss(t, 8.4 + (i - 2) * .3, 8.8 + (i - 2) * .3) : 0;
    const r = (i === 1 && t > 16.4) ? lerp(7, 8, E.outBack(seg(t, 16.4, 16.8))) : r0;
    const hot = !junk && t > 12.2, len = r / 8 * 500 * k;
    fr.g({ a: a * (1 - gone) }, () => {
      fr.text("SET " + (i + 1), 140, y, { font: "inter", size: 44, color: kill > .5 ? C.GREY : C.INK, align: "l" });
      fr.rect(330, y - 34, len, 68, { fill: hot ? C.YEL : (kill > .5 ? "#D8D9DC" : C.INK), r: 14 });
      fr.text(Math.round(r) + " reps", 330 + len + 24, y, { font: "inter", size: 40, color: kill > .5 ? C.GREY : C.INK, align: "l", a: k });
      if (kill > 0) fr.line(130, y, 130 + 860 * kill, y, { color: C.INK, w: 5 });
    });
    fr.sfx(t0, "tick", { pitch: 9 - i * 2 });
  });
  chip(fr, t, 9.0, 12.4, W / 2 + 120, 640 + 3 * 110, "JUNK", { size: 60 });
  if (t > 16.4 && t < 19.8) chip(fr, t, 16.5, 19.8, 290, 640 + 110 + 95, "+1 rep", { size: 44 });
  fr.sfx(9.0, "thud"); fr.sfx(12.3, "chord", { root: 5 }); fr.sfx(16.5, "tick", { pitch: 12 });
}
VK.film({ dur: END, theme: "flat", bloom: 0, grain: .025, meta: { title: TITLE },
  draw(fr, t) { fr.look.bgo = { color: "#FFFFFF" };
    barbell(fr, W / 2, 380, fade(t, 0, 20.2, .4, .4), 0, "100 kg");
    rows(fr, t); ending(fr, t, 20.0, END, "no junk volume."); caption(fr, t, SUBS); } });
})();
