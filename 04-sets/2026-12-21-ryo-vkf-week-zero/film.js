/* Ryo · week 0. Prop: the bar changing weight + the rep ruler with one pin. Brief: Week 0 practice week to find starting weights; 4–8 lane. Weights/reps are a sample. */
(function () {
"use strict";
const { W, H, lerp, seg, ss, E, fade, clamp } = VK; const { C, caption, barbell, ruler, RX, chip, drawPose, ending } = RK;
const END = 31.2, TITLE = "week 0";
const SUBS = [[0.4, 3.4, "don't know your starting weight?", "starting weight"], [3.6, 6.8, "week 0 is practice.", "week 0"], [7.0, 11.4, "60 kg: 12 reps. too light.", "too light"], [11.6, 16.0, "85 kg: 3 reps. too heavy.", "too heavy"], [16.2, 20.6, "72.5 kg: 6 reps. in the lane.", "in the lane"], [20.8, 24.0, "that's where week 1 starts.", "week 1"]];
function state(t) {   // [label, plates, extra, reps, hot]
  if (t < 11.6) return ["60 kg", 1, 0, t < 7.4 ? 0 : lerp(1, 12, E.out3(seg(t, 7.4, 8.6))), false];
  if (t < 16.2) return ["85 kg", 3, 0, lerp(12, 3, E.out3(seg(t, 11.9, 12.8))), false];
  return ["72.5 kg", 2, 1, lerp(3, 6, E.outBack(seg(t, 16.5, 17.2))), t > 17.2];
}
VK.film({ dur: END, theme: "flat", bloom: 0, grain: .025, meta: { title: TITLE },
  draw(fr, t) { fr.look.bgo = { color: "#FFFFFF" };
    const [lab, n, ex, reps, hot] = state(t), a = fade(t, 0, 24.2, .4, .4);
    barbell(fr, W / 2, 380, a, ex * ss(t, 16.2, 16.6), lab, { plates: n });
    if (reps > 0) ruler(fr, a * ss(t, 7.0, 7.4), [[reps, "TRY", hot]]);
    chip(fr, t, 8.8, 11.5, W / 2, 700, "too light", { fill: C.CARD, size: 48 });
    chip(fr, t, 13.0, 16.1, W / 2, 700, "too heavy", { fill: C.CARD, size: 48 });
    chip(fr, t, 17.3, 24.0, W / 2, 700, "start here", { size: 48 });
    fr.sfx(7.1, "thud"); fr.sfx(11.7, "thud"); fr.sfx(16.3, "thud"); fr.sfx(17.3, "chord", { root: 5 });
    ending(fr, t, 24.0, END, "week 0."); caption(fr, t, SUBS); } });
})();
