/* ryo-kit.js — EARND: Ryo's look for vibe-knowledge-film films (9:16, white, ink, one yellow #FFD60A, Inter).
 * Shared props so every Ryo rule film reads as one series: captions with a yellow marker, the barbell, the rep ruler,
 * the ending (name -> Ryo -> real app panel). Assets in engine/ryo-assets/ (served at /engine/ryo-assets/).
 * index.html: window.VK_SIZE = [1080, 1920]; load engine/vk.js, engine/vk-kit.js, engine/ryo-kit.js, film.js.
 * Rule: nothing below y = 1536 (bottom 20% = Instagram UI). */
(function (G) {
'use strict';
const { W, H, lerp, seg, ss, E, fade } = G.VK;
G.VK.FONTS.inter = ['900', '"VK Inter"']; G.VK.FONTS.interb = ['700', '"VK Inter"'];
const C = { INK: '#111113', GREY: '#7A7C82', LINE: '#E4E4E7', YEL: '#FFD60A', PLATE: '#1F2024', CARD: '#F6F6F7' };
const img = src => { const i = new Image(); const p = new Promise(r => { i.onload = r; i.onerror = r; }); i.src = src; (G.VK_WAIT = G.VK_WAIT || []).push(p); return i; };
const A = 'engine/ryo-assets/';
const IM = { ryo: img(A + 'ryo-arms.png'), app: img(A + 'app.png') };
const pose = name => IM[name] || (IM[name] = img(A + 'pose-' + name + '.png'));

/* captions: [a, b, text, keyword?, big?]; big = the centre "rule" line with nothing new on screen */
function caption(fr, t, SUBS, o = {}) {
  for (const [a, b, s, kw, big] of SUBS) {
    if (t < a || t > b) continue;
    const k = fade(t, a, b, .22, .3), size = big ? 110 : 72, y = big ? (o.bigY || 860) : (o.y || 1340);
    const lines = []; { let cur = ''; for (const w of s.split(' ')) { const n = cur ? cur + ' ' + w : w; if (fr.measure(n, { font: 'inter', size }) > W - 140 && cur) { lines.push(cur); cur = w; } else cur = n; } lines.push(cur); }
    lines.forEach((ln, li) => {
      const ly = y + li * (size * 1.22), wpx = fr.measure(ln, { font: 'inter', size }), x0 = W / 2 - wpx / 2;
      if (kw && ln.includes(kw)) {
        const pre = fr.measure(ln.slice(0, ln.indexOf(kw)), { font: 'inter', size }), kwW = fr.measure(kw, { font: 'inter', size }), mk = E.out3(seg(t, a + .25, a + .6));
        fr.rect(x0 + pre - 10, ly - size * .2, (kwW + 20) * mk, size * .62, { fill: C.YEL, a: k });
      }
      fr.text(ln, W / 2, ly, { font: 'inter', size, color: C.INK, a: k * ss(t, a + li * .12, a + li * .12 + .18) });
    });
  }
}

/* the barbell, side view: 2 big plates a side; extra 0..1 slides a small yellow plate on; label above */
function barbell(fr, cx, cy, a, extra, label, o = {}) {
  if (a <= 0) return;
  const n = o.plates == null ? 2 : o.plates;
  fr.g({ a }, () => {
    fr.rect(80, cy - 9, W - 160, 18, { fill: '#9A9CA2', r: 9 });
    for (const side of [-1, 1]) {
      const sx = cx + side * 300;
      fr.rect(sx - (side < 0 ? 22 : 0), cy - 34, 22, 68, { fill: '#6B6E74', r: 4 });
      for (let i = 0; i < n; i++) { const big = i < 2, ph = big ? 340 : 230, px = sx + side * (22 + i * 50) - (side < 0 ? 46 : 0); fr.rect(px, cy - ph / 2, 46, ph, { fill: C.PLATE, r: 10 }); fr.rect(px + 18, cy - ph / 2 + 20, 10, ph - 40, { fill: '#34363C', r: 5 }); }
      if (extra > 0) { const home = sx + side * (22 + n * 50) - (side < 0 ? 22 : 0), from = side < 0 ? 40 : W - 62, px = lerp(from, home, E.out3(extra)); fr.rect(px, cy - 62, 22, 124, { fill: C.YEL, r: 6 }); }
    }
    if (label) fr.text(label, cx, cy - 230, { font: 'inter', size: 76, color: C.INK });
  });
}

/* the rep ruler 1..10 with the 4–8 lane; pins: [[reps, label], ...] stacked upward; reps > 10 shown at the right end with its number */
const RX = r => lerp(120, W - 120, (Math.min(r, 10.4) - 1) / 9);
function ruler(fr, a, pins, o = {}) {
  if (a <= 0) return;
  const y = o.y || 1010;
  fr.g({ a }, () => {
    fr.rect(RX(4) - 8, y - 40, RX(8) - RX(4) + 16, 80, { fill: C.YEL, a: .9, r: 14 });
    fr.line(RX(1), y, RX(10), y, { color: C.INK, w: 6, cap: 'round' });
    for (let r = 1; r <= 10; r++) { const key = r === 4 || r === 8; fr.line(RX(r), y - (key ? 30 : 16), RX(r), y + (key ? 30 : 16), { color: C.INK, w: 4 }); fr.text(String(r), RX(r), y + 92, { font: key ? 'inter' : 'interb', size: key ? 52 : 38, color: key ? C.INK : C.GREY }); }
    fr.text('REPS', W / 2, y + 160, { font: 'interb', size: 30, color: C.GREY, track: 8 });
    pins.forEach(([r, lab, hot], i) => {
      const x = Math.max(212, Math.min(W - 212, RX(r))), px = RX(r), py = y - 150 - i * 130;
      fr.line(px, py + 46, px, y - 44, { color: C.INK, w: 4 });
      fr.rect(x - 92, py - 40, 184, 86, { fill: hot ? C.YEL : '#FFFFFF', r: 22 });
      fr.rect(x - 92, py - 40, 184, 86, { color: C.INK, w: 5, r: 22 });
      fr.text(lab + ' · ' + Math.round(r), x, py + 3, { font: 'inter', size: 34, color: C.INK });
    });
  });
}

/* a yellow chip that pops (e.g. "+2.5 kg", "JUNK") */
function chip(fr, t, t0, t1, cx, cy, text, o = {}) {
  if (t < t0 || t > t1) return;
  const k = E.outBack(seg(t, t0, t0 + .35)), size = o.size || 64, w = fr.measure(text, { font: 'inter', size }) + 70;
  fr.g({ a: fade(t, t0, t1, .1, .3) }, () => { fr.rect(cx - w / 2 * k, cy - size * .8 * k, w * k, size * 1.6 * k, { fill: o.fill || C.YEL, r: 26 }); if (k > .6) fr.text(text, cx, cy, { font: 'inter', size, color: o.color || C.INK }); });
}

/* a PNG (Ryo pose) standing on y = foot, height h */
function drawPose(fr, name, cx, foot, h, a = 1) {
  const im = name === 'ryo' ? IM.ryo : pose(name); if (!im.width) return;
  const w = im.width * h / im.height; fr.g({ a }, () => fr.x.drawImage(im, cx - w / 2, foot - h, w, h));
}

/* ending: t0..t0+3.6 the name (yellow bar) + Ryo; then the real app panel until end */
function ending(fr, t, t0, end, name) {
  G.VK.scene(fr, t, t0, t0 + 3.6, lt => {
    const s = .92 + .08 * E.out3(seg(lt, 0, .6));
    drawPose(fr, 'ryo', W / 2, 1530, 1140 * s);
    const w = fr.measure(name, { font: 'inter', size: 84 }) + 60;
    fr.rect(W / 2 - w / 2, 232, w * E.out3(seg(lt, .3, .8)), 100, { fill: C.YEL, r: 8 });
    fr.text(name, W / 2, 282, { font: 'inter', size: 84, color: C.INK });
    fr.sfx(t0 + .1, 'chord', { root: 0 });
  }, .3, .3);
  G.VK.scene(fr, t, t0 + 3.6, end, lt => { const s = .96 + .04 * E.out3(seg(lt, 0, .4)), w = IM.app.width * s, h = IM.app.height * s; fr.x.drawImage(IM.app, W / 2 - w / 2, 880 - h / 2, w, h); }, .25, .4);
}

G.RK = { C, caption, barbell, ruler, RX, chip, drawPose, ending, pose };
})(window);
