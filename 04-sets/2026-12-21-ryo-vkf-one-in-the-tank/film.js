/* Ryo · 1 rep in the tank. Prop: the bar that moves on every rep + 8 blocks = the reps in you; 7 drain, 1 stays lit. Brief: ~1 rep in reserve, not to failure. */
(function () {
"use strict";
const { W, H, lerp, seg, ss, E, fade, clamp } = VK; const { C, caption, barbell, ruler, RX, chip, drawPose, ending } = RK;
const END = 27.6, TITLE = "1 in the tank";
const SUBS = [[0.4, 3.4, "every set to failure?", "failure"], [3.6, 7.2, "say you have 8 reps in you.", "8 reps"], [7.4, 12.6, "do 7. stop.", "stop"], [12.8, 16.4, "leave 1 in the tank.", "1 in the tank"], [16.6, 20.4, "hard enough to count. fresh enough for set 2.", "set 2"]];
const repT = i => 7.7 + i * .6;     // rep i (0..6) done at this time
function tank(fr, t) {
  const a = fade(t, 3.6, 20.6, .3, .4); if (a <= 0) return;
  const bw = 100, gap = 14, x0 = (W - (8 * bw + 7 * gap)) / 2, y = 700;
  fr.text("REPS IN YOU", W / 2, y - 130, { font: "interb", size: 34, color: C.GREY, track: 6, a });
  for (let i = 0; i < 8; i++) {
    const on = E.out3(seg(t, 3.9 + i * .12, 4.3 + i * .12)), used = i < 7 ? ss(t, repT(i), repT(i) + .2) : 0, x = x0 + i * (bw + gap);
    fr.g({ a: a * on }, () => {
      const last = i === 7 && t > 12.8, pulse = last ? .5 + .5 * Math.sin((t - 12.8) * 6) : 0;
      fr.rect(x, y - 80, bw, 160, { fill: used > .5 ? "#FFFFFF" : (last ? C.YEL : C.INK), r: 18 });
      fr.rect(x, y - 80, bw, 160, { color: C.INK, w: 5, r: 18 });
      if (last) fr.rect(x - 10, y - 90, bw + 20, 180, { color: C.YEL, w: 6 + 6 * pulse, r: 24 });
      if (used > .5) fr.text(String(i + 1), x + bw / 2, y, { font: "inter", size: 48, color: C.GREY });
    });
    if (i < 7) fr.sfx(repT(i), "tick", { pitch: 2 + i });
  }
  const done = [0, 1, 2, 3, 4, 5, 6].filter(i => t >= repT(i)).length;
  if (t > 7.6 && t < 12.6) fr.text("REP " + Math.max(1, done), W / 2, 920, { font: "inter", size: 96, color: C.INK, a: fade(t, 7.6, 12.6, .2, .3) });
  fr.sfx(12.9, "bloom");
}
function barY(t) { for (let i = 0; i < 7; i++) { const k = seg(t, repT(i) - .5, repT(i)); if (k > 0 && k < 1) return -60 * Math.sin(k * Math.PI); } return 0; }
VK.film({ dur: END, theme: "flat", bloom: 0, grain: .025, meta: { title: TITLE },
  draw(fr, t) { fr.look.bgo = { color: "#FFFFFF" };
    barbell(fr, W / 2, 360 + barY(t), fade(t, 0, 20.6, .4, .4), 0, "100 kg");
    tank(fr, t); ending(fr, t, 20.4, END, "1 rep in reserve."); caption(fr, t, SUBS); } });
})();
