/* Ryo · rest 3 minutes. Prop: a rest timer + the rep ruler with set 1 / set 2 pins. Brief: 3 min between working sets on every exercise. Rushed-rest reps are illustrative (no study number on screen). */
(function () {
"use strict";
const { W, H, lerp, seg, ss, E, fade, clamp } = VK; const { C, caption, barbell, ruler, RX, chip, drawPose, ending } = RK;
const END = 30.0, TITLE = "rest 3 minutes";
const SUBS = [[0.4, 3.4, "how long between sets?", "how long"], [3.6, 6.6, "set 1: 8 reps.", "8 reps"], [6.8, 10.8, "rest 60 seconds…", "60 seconds"], [11.0, 14.2, "set 2 falls apart.", "falls apart"], [14.4, 19.6, "rest 3 minutes.", "3 minutes"], [19.8, 23.0, "2 real sets. not 1 and a half.", "2 real sets"]];
function timer(fr, t) {
  const a = fade(t, 0.2, 23.2, .4, .4); if (a <= 0) return;
  const cx = W / 2, cy = 500, r = 180;
  let secs = 0, max = 180;
  if (t >= 7.0 && t < 14.4) { secs = 60 * E.io3(seg(t, 7.0, 9.2)); max = 60; }
  if (t >= 14.4) { secs = 180 * E.io3(seg(t, 14.6, 17.8)); max = 180; }
  fr.g({ a }, () => {
    fr.circle(cx, cy, r, { color: C.LINE, w: 30 });
    if (secs > 0) fr.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * secs / max, { color: C.YEL, w: 30 });
    const s = Math.round(secs), txt = Math.floor(s / 60) + ":" + String(s % 60).padStart(2, "0");
    fr.text(txt, cx, cy + 4, { font: "inter", size: 120, color: C.INK });
    fr.text("REST", cx, cy + 100, { font: "interb", size: 30, color: C.GREY, track: 8 });
  });
  fr.sfx(9.2, "tick", { pitch: 0 }); fr.sfx(17.8, "chord", { root: 5 });
}
function pins(t) {
  const p = [];
  if (t > 3.6) p.push([8, "SET 1", false]);
  if (t > 9.6 && t < 14.4) p.push([lerp(8, 5, E.out3(seg(t, 9.6, 10.4))), "SET 2", false]);
  if (t > 18.0) p.push([lerp(5, 8, E.outBack(seg(t, 18.0, 18.6))), "SET 2", true]);
  return p;
}
VK.film({ dur: END, theme: "flat", bloom: 0, grain: .025, meta: { title: TITLE },
  draw(fr, t) { fr.look.bgo = { color: "#FFFFFF" };
    timer(fr, t); ruler(fr, fade(t, 3.4, 23.2, .4, .4), pins(t), { y: 1060 });
    fr.sfx(9.7, "thud"); ending(fr, t, 23.0, END, "rest 3 minutes."); caption(fr, t, SUBS, { y: 1360 }); } });
})();
