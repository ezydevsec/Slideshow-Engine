/* Ryo · missed a day? Prop: the week of day cards + the queue of sessions. Brief: the sessions run in a fixed sequence; 2–3 days a week works because it rolls on; never "move it / reschedule". */
(function () {
"use strict";
const { W, H, lerp, seg, ss, E, fade, clamp } = VK; const { C, caption, barbell, ruler, RX, chip, drawPose, ending } = RK;
const END = 29.2, TITLE = "missed a day";
const D = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"], PLAN = ["UPPER A", "LOWER A", "", "UPPER B", "LOWER B", "", ""];
const SUBS = [[0.4, 3.4, "missed monday?", "monday"], [3.6, 7.8, "most plans: the week is wrecked.", "wrecked"], [8.0, 12.6, "here, nothing is tied to a day.", "nothing"], [12.8, 18.0, "you train, you do the next session.", "next session"], [18.2, 22.0, "2 days a week or 4. same order.", "same order"]];
const CW = 136, GAP = 8, X0 = (W - (7 * CW + 6 * GAP)) / 2, cx = i => X0 + i * (CW + GAP) + CW / 2, CY = 820;
const QUEUE = ["UPPER A", "LOWER A", "UPPER B", "LOWER B"], DROP = [[1, 13.2], [3, 14.6], [5, 16.0]];   // trained Tue, Thu, Sat
function card(fr, i, txt, o) { fr.rect(cx(i) - CW / 2, CY - 150, CW, 300, { fill: o.fill || "#FFFFFF", r: 18 }); fr.rect(cx(i) - CW / 2, CY - 150, CW, 300, { color: o.stroke || C.INK, w: 4, r: 18 });
  fr.text(D[i], cx(i), CY - 105, { font: "inter", size: 34, color: o.dim ? C.GREY : C.INK });
  if (txt) txt.split(" ").forEach((w, j) => fr.text(w, cx(i), CY - 10 + j * 46, { font: "inter", size: 32, color: o.tc || C.INK })); }
VK.film({ dur: END, theme: "flat", bloom: 0, grain: .025, meta: { title: TITLE },
  draw(fr, t) { fr.look.bgo = { color: "#FFFFFF" };
    const a = fade(t, 0.2, 22.2, .4, .4), plan = 1 - ss(t, 8.0, 8.6);
    fr.g({ a }, () => {
      for (let i = 0; i < 7; i++) {
        const dropped = DROP.find(d => d[0] === i && t > d[1] + .4), q = dropped ? QUEUE[DROP.indexOf(dropped)] : "";
        const txt = plan > .5 ? PLAN[i] : q;
        card(fr, i, txt, { fill: dropped ? C.YEL : "#FFFFFF", dim: i === 0 && t > 1 && plan > .5 });
        if (i === 0 && plan > 0) { const k = ss(t, 1.0, 1.5) * plan; fr.line(cx(0) - 50, CY - 60, cx(0) - 50 + 100 * k, CY + 100 * k - 60 + 60, { color: C.INK, w: 8, a: k }); fr.line(cx(0) + 50, CY - 60, cx(0) + 50 - 100 * k, CY + 100 * k - 60 + 60, { color: C.INK, w: 8, a: k }); }
      }
      if (t > 3.8 && plan > 0) for (let i = 1; i < 7; i++) if (PLAN[i]) fr.text("?", cx(i), CY + 110, { font: "inter", size: 56, color: C.GREY, a: ss(t, 4.0 + i * .2, 4.3 + i * .2) * plan });
      /* the queue of sessions, front first; one drops into each trained day */
      const qa = ss(t, 8.6, 9.2);
      QUEUE.forEach((s, j) => { const used = DROP[j] && t > DROP[j][1]; if (used && t > DROP[j][1] + .45) return;
        let x = W / 2 + (j - 1.5) * 230, y = 470; if (used) { const k = E.io3(seg(t, DROP[j][1], DROP[j][1] + .45)); x = lerp(x, cx(DROP[j][0]), k); y = lerp(y, CY + 10, k); }
        const shift = DROP.filter(d => t > d[1]).length; if (!used) x -= 0;
        fr.g({ a: qa }, () => { fr.rect(x - 105, y - 50, 210, 100, { fill: C.INK, r: 18 }); fr.text(s, x, y, { font: "inter", size: 30, color: "#FFFFFF" }); }); });
      fr.text("NEXT UP", W / 2, 380, { font: "interb", size: 30, color: C.GREY, track: 8, a: qa });
    });
    DROP.forEach(d => fr.sfx(d[1] + .4, "thud")); fr.sfx(1.0, "stamp"); fr.sfx(8.6, "soft");
    ending(fr, t, 22.0, END, "the next session."); caption(fr, t, SUBS); } });
})();
