/* Ryo · calves first. Prop: the Lower A list (programme.md: Calf Press · Seated Leg Curl · Leg Extension · Adductor Machine · Hip Thrust) and a 3–5 s pause timer on Ryo's calf raise. Brief: calves first on lower days, 3–5 s stretch. */
(function () {
"use strict";
const { W, H, lerp, seg, ss, E, fade, clamp } = VK; const { C, caption, barbell, ruler, RX, chip, drawPose, ending } = RK;
const END = 27.8, TITLE = "calves first";
const EX = ["seated leg curl", "leg extension", "adductor machine", "hip thrust", "calf press"];
const SUBS = [[0.4, 3.4, "calves always last?", "last"], [3.6, 7.4, "tired. bouncing. rushed.", "bouncing"], [7.6, 11.4, "on lower days: calves first.", "calves first"], [11.6, 17.0, "pause 3–5 s at the bottom.", "3–5 s"], [17.2, 20.6, "2 sets. 4–8 reps. same rule.", "same rule"]];
function list(fr, t) {
  const a = fade(t, 0.2, 11.8, .4, .4); if (a <= 0) return;
  fr.g({ a }, () => {
    fr.text("LOWER A", W / 2, 430, { font: "inter", size: 64, color: C.INK });
    const mv = E.io3(seg(t, 7.8, 8.8));
    EX.forEach((e, i) => { const calf = i === 4, slot = calf ? lerp(4, 0, mv) : i + mv, y = 560 + slot * 120, k = E.out3(seg(t, .4 + i * .2, .8 + i * .2));
      fr.g({ a: k }, () => { fr.rect(130, y - 48, W - 260, 96, { fill: calf && mv > .5 ? C.YEL : C.CARD, r: 20 });
        fr.text((Math.round(slot) + 1) + "", 180, y, { font: "inter", size: 40, color: C.GREY });
        fr.text(e, 240, y, { font: "inter", size: 44, color: C.INK, align: "l" });
        if (calf && t > 3.8 && t < 7.6) fr.text("tired", W - 170, y, { font: "interb", size: 34, color: C.GREY, align: "r", a: ss(t, 3.8, 4.2) }); });
    });
  });
  fr.sfx(7.9, "rise", { dur: .8 }); fr.sfx(8.8, "chord", { root: 5 });
}
function pause(fr, t) {
  const a = fade(t, 11.4, 20.8, .4, .4); if (a <= 0) return;
  /* the foot on a step, side view: ball of the foot on the edge, heel drops below it and holds (the stretch), then rises */
  const cyc = (t - 11.8) % 4.6, down = t < 11.8 ? 0 : (cyc < .4 ? E.io3(cyc / .4) : cyc < 4.3 ? 1 : 1 - E.io3((cyc - 4.3) / .3));
  const s = clamp((cyc - .4) / 3.9, 0, 1) * 4 * (t > 11.8 ? 1 : 0), ang = lerp(-.32, .42, down), px = 470, py = 960;
  const heel = [px - 230 * Math.cos(ang), py + 230 * Math.sin(ang)], ankle = [px - 170 * Math.cos(ang), py + 170 * Math.sin(ang) - 40];
  fr.g({ a }, () => {
    fr.rect(px - 10, py + 27, 300, 200, { fill: "#C9CBD0", r: 10 });                       // the step
    fr.line(ankle[0], ankle[1], ankle[0] + 20, ankle[1] - 430, { color: C.INK, w: 74, cap: "round" });   // shin
    fr.line(ankle[0] + 18, ankle[1] - 250, ankle[0] - 22, ankle[1] - 120, { color: C.YEL, w: 46, cap: "round", a: .9 * down });   // calf, lit in the stretch
    fr.poly([heel, [px + 60, py], [px + 60, py - 4]], { color: C.INK, w: 54, cap: "round" });   // foot
    fr.text(down > .6 ? "STRETCH" : "", heel[0] - 10, heel[1] + 80, { font: "inter", size: 36, color: C.INK });
  });
  const cx = 820, cy = 640, r = 150;
  fr.g({ a }, () => {
    fr.circle(cx, cy, r, { color: C.LINE, w: 26 });
    if (t > 11.8) fr.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + 2 * Math.PI * s / 5, { color: C.YEL, w: 26 });
    fr.text((t > 11.8 ? s : 0).toFixed(1) + " s", cx, cy, { font: "inter", size: 78, color: C.INK });
    fr.text("PAUSE AT THE BOTTOM", cx, cy + r + 70, { font: "interb", size: 28, color: C.GREY, track: 5 });
  });
  for (let k = 0; k < 2; k++) fr.sfx(11.8 + k * 4.6 + 4.3, "tick", { pitch: 9 });
}
VK.film({ dur: END, theme: "flat", bloom: 0, grain: .025, meta: { title: TITLE },
  draw(fr, t) { fr.look.bgo = { color: "#FFFFFF" }; list(fr, t); pause(fr, t); ending(fr, t, 20.8, END, "calves first."); caption(fr, t, SUBS); } });
})();
