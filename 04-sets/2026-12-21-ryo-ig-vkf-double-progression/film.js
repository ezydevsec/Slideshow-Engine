/* Ryo · "double progression" · vibe-knowledge-film engine, 9:16 (EARND patch), Ryo's look: white, ink, one yellow #FFD60A.
 * One world, one ruler, few props: the barbell (top), the rep ruler 4–8 (middle), Ryo (end).
 * Facts: EARND's method = 2 hard sets, 4–8 reps, both sets at 8 with clean form -> weight goes up, back near 4–5 (content brief).
 * The +2.5 kg step and the 100 kg start are a sample (no "example" tags, founder 16 Dec). Nothing in the bottom 20% (y > 1536). */
(function () {
'use strict';
const { W, H, clamp, lerp, seg, smooth, ss, E, fade, rgba } = VK;
const K = VKit;
VK.FONTS.inter = ['900', '"VK Inter"']; VK.FONTS.interb = ['700', '"VK Inter"'];
const INK = '#111113', GREY = '#7A7C82', LINE = '#E4E4E7', YEL = '#FFD60A', PLATE = '#1F2024';

const img = src => { const i = new Image(); const p = new Promise(r => { i.onload = r; i.onerror = r; }); i.src = src; (window.VK_WAIT = window.VK_WAIT || []).push(p); return i; };
const RYO = img('assets/ryo-arms.png'), APP = img('assets/app.png');

const T = { end: 35 };
/* one line per caption: [a, b, text, keyword-in-yellow] */
const SUBS = [
  [0.4, 3.6, 'same 100 kg.', '100 kg'],
  [3.8, 7.3, '12 weeks. same 6 reps.', '6 reps'],
  [7.7, 10.3, "here's the rule.", null, 1],
  [10.7, 15.4, 'pick a weight you can lift 4–8 times.', '4–8'],
  [15.7, 20.9, 'every week, beat one set by a rep.', 'one set'],
  [21.1, 24.4, 'both sets hit 8? add weight.', 'add weight'],
  [24.7, 28.0, 'back near 4–5. climb again.', 'climb again'],
];

/* captions: Inter Black, centred, keyword on a yellow marker (Ryo's look), pop in per word */
function caption(fr, t) {
  for (const [a, b, s, kw, big] of SUBS) {
    if (t < a || t > b) continue;
    const k = fade(t, a, b, .22, .3), size = big ? 110 : 72, y = big ? 860 : 1340;
    const lines = []; { const words = s.split(' '); let cur = ''; for (const w of words) { const n = cur ? cur + ' ' + w : w; if (fr.measure(n, { font: 'inter', size }) > W - 140 && cur) { lines.push(cur); cur = w; } else cur = n; } lines.push(cur); }
    lines.forEach((ln, li) => {
      const ly = y + li * (size * 1.22), wpx = fr.measure(ln, { font: 'inter', size }), x0 = W / 2 - wpx / 2;
      if (kw && ln.includes(kw)) {
        const pre = fr.measure(ln.slice(0, ln.indexOf(kw)), { font: 'inter', size }), kwW = fr.measure(kw, { font: 'inter', size });
        const mk = E.out3(seg(t, a + .25, a + .6));
        fr.rect(x0 + pre - 10, ly - size * .2, (kwW + 20) * mk, size * .62, { fill: YEL, a: k });
      }
      fr.text(ln, W / 2, ly, { font: 'inter', size, color: INK, a: k * ss(t, a + li * .12, a + li * .12 + .18) });
    });
  }
}

/* ---- the barbell: a real bar with real plates, seen from the side. kg = load; extra = 0..1 the small plates sliding on ---- */
function barbell(fr, cx, cy, a, extra, kgShown) {
  if (a <= 0) return;
  fr.g({ a }, () => {
    fr.rect(80, cy - 9, W - 160, 18, { fill: '#9A9CA2', r: 9 });                 // bar
    for (const side of [-1, 1]) {
      const sx = cx + side * 300;
      fr.rect(sx - (side < 0 ? 22 : 0), cy - 34, 22, 68, { fill: '#6B6E74', r: 4 });   // collar stop
      [0, 1].forEach(i => { const px = sx + side * (22 + i * 50) - (side < 0 ? 46 : 0); fr.rect(px, cy - 170, 46, 340, { fill: PLATE, r: 10 }); fr.rect(px + 18, cy - 150, 10, 300, { fill: '#34363C', r: 5 }); });
      if (extra > 0) {                                                              // 1.25 kg plate, slides in from the end of the bar
        const home = sx + side * 122 - (side < 0 ? 22 : 0), from = side < 0 ? 40 : W - 62, px = lerp(from, home, E.out3(extra));
        fr.rect(px, cy - 62, 22, 124, { fill: YEL, r: 6 });
      }
    }
    fr.text(kgShown, cx, cy - 230, { font: 'inter', size: 76, color: INK });
  });
}

/* ---- the rep ruler: 1..10 reps, 4–8 is the yellow lane; two pins = set 1 / set 2 ---- */
const RX = r => lerp(120, W - 120, (r - 1) / 9);
function ruler(fr, t, a, s1, s2, glow) {
  if (a <= 0) return;
  const y = 1010;
  fr.g({ a }, () => {
    fr.rect(RX(4) - 8, y - 40, RX(8) - RX(4) + 16, 80, { fill: YEL, a: .9, r: 14 });
    fr.line(RX(1), y, RX(10), y, { color: INK, w: 6, cap: 'round' });
    for (let r = 1; r <= 10; r++) { fr.line(RX(r), y - (r === 4 || r === 8 ? 30 : 16), RX(r), y + (r === 4 || r === 8 ? 30 : 16), { color: INK, w: 4 }); fr.text(String(r), RX(r), y + 92, { font: r === 4 || r === 8 ? 'inter' : 'interb', size: r === 4 || r === 8 ? 52 : 38, color: r === 4 || r === 8 ? INK : GREY }); }
    fr.text('REPS', W / 2, y + 160, { font: 'interb', size: 30, color: GREY, track: 8 });
    [[s1, 'SET 1', -280], [s2, 'SET 2', -150]].forEach(([r, lab, dy]) => {
      const x = RX(r), py = y + dy;
      fr.line(x, py + 46, x, y - 44, { color: INK, w: 4 });
      fr.rect(x - 92, py - 40, 184, 86, { fill: glow > 0 && r >= 8 ? YEL : '#FFFFFF', r: 22 });
      fr.rect(x - 92, py - 40, 184, 86, { color: INK, w: 5, r: 22 });
      fr.text(lab + ' · ' + Math.round(r), x, py + 3, { font: 'inter', size: 34, color: INK });
    });
  });
}

/* rows of weeks that never change: the problem, shown, not said */
function weeks(fr, t, a) {
  if (a <= 0) return;
  for (let i = 0; i < 12; i++) {
    const appear = .6 + i * .42, k = E.out3(seg(t, appear, appear + .3)); if (k <= 0) continue;
    const y = 610 + i * 54;
    fr.g({ a: a * k, at: [0, (1 - k) * 20] }, () => {
      fr.text('WEEK ' + (i + 1), 190, y, { font: 'interb', size: 42, color: GREY, align: 'l' });
      fr.text('100 kg × 6', W - 190, y, { font: 'inter', size: 48, color: INK, align: 'r' });
      fr.line(190, y + 30, W - 190, y + 30, { color: LINE, w: 2 });
      if (i === 11) fr.sfx(appear, 'tick', { pitch: 0 }); else fr.sfx(appear, 'tick', { pitch: 3 + (i % 3) });
    });
  }
}

/* climbing: weeks 1–4 -> (6,5) (7,6) (8,7) (8,8); then +2.5 kg; then back to (5,4) */
const STEPS = [[15.7, 6, 5], [17.0, 7, 6], [18.4, 8, 7], [19.8, 8, 8]];
function repsAt(t) {
  if (t < 24.9) { let s = [10.9, 6, 5]; for (const st of STEPS) if (t >= st[0]) s = st; const prev = STEPS[Math.max(0, STEPS.indexOf(s) - 1)] || s, k = E.outBack(seg(t, s[0], s[0] + .45)); return [lerp(prev[1], s[1], k), lerp(prev[2], s[2], k), s[0]]; }
  const k = E.io3(seg(t, 24.9, 25.8)); return [lerp(8, 5, k), lerp(8, 4, k), 24.9];
}

VK.film({
  dur: T.end, theme: 'flat', bloom: 0, grain: .025, meta: { title: 'double progression' },
  draw(fr, t) {
    fr.look.bgo = { color: '#FFFFFF' };
    /* the bar stays from 0 to 28.2: one prop all the way */
    const barA = fade(t, 0, 28.4, .4, .5) * (1 - .75 * fade(t, 7.5, 10.5, .3, .3));
    const added = ss(t, 21.4, 22.4), kg = t < 21.9 ? '100 kg' : '102.5 kg';
    barbell(fr, W / 2, 380, barA, added, kg);
    if (t > 21.4 && t < 24.6) { const k = E.outBack(seg(t, 21.9, 22.3)); fr.g({ a: fade(t, 21.9, 24.6, .1, .3), s: k, cx: W / 2, cy: 640 }, () => { fr.rect(W / 2 - 170, 585, 340, 110, { fill: YEL, r: 30 }); fr.text('+2.5 kg', W / 2, 643, { font: 'inter', size: 70, color: INK }); }); fr.sfx(21.9, 'thud'); fr.sfx(22.0, 'chord', { root: 5 }); }
    weeks(fr, t, fade(t, 0.4, 7.6, .3, .4));
    /* rule line: nothing new on screen, just the line (rule 5: questions and names don't get a picture) */
    if (t > 7.6 && t < 10.4) fr.sfx(7.7, 'soft');
    const [s1, s2] = repsAt(t);
    ruler(fr, t, fade(t, 10.6, 28.2, .5, .5), s1, s2, ss(t, 19.8, 20.1) * (1 - ss(t, 24.9, 25.2)));
    if (t > 15.6 && t < 21) { const wk = STEPS.filter(s => t >= s[0]).length; fr.text('WEEK ' + Math.max(1, wk), W / 2, 625, { font: 'inter', size: 60, color: INK, a: fade(t, 15.6, 21, .3, .3) }); }
    STEPS.forEach(s => fr.sfx(s[0], 'tick', { pitch: 7 }));
    fr.sfx(19.8, 'bloom'); fr.sfx(24.9, 'rise', { dur: .8 });
    /* the name comes after the example */
    VK.scene(fr, t, 28.2, 31.8, (lt, k) => {
      const s = .92 + .08 * E.out3(seg(lt, 0, .6)), w = RYO.width * .95 * s, h = RYO.height * .95 * s;
      fr.x.drawImage(RYO, W / 2 - w / 2, 1530 - h, w, h);
      fr.rect(W / 2 - 400, 232, 800 * E.out3(seg(lt, .3, .8)), 100, { fill: YEL, r: 8 });
      fr.text('double progression.', W / 2, 282, { font: 'inter', size: 84, color: INK });
      fr.sfx(28.3, 'chord', { root: 0 });
    }, .3, .3);
    VK.scene(fr, t, 31.8, 35, (lt, k) => { const s = .96 + .04 * E.out3(seg(lt, 0, .4)), w = APP.width * s, h = APP.height * s; fr.x.drawImage(APP, W / 2 - w / 2, 880 - h / 2, w, h); }, .25, .4);
    caption(fr, t);
  },
});
})();
