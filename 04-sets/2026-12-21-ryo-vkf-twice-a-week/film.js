/* Ryo · every muscle twice a week. Prop: the week grid (Upper A, Lower A, rest, Upper B, Lower B, rest, rest) and the muscles lighting up on their 2 days. Brief: Upper/Lower 4 days, each muscle twice a week, 2 hard sets per exercise. */
(function () {
"use strict";
const { W, H, lerp, seg, ss, E, fade, clamp } = VK; const { C, caption, barbell, ruler, RX, chip, drawPose, ending } = RK;
const END = 24.4, TITLE = "twice a week";
const DAYS = ["M", "T", "W", "T", "F", "S", "S"], TAGS = ["UPPER A", "LOWER A", "REST", "UPPER B", "LOWER B", "REST", "REST"];
const MUS = [["chest", 0], ["back", 0], ["shoulders", 0], ["arms", 0], ["quads", 1], ["hamstrings", 1], ["glutes", 1], ["calves", 1]];
const SUBS = [[0.4, 3.4, "how often per muscle?", "how often"], [3.6, 7.8, "4 days: upper, lower, rest, upper, lower.", "4 days"], [8.0, 12.8, "every muscle, twice a week.", "twice a week"], [13.0, 16.8, "2 hard sets each time. done.", "2 hard sets"]];
const LX = 330, CW = (W - 60 - LX) / 7, cx = d => LX + CW * (d + .5);
function grid(fr, t) {
  const a = fade(t, 0.3, 17.2, .4, .4); if (a <= 0) return;
  fr.g({ a }, () => {
    DAYS.forEach((d, i) => fr.text(d, cx(i), 470, { font: "inter", size: 52, color: C.INK }));
    TAGS.forEach((tg, i) => { const k = E.out3(seg(t, 3.8 + i * .35, 4.2 + i * .35)); if (k <= 0) return; const rest = tg === "REST";
      fr.g({ a: k }, () => { fr.rect(cx(i) - CW / 2 + 6, 510, CW - 12, 120, { fill: rest ? C.CARD : C.INK, r: 14 });
        tg.split(" ").forEach((w, j) => fr.text(w, cx(i), 548 + j * 42, { font: "inter", size: rest ? 19 : 21, color: rest ? C.GREY : "#FFFFFF" })); });
      fr.sfx(3.8 + i * .35, "tick", { pitch: rest ? 0 : 5 }); });
    MUS.forEach(([m, low], r) => { const y = 700 + r * 68;
      fr.text(m, 60, y, { font: "interb", size: 38, color: C.INK, align: "l", a: ss(t, 7.6, 8.2) });
      fr.line(60, y + 32, W - 60, y + 32, { color: C.LINE, w: 2, a: ss(t, 7.6, 8.2) });
      (low ? [1, 4] : [0, 3]).forEach((d, j) => { const t0 = 8.3 + r * .18 + j * .9, k = E.outBack(seg(t, t0, t0 + .3)); if (k <= 0) return;
        fr.circle(cx(d), y, 22 * k, { fill: C.YEL, color: C.INK, w: 4 }); if (j === 0) fr.sfx(t0, "tick", { pitch: 7 + (r % 4) }); }); });
  });
  fr.sfx(13.0, "chord", { root: 5 });
}
VK.film({ dur: END, theme: "flat", bloom: 0, grain: .025, meta: { title: TITLE },
  draw(fr, t) { fr.look.bgo = { color: "#FFFFFF" }; grid(fr, t); ending(fr, t, 17.0, END, "upper / lower."); caption(fr, t, SUBS); } });
})();
