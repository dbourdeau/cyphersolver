// The scenes of the LJS 51 film. Each scene is a function of film time t only, so frames can be rendered in any order.
import { THREE, W, H, PW, PH, GOLD, RED, INK, CREAM, css, clamp, ss, lerp, mixc, back, out, rnd, g, cv, cam, scene, light, look, proj, tex, texs, makePage, signSet, camQuat, Trees, Wall, setDust, hideAll, render3d, finish, txt, ar, shadeBox, line } from './engine.js';

const [D, TM, VS] = await Promise.all(['build/data.json', 'build/timing.json', 'build/verses.json'].map(u => fetch(u).then(r => r.json())));
await Promise.all([['400', 'Amiri', 'ابجد'], ['700', 'Amiri', 'ابجد'], ['400', 'FilmSerif', 'aā'], ['700', 'FilmSerif', 'aā'], ['italic 400', 'FilmSerif', 'aā'], ['500', 'FilmMono', 'a1']].map(([w, f, s]) => document.fonts.load(`${w} 40px ${f}`, s)));
const LN = Object.fromEntries(TM.lines.map(l => [l.id, l]));
const T = id => LN[id].t, E = id => LN[id].t + LN[id].d;
const Wd = (id, word, n = 0) => { const w = LN[id].words.filter(x => x[0].toLowerCase().replace(/[^\p{L}\p{N}-]/gu, '') === word.toLowerCase()); if (!w[n]) { console.warn('no word', id, word, LN[id].words.map(x => x[0]).join(' ')); return T(id); } return T(id) + w[n][1]; };

// ---------- load
const P = {}, S = {}, F = Object.keys(D.pages);
await Promise.all(F.map(f => tex(D.pages[f].img)));
for (const f of F) P[f] = makePage(texs[D.pages[f].img]);
const L = (f, n) => D.pages[f].lines.find(l => l.n === n), sgn = (f, a, b) => D.pages[f].lines.filter(l => l.n >= a && l.n <= b).flatMap(l => l.signs.map(s => ({ ...s, n: l.n })));
const mkS = (k, f, list, thr) => S[k] = signSet(P[f], texs[D.pages[f].img], list, thr);
mkS('trees', '63v', sgn('63v', 8, 12), .6); mkS('57', '57v', sgn('57v', 4, 10));
mkS('12a', '12v', sgn('12v', 8, 10)); mkS('12b', '12v', sgn('12v', 11, 13).filter(s => s.l));
mkS('30', '30v', sgn('30v', 7, 13)); mkS('4', '4r', sgn('4r', 1, 1)); mkS('3', '3v', sgn('3v', 12, 13)); mkS('49', '49r', sgn('49r', 1, 4));
mkS('88', '88v', sgn('88v', 10, 12)); mkS('1a', '1r', [...sgn('1r', 2, 3), ...sgn('1r', 4, 4).filter(s => s.l)], .5); mkS('1b', '1r', [...sgn('1r', 4, 4).filter(s => !s.l), ...sgn('1r', 5, 7)], .5);
{ const x = sgn('98v', 10, 13), i = x.findIndex(s => s.n === 12); x.splice(i, 0, { b: [.090, .690, .118, .706], l: 'ع', s: 'S12', n: 11 }, { b: [.060, .676, .090, .705], l: 'ت', s: 'S13', n: 11 }); mkS('98', '98v', x); }
const FL = ['12v.8', '12v.11', '30v.7', '3v.12+49r.1', '88v.10', '98v.10', '1r.2'];
const atlas = await tex('build/atlas.png', false);
const wall = new Wall(atlas, D.atlas, FL.map(n => D.atlas.groups.indexOf(n)));
const forest = new Trees(D.trees.map(t => ({ ...t, h: .16 }))), hero = new Trees([{ L: 1, R: 1, h: 1 }, { L: 3, R: 3, h: 1 }]), four = new Trees([4, 5, 6, 7].map(i => ({ ...D.trees[i], h: .8 })));
const TI = S.trees.items;

// ---------- common pieces
const ABJ = ['ابجد', 'هوز', 'حطي', 'كلمن', 'سعفص', 'قرشت', 'ثخذ', 'ضظغ'];
function chip(s, x, y, a, o = {}) { if (a <= 0) return; g.save(); g.font = '500 22px FilmMono'; g.letterSpacing = '1px'; const w = g.measureText(s).width + 36; g.globalAlpha = a; g.fillStyle = 'rgba(10,6,3,.62)'; g.strokeStyle = css(o.c || GOLD, .45); g.lineWidth = 1.2; const X = o.al === 'left' ? x : o.al === 'right' ? x - w : x - w / 2; g.beginPath(); g.roundRect(X, y - 20, w, 40, 20); g.fill(); g.stroke(); g.fillStyle = css(o.c || [.95, .86, .68]); g.textBaseline = 'middle'; g.fillText(s, X + 18, y + 1); g.restore(); }
const inout = (t, a, b, i = .45, o = .4) => ss(a, a + i, t) * (1 - ss(b - o, b, t));

function abjad(t, t0, w, tw, p, tp, name, x1 = 1790, y = 290) { // word row, chosen word, its letters, chosen place
  const cw = 118, a0 = t0 === null ? 1 : 0;
  for (let i = 0; i < 8; i++) {
    const a = a0 || ss(t0 + i * .1, t0 + i * .1 + .4, t), x = x1 - cw * i - 50, on = w === i + 1 ? ss(tw, tw + .35, t) : 0, dim = w ? 1 - .72 * ss(tw, tw + .4, t) * (1 - on) : 1;
    ar(ABJ[i], x, y - 6 * on + (1 - a) * 24, { px: 50 + 18 * on, a: a * dim, c: mixc(CREAM, GOLD, on), glow: 22 * on });
    txt(String(i + 1), x, y + 62, { f: 'ui', px: 20, w: 500, a: a * dim * .75, c: mixc([.7, .6, .48], GOLD, on), sh: 0 });
  }
  if (!w) return;
  const ls = [...ABJ[w - 1]], wx = x1 - cw * (w - 1) - 50, X0 = Math.min(1640, Math.max(wx, 1130 + ls.length * 60));
  ls.forEach((c, j) => {
    const a = ss(tw + .3 + j * .08, tw + .7 + j * .08, t), on = p === j + 1 ? ss(tp, tp + .3, t) : 0, x = X0 + 60 * (ls.length - 1) - j * 120 - 60, yy = y + 190, dm = 1 - .7 * ss(tp, tp + .4, t) * (1 - on);
    if (a > 0) line(lerp(wx, x, a), lerp(y + 82, yy - 60, a), wx, y + 84, GOLD, .25 * a * dm, 1.5);
    ar(c, lerp(wx, x, a), lerp(y, yy, a), { px: 76, a: a * dm, c: mixc(CREAM, RED, on), glow: 26 * on });
    txt(String(j + 1), x, yy + 74, { f: 'ui', px: 20, w: 500, a: a * dm * .8, c: mixc([.7, .6, .48], RED, on), sh: 0 });
  });
  const u = ss(tp + .25, tp + .8, t);
  if (u > 0) { const sc = back(u); ar(ls[p - 1], 1330, 760, { px: 210 * sc, a: u, c: [1, .93, .78], glow: 46, gc: GOLD }); txt(name, 1330, 925, { px: 40, it: true, a: ss(tp + .5, tp + .9, t), c: [.93, .83, .66] }); }
}
function counts(x, y, r, l, ar_, al_, px = 150) {
  if (ar_ > 0) { txt(String(r), x + 330, y, { px: px * back(ar_), w: 600, a: ar_, c: GOLD, glow: 30 }); txt('right', x + 330, y + 100, { px: 26, it: true, a: ar_ * .85, c: GOLD, sh: 0 }); }
  if (al_ > 0) { txt(String(l), x - 330, y, { px: px * back(al_), w: 600, a: al_, c: RED, glow: 30 }); txt('left', x - 330, y + 100, { px: 26, it: true, a: al_ * .85, c: RED, sh: 0 }); }
}

// ---------- 1. the lesson
const PG = P['63v'];
const TT = [0, 1], LES = [
  { i: 0, k: 0, r: 1, l: 1, t0: T('a1') + .1, tr: Wd('a2', 'one', 0), tl: Wd('a2', 'one', 1), end: T('a5') - .25 },
  { i: 1, k: 1, r: 3, l: 3, t0: T('a5') - .3, tr: T('a5'), tl: Wd('a5', 'three', 1), end: 99 }];
function sLesson(t) {
  PG.at(0, 0, 0).op(1); const b = TI[0], s = S.trees; s.rest(0);
  const foc = t < T('a5') - .5 ? 0 : 1, u0 = foc === 0 ? 0 : ss(LES[foc].t0 - .1, LES[foc].t0 + .9, t), A = foc ? TI[TT[foc - 1]] : b, B = TI[TT[foc]];
  const fu = lerp(A.u, B.u, u0), fv = B.v, f = PG.pt(fu, fv, 0), push = ss(0, 3.2, t), dim = ss(T('a1') + .6, T('a2') + .8, t);
  // macro start, low over the paper; then square on with the tree to the left of frame
  const z = lerp(.62, 1.55, ss(1.8, 4.3, t)), ox = lerp(.0, .27, ss(1.8, 4.3, t));
  look([f[0] + ox + lerp(.32, 0, push) + .02 * Math.sin(t * .5), f[1] - lerp(.42, .02, ss(.3, 4.2, t)), z], [f[0] + ox, f[1] + lerp(.0, .03, push), 0], 32);
  PG.dim(lerp(1, .11, dim)); light([f[0] + 1.6 - t * .05, f[1] + 1.1, 1.5], [f[0], f[1], 0], lerp(30, 18, dim), lerp(.9, .8, dim));
  const flash = ss(T('a1') - .1, T('a1') + .5, t); TI.forEach((it, i) => { const q = LES.find(x => x.i === i); if (!q) return; const up = ss(q.t0, q.t0 + .8, t); it.a = clamp(ss(q.t0 - .3, q.t0 + .1, t)) * (1 - ss(.55, 1, up)) * (i === TT[foc] ? 1 : 0); it.col = mixc(INK, GOLD, ss(q.t0 - .2, q.t0 + .3, t)); it.pos = s.home(it, .02 + .1 * up); it.sc = 1 + .4 * up; });
  s.flush();
  // hero trees at a fixed place left of centre in camera space
  hero.t.forEach((h, k) => { const q = LES[k], vis = k === foc; const it = TI[q.i], h0 = s.home(it, .12), up = ss(q.t0 + .1, q.t0 + 1.0, t); const tx = f[0] - .02 - .12 * (vis ? 0 : 1), hh = lerp(it.h, .50, up); h.h = hh; h.stand = 0; h.base = [lerp(h0[0], f[0] - .055, up), lerp(h0[1] - it.h / 2, f[1] - .235, up), lerp(.1, .25, up)]; h.grow = vis ? ss(q.t0 + .1, q.t0 + 1.2, t) : 0; h.tone = ss(q.t0, q.t0 + .5, t); h.glow = .5; const st = Math.min(.18, .5 / h.R); h.cr = vis ? (t - q.tr) / st : 0; h.cl = vis ? (t - q.tl) / st : 0; h.yaw = .22 * Math.sin(t * .9 + k); }); hero.flush();
  setDust(t, [f[0], f[1], .7], 1, .5); render3d({ bloom: 1, tilt: t < 4 ? { y: .5, w: lerp(.16, .6, ss(1.5, 3.6, t)), px: 9 } : null });
  const q = LES[foc], c = proj([f[0] - .055, f[1] + .02, .25]);
  if (t > T('a2')) { const e = 1 - ss(q.end - .1, q.end + .15, t); counts(c[0], 560, q.r, q.l, ss(q.tr, q.tr + .35, t) * e, ss(q.tl, q.tl + .35, t) * e); }
  if (foc === 0) abjad(t, T('a3') + .2, t > T('a4') - .4 ? 1 : 0, T('a4'), 1, Wd('a4', 'first', 1) + .1, 'alif');
  if (foc === 0 && t > T('a3')) { const a = inout(t, Wd('a3', 'right'), T('a4') - .1), b2 = inout(t, Wd('a3', 'left'), T('a4') - .1); txt('right branches: which word', 1330, 520, { px: 44, a, c: GOLD }); txt('left branches: which letter in it', 1330, 600, { px: 44, a: b2, c: RED }); }
  if (foc === 1) abjad(t, null, 3, Wd('a5', 'third', 0), 3, Wd('a5', 'third', 1), 'yāʾ');
  if (t < 4) chip('Penn LJS 51, f. 63v', 60, 1010, inout(t, .3, 3.6), { al: 'left' });
}

// ---------- 2. the forest and the title
function plantForest(rise, tone, glow, sway) {
  forest.t.forEach((f, i) => { const it = TI[i]; f.h = it.h * .98; f.base = PG.pt(it.u, it.b[3] - .004, .004); f.grow = 1; const r = rise(i, it); f.stand = r * .97; f.tone = tone(i, it); f.glow = glow; f.yaw = r * (rnd(i) - .5) * .5 + (sway || 0) * Math.sin(i * 1.7); }); forest.flush();
}
const tTitle = E('a5') + 1.5;
function sForest(t) {
  const t0 = tTitle, u = t - t0, tb = T('b1'), end = T('b2'); PG.at(0, 0, 0).op(1).dim(1); S.trees.rest(0);
  const k = ss(0, 5.2, u), lift = ss(tb - .6, end + .1, t);
  const y0 = -1.42 + .22 * k, p = [lerp(lerp(-.62, -.40, k), .28, lift), lerp(y0, -1.05, lift), lerp(.05 + .045 * k, 2.6, lift * lift)], tg = [lerp(lerp(-.30, -.12, k), .28, lift), lerp(y0 + 1, -.35, lift), lerp(.10, 0, lift)];
  look(p, tg, lerp(40, 34, lift), lift > .98 ? [0, 1, 0] : [0, lift, 1]);
  light([-1.5, .5, lerp(.75, 2.2, lift)], [-.2, -.6, 0], lerp(20, 34, lift), lerp(.42, 1.1, lift));
  plantForest((i, it) => back(ss(0, 1, (u - .15 - (.95 - it.v) * 2.6 - rnd(i) * .5) / .9)) * (1 - .92 * ss(tb + 2.3, end + .2, t)), (i) => .55 * inout(t, t0 + .3, end + .3, 1.2, 1.4) * (.5 + .5 * rnd(i + 3)), .22, 0);
  setDust(t, [-.3, -.7, .3], 1.1, .9); render3d({ bloom: .9, tilt: { y: lerp(.62, .5, lift), w: lerp(.34, .9, lift), px: 6 } });
  const a = inout(t, t0 + 1.0, tb - .1, .8, .6);
  if (a > 0) { shadeBox(300, 170, W - 600, 300, .55 * a, 90); ar('القلم المشجر', W / 2, 190, { px: 64, a: a * .95, c: GOLD, glow: 18 }); txt('Can you read a tree?', W / 2, 330, { px: lerp(122, 130, k), w: 600, a, c: CREAM, glow: 30, gc: GOLD }); txt('Inside a medieval book of ciphers', W / 2, 440, { px: 36, it: true, a: a * ss(t0 + 1.7, t0 + 2.4, t), c: [.93, .84, .68] }); }
  if (t > tb - .2) { // the letters over the trees
    TI.forEach((it, i) => { const q = inout(t, tb + .2 + (it.v - .55) * 2 + (1 - it.u) * .5, end + .1, .4, .5); if (q > 0) { const s = proj(PG.pt(it.u, it.b[1], .02 + it.h * .7 * (1 - lift))); ar(it.l, s[0], s[1] - 16, { px: 38, w: 700, a: q, c: [.86, .16, .08], sh: 0 }); } });
    shadeBox(1440, 290, 400, 370, .6 * inout(t, Wd('b1', 'seventy-nine'), end), 90); txt('79', 1640, 420, { px: 210, w: 600, c: GOLD, a: inout(t, Wd('b1', 'seventy-nine'), end), glow: 24 }); txt('trees, 79 letters', 1640, 560, { px: 40, a: inout(t, Wd('b1', 'trees'), end) }); txt('78 fit the rule; one has lost its crown', 1640, 615, { px: 25, it: true, c: [.85, .75, .6], a: inout(t, Wd('b1', 'two'), end) });
  }
}

// ---------- 3. the book on its table, filmed in The Library (docs/library, the Sultan Hasan complex) by plates.py
const RIF = Wd('b6', 'more') - .7, HALF = Wd('g1', 'half', 1) - .2, SPLIT = T('g2') - 1.0;
export const SHOTS = { iwan: [T('b2') - .5, T('b3') + .8], riffle: [RIF - .1, T('b4') + .5], half: [T('g1') - .7, SPLIT + .7, HALF], back: [T('m1') - .9, T('k1') + .7] };
const PL = new Map(), miss = new Set();
function plate(name, t, o = {}) { // a frame of the shot; grab() loads the ones that were missing and draws again
  const [a, b] = SHOTS[name], k = `build/plate/${name}/${String(Math.round((clamp(t, a, b - .04) - a) * 30)).padStart(4, '0')}.jpg`, im = PL.get(k); g.save(); g.globalAlpha = 1; g.fillStyle = '#000'; g.fillRect(0, 0, W, H); if (im) { g.globalAlpha = o.a ?? 1; g.drawImage(im, 0, 0, W, H); } else miss.add(k); g.restore();
}
function sIwan(t) { plate('iwan', t); const c = T('b3'), a = inout(t, Wd('b2', 'manuscript') - .1, c - .1, .6, .5); if (a > 0) { shadeBox(500, 890, W - 1000, 150, .8 * a, 60); txt('Penn LJS 51', W / 2, 935, { px: 56, w: 600, a }); txt('text about 1330–1361 · this copy probably 15th century', W / 2, 1000, { px: 28, it: true, a, c: [.93, .84, .68] }); } } // words only once the book fills the frame
const yx = y => lerp(250, 1670, (y - 820) / 680);
function sHist(t) {
  const t0 = T('b3'), k = Wd('b3', 'al-kindi') - .1, e = Wd('b3', 'europe') - .1, b5 = T('b5'), ms = Wd('b5', 'messages') - .3, b6 = T('b6'), end = RIF; hideAll(); look([0, 0, 5], [0, 0, 0], 30); light([2, 2, 3], [0, 0, 0], 20, 1); setDust(t, [0, 0, 2.5], 2.4, .6); render3d({ bloom: .8 });
  const y1 = 470, y2 = 760, A = ss(t0, t0 + 1.6, t), dot = (x, y, a, c = GOLD, r = 13) => { if (a <= 0) return; g.save(); g.globalAlpha = a; g.fillStyle = css(c); g.shadowColor = css(c); g.shadowBlur = 26; g.beginPath(); g.arc(x, y, r * back(a), 0, 7); g.fill(); g.restore(); };
  line(yx(820), y1, lerp(yx(820), yx(1500), A), y1, [.75, .6, .4], .7, 2.5); for (let c = 900; c <= 1500; c += 100) { const a = ss(t0 + .2 + (c - 900) / 500, t0 + .6 + (c - 900) / 500, t); line(yx(c), y1 - 9, yx(c), y1 + 9, [.75, .6, .4], .7 * a, 2); txt(String(c), yx(c), y1 + 42, { f: 'ui', px: 24, w: 500, a: a * .7, c: [.8, .68, .5], sh: 0 }); }
  txt('The first known accounts of breaking a cipher', W / 2, 230, { px: 54, a: inout(t, t0 + .9, e + .2, .7, .5) });
  const q = ss(k, k + .6, t); dot(yx(850), y1, q); txt('al-Kindī', yx(850), y1 - 58, { px: 50, w: 600, a: q }); txt('9th century', yx(850), y1 - 108, { px: 28, it: true, a: q * .9, c: [.93, .84, .68] });
  const u = ss(e, e + 1.8, t), fd = 1 - ss(b5 - .1, b5 + .5, t); if (u * fd > 0) { g.save(); g.globalAlpha = fd; g.strokeStyle = css(RED); g.shadowColor = css(RED); g.shadowBlur = 14; g.lineWidth = 4; g.setLineDash([u * 1700, 1700]); g.beginPath(); g.moveTo(yx(850) + 95, y1 - 90); g.quadraticCurveTo(yx(1150), y1 - 400, yx(1450), y1 - 26); g.stroke(); g.restore(); txt('some 600 years', yx(1150), y1 - 130, { px: 54, w: 600, a: fd * ss(e + .9, e + 1.5, t), c: [1, .6, .48] }); dot(yx(1450), y1, fd * ss(e + 1.5, e + 2, t), RED); txt('Europe', yx(1450) + 10, y1 + 100, { px: 46, w: 600, a: fd * ss(e + 1.5, e + 2, t) }); }
  const r1 = ss(b5, b5 + .6, t); txt('Treatises on codebreaking', yx(1160), y1 - 190, { px: 48, a: r1 }); [[1229, 'Ibn Dunaynīr', -52], [1268, 'Ibn ʿAdlān', -104]].forEach(([y, n, dy], i) => { const a = ss(b5 + .3 + i * .3, b5 + .8 + i * .3, t); dot(yx(y), y1, a); line(yx(y), y1 - 16, yx(y), y1 + dy + 24, GOLD, .4 * a, 2); txt(n, yx(y), y1 + dy, { px: 34, a }); });
  const r2 = ss(ms, ms + .8, t), hit = ss(b6 + .2, b6 + .9, t); g.save(); g.globalAlpha = r2 * .8; g.strokeStyle = css([.75, .6, .4]); g.lineWidth = 2.5; g.setLineDash([4, 14]); g.beginPath(); g.moveTo(yx(820), y2); g.lineTo(lerp(yx(820), yx(1500), r2), y2); g.stroke(); g.restore(); txt('The messages themselves', yx(1000), y2 - 60, { px: 48, a: r2, c: mixc([1, .62, .5], CREAM, hit) });
  if (hit > 0) { g.save(); g.globalAlpha = hit; g.fillStyle = css(GOLD); g.shadowColor = css(GOLD); g.shadowBlur = 50; const w = (yx(1361) - yx(1330)) * back(hit); g.fillRect(yx(1345.5) - w / 2, y2 - 26, w, 52); g.restore(); txt('this book', yx(1345.5), y2 + 78, { px: 56, w: 600, a: hit, c: GOLD, glow: 20 }); txt('about 1330–1361', yx(1345.5), y2 + 132, { px: 28, it: true, a: hit, c: [.93, .84, .68] }); }
}
function sRiffle(t) {
  const b7 = T('b7'), end = T('b4'), d = ss(b7 - .4, b7 + .6, t); plate('riffle', t, { a: lerp(1, .26, d) }); const n = Wd('b6', 'more') - .1, q = inout(t, n, b7 - .2, .4, .5);
  if (q > 0) { shadeBox(560, 850, W - 1120, 200, .85 * q, 70); const v = Math.round(200 * out((t - n) / 1.6)); txt(v + (v >= 200 ? '+' : ''), W / 2 - 170, 945, { px: 120, w: 600, a: q, c: GOLD, glow: 20 }); txt('messages', W / 2 + 150, 955, { px: 58, a: q }); }
  const k = Wd('b7', 'magnificent') - .5, a = inout(t, k, end - .1, .8, .5); if (a > 0) { txt('“It is truly a magnificent discovery.”', W / 2, 470, { px: 78, it: true, a, glow: 10 }); txt('Klaus Schmeh, cipher expert and author · klausschmeh.net, 20 December 2026', W / 2, 570, { px: 32, a: a * ss(k + .6, k + 1.2, t), c: GOLD }); }
}
function sBack(t) { plate('back', t); }

// ---------- page close-up helper: page to one side, text on the other
function closeUp(f, u, v, d, { side = 1, ry = -.16, drift = 0, up = 0, fov = 30 } = {}) { const p = P[f]; p.at(0, 0, 0, 0, side * ry * -1, 0); const q = p.pt(u, v, 0); look([q[0] - side * d * .235 + drift, q[1] - up, q[2] + d], [q[0] - side * d * .235, q[1], q[2]], fov); return q; }
const hl = (f, n, a, x0, x1) => { const b = L(f, n).box; return [[x0 ?? b[0], b[1], x1 ?? b[2], b[3]], a]; };

function sAuthor(t) {
  const c0 = T('c1'), c2 = T('c2'), end = T('d1');
  if (t < c0 - .1) { const t0 = T('b4'), u = ss(t0 - .3, c0, t); closeUp('39r', .60, lerp(.42, .44, u), lerp(2.65, 2.35, u), { drift: .05 * u, side: 1.05 }); P['39r'].op(1).dim(lerp(1, .33, ss(t0 + 1.9, t0 + 2.5, t))).hl(hl('39r', 6, 1)); light([1.8, 1.4, 1.8], [0, .2, 0], 34, 1); setDust(t, [0, 0, .8], 1.2, .5); render3d({ bloom: .3 });
    shadeBox(60, 330, 760, 380, .55, 80); const a = inout(t, t0 + 2.0, c0 + .1); txt('“I solved it at once,', 440, 440, { px: 62, a, it: true }); txt('straight from the pen,', 440, 520, { px: 62, it: true, a: a * ss(t0 + 2.4, t0 + 2.8, t) }); txt('because of its ease.”', 440, 600, { px: 62, it: true, a: a * ss(t0 + 2.8, t0 + 3.2, t) }); chip('f. 39r', 440, 690, a); return; }
  const m = Wd('c1', 'my'), an = Wd('c1', 'and');
  if (t < an - .05) { const u = ss(c0 - .3, an, t); closeUp('102v', .48, .535, lerp(2.5, 2.05, u), { drift: -.05 * u }); P['102v'].op(1).dim(lerp(1, .3, ss(m - .4, m, t))).hl(hl('102v', 8, 1, .20, .77)); light([1.9, 1.2, 1.7], [0, 0, 0], 34, 1); setDust(t, [0, 0, .8], 1.2, .5); render3d({ bloom: .3 }); shadeBox(60, 380, 760, 300, .55, 80); const a = inout(t, m - .1, an + .2, .3, .2); txt('“in my book,', 440, 460, { px: 66, it: true, a }); txt('Miftāḥ al-kunūz”', 440, 545, { px: 66, it: true, a: a, c: GOLD }); chip('The Key to the Treasures · f. 102v', 440, 640, a); return; }
  if (t < c2 - .15) { const u = ss(an - .2, c2, t); closeUp('50r', .755, .475, lerp(2.0, 1.6, u), { drift: .05 * u }); const k = Wd('c1', 'ancestor'); P['50r'].op(1).dim(lerp(1, .3, ss(k - .2, k + .2, t))).hl(hl('50r', 7, 1, .565, .95)); light([1.9, 1.2, 1.7], [0, .1, 0], 34, 1); setDust(t, [0, 0, .8], 1.2, .5); render3d({ bloom: .3 }); shadeBox(60, 380, 760, 300, .55, 80); const a = inout(t, k + .1, c2 + .1, .3, .2); txt('“the remote ancestor', 440, 460, { px: 60, it: true, a }); txt('is al-Durayhim”', 440, 540, { px: 60, it: true, a, c: GOLD }); chip('f. 50r', 440, 640, a); return; }
  const u = t - c2; hideAll(); look([0, 0, 5], [0, 0, 0], 34); light([2, 2, 3], [0, 0, 0], 30, 1); wall.set({ T: t + 40, mode: 0, op: .55, dark: 0, gather: 0, sweep: -1, src: [0, -2.2, -1.5] }); setDust(t, [0, 0, 1.5], 2.6, .8); render3d({ bloom: .9 });
  const a = inout(t, c2, end + .05, .5, .35), rv = ss(c2 + .1, c2 + 1.6, t); g.save(); g.beginPath(); g.rect(W * .84 - W * .7 * rv, 0, W, H); g.clip(); ar('ابن الدريهم', W / 2, 420, { px: 250, w: 700, a, c: [1, .85, .55], glow: 50, gc: GOLD }); g.restore();
  txt('Ibn al-Durayhim', W / 2, 640, { px: 84, w: 600, a: a * ss(c2 + 1, c2 + 1.6, t) }); txt('cryptologist, 1312–1361 · very probably the author', W / 2, 725, { px: 34, it: true, a: a * ss(c2 + 1.4, c2 + 2, t), c: [.93, .84, .68] });
}

// ---------- 4. keys, the wall, the seven
const DW = Wd('d1', 'two') - .35;
function sKeys(t) {
  const d1 = T('d1'), d2 = T('d2'), end = T('e1');
  if (t < DW) {
    const u = t - d1 + .3, p = P['57v']; p.at(0, 0, 0); const kk = Wd('d1', 'not'); const f = p.pt(.36, .45, 0); look([f[0] + .02 * u, f[1] - .02, lerp(1.75, 2.0, ss(0, 4, u))], [f[0], f[1], 0], 34); p.op(1).dim(lerp(1, .22, ss(kk, kk + .8, t))); light([1.8, 1.3, 1.8], [0, 0, 0], 36, 1); S['57'].rest(0);
    const seen = {}, its = S['57'].items.filter(i => i.l); its.forEach(it => { if (!(it.s in seen)) seen[it.s] = Object.keys(seen).length; }); const n = Object.keys(seen).length;
    const lab = []; its.forEach((it, j) => { const k = seen[it.s], q = ss(0, 1, (t - kk - .1 - k * .07 - rnd(j) * .25) / 1.2), h = S['57'].home(it, .04), cx = k % 6, cy = Math.floor(k / 6), tg = [f[0] + .56 - cx * .222, f[1] + .40 - cy * .215, .3]; it.a = ss(kk - .5, kk, t); it.col = mixc(INK, GOLD, ss(kk - .4, kk + .1, t)); it.pos = [lerp(h[0], tg[0], q), lerp(h[1], tg[1], q) + Math.sin(q * 3.14) * .08, lerp(h[2], tg[2], q)]; it.sc = lerp(1, .95, q); if (q > .98 && !lab[k]) lab[k] = [tg, it.l, 0]; });
    S['57'].flush(); setDust(t, [0, 0, .8], 1.2, .5); render3d({ bloom: .9 }); lab.forEach((l, k) => { const s = proj([l[0][0], l[0][1] - .1, .3]); ar(l[1], s[0], s[1], { px: 46, w: 700, c: [1, .5, .35], glow: 10, gc: RED, a: ss(kk + 1.3 + k * .06, kk + 1.7 + k * .06, t) }); }); chip('f. 57v: one of the rebuilt keys', W / 2, 1000, inout(t, kk + .9, DW + .1)); return;
  }
  hideAll(); const u = t - DW, m = 1.0, ga = ss(0, 1, (t - d2 - .4) / 3.2), dk = ss(d2 - .2, d2 + .9, t), z = lerp(-6.1, 4.6, ss(0, d2 + .3 - DW, u)); const zz = lerp(z, 5.2, ga);
  look([lerp(.8 * Math.sin(u * .25), 0, ga), lerp(.4 - .1 * u, 0, ga), zz], [lerp(1.8 * Math.sin(u * .16 - .4), 0, ga), 0, -7], lerp(62, 42, ga)); wall.set({ T: t, mode: 1, op: 1, dark: dk, gather: ga, sweep: lerp(-.1, 1.2, clamp(u / (d2 - DW))) });
  setDust(t, [0, 0, 2], 3, .8); render3d({ bloom: 1 });
  const a = Wd('d1', 'two'), b = Wd('d1', 'fourteen'); const q = inout(t, a, b), r = inout(t, b, d2 + .1); if (q + r > 0) shadeBox(480, 400, W - 960, 290, .75 * Math.max(q, r), 90);
  txt('200', W / 2, 500, { px: 220, w: 600, a: q, c: GOLD, glow: 40 }); txt('alphabets rebuilt', W / 2, 645, { px: 50, a: q }); if (r > 0) { const v = Math.round(14000 * out((t - b) / .9)); txt(v.toLocaleString('en-US'), W / 2, 500, { px: 220, w: 600, a: r, c: GOLD, glow: 40 }); txt('signs', W / 2, 645, { px: 50, a: r }); }
  const s7 = Wd('d2', 'seven'), c7 = inout(t, s7 - .1, end + .2); if (c7 > 0) { txt('Seven left', W / 2, 230, { px: 110, w: 600, a: c7, c: [1, .62, .5], glow: 30, gc: RED }); }
}

// HUD: the seven
const SOLVE = [E('e2') - 1.4, E('e2') - 1.0, E('f2') - .5, E('g2') - 1.0, E('h1') - .3, T('i2') - .2, 1e9];
function hud(t) {
  const a = inout(t, T('e1') + .1, T('m1') - .3, .6, .5); if (a <= 0) return; const w = 62, x0 = W / 2 - 3 * w, y = 62; shadeBox(x0 - 70, 0, w * 6 + 140, 118, .85 * a, 30);
  for (let i = 0; i < 7; i++) { const s = ss(SOLVE[i], SOLVE[i] + .4, t), pop = 1 + .6 * Math.sin(Math.PI * clamp((t - SOLVE[i]) / .5)), last = i === 6 && t > T('j1'), x = x0 + i * w, r = 17 * pop; g.save(); g.globalAlpha = a; g.beginPath(); g.arc(x, y, r, 0, 7); if (s > 0) { g.shadowColor = css(GOLD); g.shadowBlur = 20 + 30 * (pop - 1); g.fillStyle = css(GOLD, s); g.fill(); g.shadowBlur = 0; g.strokeStyle = '#2a1605'; g.lineWidth = 3.4; g.lineCap = g.lineJoin = 'round'; g.beginPath(); g.moveTo(x - 7, y + 1); g.lineTo(x - 2, y + 6); g.lineTo(x + 8, y - 6); g.globalAlpha = a * s; g.stroke(); } else { g.strokeStyle = css(RED, last ? .6 + .4 * Math.sin(t * 6) : .85); g.lineWidth = 2.6; g.stroke(); } g.restore(); }
}

// ---------- 5. one and two: the pattern search
const S12 = S['12b'].items; const freq = {}; S12.forEach(i => freq[i.s] = (freq[i.s] || 0) + 1);
function sTwo(t) {
  const e1 = T('e1'), e2 = T('e2'), end = T('f1'), th = Wd('e2', 'there') - .05, p = P['12v'];
  if (t < e2 + .1) {
    const u = ss(e1 - .4, e2, t); closeUp('12v', .36, lerp(.60, .62, u), lerp(2.9, 2.6, u), { drift: .08 * u, up: .1 }); const n = Wd('e1', 'note'); p.op(1).dim(lerp(1, .38, ss(e1 + .3, e1 + .9, t))).hl(hl('12v', 5, ss(n - .2, n + .2, t), .02, .30), hl('12v', 6, ss(n - .1, n + .3, t), .60, .72)); light([1.8, 1.3, 2], [0, 0, 0], 40, 1);
    for (const [k, c, d] of [['12a', GOLD, 0], ['12b', [1, .52, .36], .45]]) { S[k].rest(0); S[k].items.forEach((it, j) => { const q = ss(0, .4, t - e1 - .3 - d - j * .012); it.a = q; it.col = mixc(INK, c, q); it.pos = S[k].home(it, .03 + .05 * q); }); S[k].flush(); }
    setDust(t, [0, 0, .9], 1.4, .5); render3d({ bloom: .8 }); shadeBox(80, 380, 720, 300, .5, 80); const a = inout(t, n + .3, e2 + .1); txt('“He solved it,', 440, 460, { px: 62, it: true, a }); txt('and wrote nothing on it.”', 440, 540, { px: 62, it: true, a }); chip('f. 12v: two verses, two alphabets', 440, 640, a); return;
  }
  hideAll(); look([0, 0, 5], [0, 0, 0], 30); light([2, 2, 3], [0, 0, 0], 20, 1); const u = t - e2 - .1;
  S['12b'].mesh.visible = true; const ph = PH / 1080 * 1.03; const rows = [S12.slice(0, 17), S12.slice(17)]; const px2 = (x, y) => [(x - W / 2) / H * 2.679, -(y - H / 2) / H * 2.679, 0]; const cell = [];
  rows.forEach((r, ri) => r.forEach((it, j) => { const x = W / 2 + 98 * ((r.length - 1) / 2 - j), y = 400 + ri * 230, q = back(ss(0, 1, (u - j * .035 - ri * .15) / .7)), P0 = px2(x, y); it.pos = [P0[0], P0[1] + (1 - q) * .5, 0]; it.sc = 1.75; it.a = clamp(q); const rep = freq[it.s] > 1; const lit = ss(th, th + .25, t); it.col = mixc(rep ? GOLD : [.6, .5, .38], [1, .86, .55], lit); cell.push([x, y, it, ri]); }));
  S['12b'].flush(camQuat()); setDust(t, [0, 0, 2.5], 2.2, .5);
  render3d({ bloom: .9 }); // verses streaming behind
  const fnd = ss(th - .15, th + .35, t); g.save(); for (let i = 0; i < 30; i++) { const lay = i % 3, y = 130 + (i * 67.3) % 870, sp = (260 + 420 * rnd(i)) * (1 - .0 * fnd), len = 2600; const x = ((t * sp + rnd(i + 9) * len) % len) - 300; const s = VS[(i * 7 + Math.floor((t * sp + rnd(i + 9) * len) / len)) % VS.length]; const near = Math.abs(y - 515) < 230; ar(s, x, y, { px: 26 + lay * 9, a: (.10 + .07 * lay) * (near ? .45 : 1) * ss(.2, 1.2, u) * (1 - .85 * fnd), c: [.95, .82, .6], sh: 0 }); } g.restore();
  // arcs that join equal signs
  const pa = Wd('e2', 'same') - .1, by = {}; cell.forEach(c => (by[c[2].s] ??= []).push(c)); let k = 0; for (const s in by) if (by[s].length > 1) { const q = ss(pa + k * .07, pa + .6 + k * .07, t) * (1 - .8 * fnd); k++; if (q > 0) for (let i = 1; i < by[s].length; i++) { const A = by[s][i - 1], B = by[s][i]; g.save(); g.globalAlpha = q; g.strokeStyle = css(mixc(GOLD, RED, rnd(k * 3.3))); g.shadowColor = css(GOLD); g.shadowBlur = 12; g.lineWidth = 3.2; g.beginPath(); const same = A[3] === B[3], h = same ? Math.abs(A[0] - B[0]) * .22 + 26 : 0; g.setLineDash([q * 1400, 1400]); g.moveTo(A[0], A[1] + (same ? -46 : 50)); if (same) g.quadraticCurveTo((A[0] + B[0]) / 2, A[1] - 46 - h, B[0], B[1] - 46); else g.bezierCurveTo(A[0], A[1] + 110, B[0], B[1] - 120, B[0], B[1] - 50); g.stroke(); g.restore(); } }
  cell.forEach((c, i) => { const q = ss(th + i * .012, th + .3 + i * .012, t); if (q > 0) ar(c[2].l, c[0], c[1] + 72, { px: 50 * back(q), w: 700, c: [1, .5, .34], a: q, glow: 12, gc: RED }); });
  const n = Wd('e2', 'eight'), ct = inout(t, n - .1, th, .3, .2); if (ct > 0) { const v = Math.floor(788143 * clamp((t - n) / (th - n))); txt(v.toLocaleString('en-US') + ' lines searched', W / 2, 212, { f: 'ui', px: 34, w: 500, a: ct, c: GOLD }); }
  const f = inout(t, th + .7, end + .1); if (f > 0) { shadeBox(260, 790, W - 520, 200, .7 * f, 60); txt('She says: “Ask Yaḥyā ibn Aktham for a favour.”  I said: “Ask Him, the Lord.”', W / 2, 850, { px: 40, it: true, a: f }); txt('attributed to ʿAbd al-Ṣamad ibn al-Muʿadhdhal, died about 854', W / 2, 915, { px: 28, a: f * .9, c: GOLD }); }
}

// ---------- 6. three: the line above
function sThree(t) {
  const f1 = T('f1'), f2 = T('f2'), end = T('g1'), p = P['30v'], al = Wd('f1', 'line') - .1, its = S['30'].items; const src = [...'الشيخمنوسطنجدلامنالاكناف'];
  if (t < f2 - .05) {
    const u = ss(f1 - .4, f2, t); closeUp('30v', .36, lerp(.45, .455, u), lerp(2.15, 1.95, u), { drift: -.04 * u, ry: -.08, side: .72 }); p.op(1).dim(lerp(1, .32, ss(al - .2, al + .4, t))).hl(hl('30v', 5, ss(al, al + .3, t), .02, .58)); light([1.7, 1.3, 1.8], [0, 0, 0], 38, 1); S['30'].rest(0); const lab = [];
    its.slice(0, 24).forEach((it, j) => { const q = ss(0, .3, t - al - 1.0 - j * .055); it.a = ss(f1, f1 + .5, t); it.col = mixc([.9, .3, .2], GOLD, q); it.pos = S['30'].home(it, .04); if (q > 0) lab.push([it, j, q]); }); S['30'].flush(); setDust(t, [0, 0, .8], 1.2, .5); render3d({ bloom: .8 });
    const LB = L('30v', 5).box; lab.forEach(([it, j, q]) => { const a = proj(p.pt(lerp(.58, .04, j / 23), (LB[1] + LB[3]) / 2)), b = proj(p.pt(it.u, it.b[3] + .012)); const e = q; ar(src[j], lerp(a[0], b[0], e), lerp(a[1], b[1] + 6, e) - Math.sin(e * 3.14) * 30, { px: 40, w: 700, a: Math.min(1, q * 2), c: [1, .52, .36], glow: 10, gc: RED }); });
    shadeBox(40, 400, 520, 260, .5, 70); const a = inout(t, al + .2, f2 + .1); txt('The line in clear', 315, 445, { px: 52, a }); txt('opens the cipher', 315, 515, { px: 52, a: a * ss(al + 1, al + 1.5, t), c: GOLD }); chip('f. 30v', 315, 610, a); return;
  }
  const u = t - f2; hideAll(); const q = back(ss(0, 1, (u - .2) / 1.3)), y = -.25; P['30v'].at(1.02, y, 0, 0, -.12, 0).op(1).dim(.75).hl(hl('30v', 13, 1)); P['4r'].at(lerp(-4.2, -.98, q), y + .0, .1, 0, .12 + (1 - q) * .9, 0).op(1).dim(.62).hl(hl('4r', 1, 1), hl('4r', 2, .0), hl('4r', 4, ss(1.4, 1.8, u)), hl('4r', 5, ss(1.5, 1.9, u)), hl('4r', 6, ss(1.6, 2.0, u)), hl('4r', 7, ss(1.7, 2.1, u))); light([1.5, 2, 3.4], [0, 0, 0], 74, 1); look([0, .15, lerp(5.2, 4.7, ss(0, 5, u))], [0, .12, 0], 30);
  S['30'].rest(0); its.forEach(it => { it.a = it.n === 13 ? .95 : 0; it.col = GOLD; it.pos = S['30'].home(it, .04); }); S['30'].flush(); S['4'].rest(0); S['4'].items.forEach((it, j) => { it.a = ss(.9 + j * .03, 1.2 + j * .03, u); it.col = GOLD; it.pos = S['4'].home(it, .04); }); S['4'].flush(); setDust(t, [0, 0, 2], 2, .5); render3d({ bloom: .8 });
  const a = inout(t, f2 + .8, end + .1); chip('f. 30v', 1500, 1010, a); chip('f. 4r: the answer, word for word', 480, 1010, a);
}

// ---------- 7. four: two halves
function sFour(t) {
  const t0 = T('g1'), end = T('h1'), hf = SPLIT + .1, jn = Wd('g2', 'joined') - .1, u = t - SPLIT; hideAll();
  if (t < SPLIT) { plate('half', t); const c = inout(t, t0 + .3, HALF + .1), n = clamp((t - HALF - .2) / 2.6), b = inout(t, HALF + .2, SPLIT + .2); chip('f. 3v: the cipher breaks off', W / 2, 1000, c); if (b > 0) { shadeBox(660, 860, W - 1320, 190, .85 * b, 60); txt(String(Math.max(1, Math.round(46 * n))), W / 2 - 130, 950, { px: 110, w: 600, a: b, c: GOLD, glow: 16 }); txt('leaves', W / 2 + 80, 958, { px: 54, a: b }); } return; }
  const q = ss(0, 1, (t - jn) / 1.4), B3 = L('3v', 12).box, v3 = .885, v49 = .118, sc = 1.25; const yj = -.10; // the torn edges meet at yj
  const gap = lerp(.50, -.02, q), sx = ss(hf - .1, hf + .7, t);
  P['3v'].at(.12 - (.5 - .5) + 0, yj + gap * .8 - (.5 - v3) * PH * sc, 0, 0, 0, 0, sc).op(1).clip(.735, v3).dim(1); P['49r'].at(lerp(-4, -.30, sx), yj - gap * .8 - (.5 - v49) * PH * sc, .02, 0, 0, (1 - sx) * .2, sc).op(1).clip(v49, .335).dim(1);
  light([1.2, 1.8, 2.6], [0, 0, 0], 60, 1); { const ly = lerp(-.02, -.30, q); look([0, ly, lerp(4.0, 3.5, ss(0, 7, u))], [0, ly, 0], 30); };
  const ga = (k, d) => { S[k].rest(0); S[k].items.forEach((it, j) => { const g1 = ss(0, .3, t - jn - 1.3 - (d + j) * .018); it.a = k === '49' && it.n === 4 ? 0 : .95 * g1; it.col = mixc(INK, [.80, .30, .05], g1); it.pos = S[k].home(it, .02); it.sc = sc; }); S[k].flush(); }; ga('3', 0); ga('49', 28);
  setDust(t, [0, 0, 2], 1.6, .5); render3d({ bloom: .5 });
  const c = inout(t, SPLIT, jn + .2), e = inout(t, hf + .3, jn + .2); chip('f. 3v', 240, 330, c); chip('f. 49r', 1690, 790, e); txt('46 leaves apart', W / 2, 548, { px: 64, w: 600, c: GOLD, a: e, glow: 16 });
  const f = inout(t, jn + 1.8, end + .1); if (f > 0) { shadeBox(150, 850, W - 300, 230, .92 * f, 50); txt('“At forenoon the cooing doves called on the ban-trees of Salʿ …', W / 2, 915, { px: 44, it: true, a: f }); txt('They shed my blood, and they know nothing of longing.”', W / 2, 980, { px: 44, it: true, a: f * ss(jn + 2.8, jn + 3.4, t) }); }
}

// ---------- 8. five: two dots
const cup1 = S['88'].items.filter(i => i.n === 11 && i.l === 'ع')[0], cup2 = S['88'].items.filter(i => i.n === 12 && i.l === 'ع')[0];
function sFive(t) {
  const t0 = T('h1'), end = T('i1'), rd = Wd('h1', 'reader') - .3, dt = Wd('h1', 'two') - .3, sv = Wd('h1', 'single') - .3;
  if (t < rd) { const u = ss(t0 - .4, rd, t); closeUp('89r', .61, lerp(.21, .20, u), lerp(2.4, 1.95, u), { drift: .04 * u, ry: -.1 }); P['89r'].op(1).dim(lerp(1, .45, ss(t0 + .7, t0 + 1.2, t))).hl(hl('89r', 1, 1), hl('89r', 2, 1)); light([1.8, 1.3, 1.4], [0, .7, 0], 34, .9); setDust(t, [0, .7, .5], 1, .5); render3d({ bloom: .3 }); chip('f. 89r: the answer, torn', 440, 560, inout(t, t0 + .6, rd + .1)); return; }
  const p = P['88v'], u = ss(rd - .3, sv, t); const k = ss(dt - .2, dt + .9, t), m = ss(sv - .2, sv + .5, t); p.at(0, 0, 0); const mu = (cup1.u + cup2.u) / 2, mv = (cup1.v + cup2.v) / 2, a = p.pt(lerp(.36, mu, k), lerp(.70, mv, k), 0); look([a[0] - lerp(.25, 0, k), a[1], lerp(2.0, .62, k)], [a[0] - lerp(.25, 0, k), a[1], 0], 32); p.op(1).dim(lerp(lerp(1, .5, k), .13, m)); light([1.6, 1, 1.5], [a[0], a[1], 0], 32, 1);
  S['88'].rest(0); S['88'].items.forEach((it, j) => { const c = it === cup1 || it === cup2; it.a = c ? k * (1 - .9 * m) : 0; it.col = GOLD; it.pos = S['88'].home(it, .02); }); S['88'].flush(); setDust(t, [a[0], a[1], .4], .8, .5); render3d({ bloom: .9 });
  if (k > 0 && m < 1) for (const c of [cup1, cup2]) { const s = proj(p.pt(c.u, c.v)); g.save(); g.globalAlpha = k * (1 - m); g.strokeStyle = css(RED); g.lineWidth = 5; g.shadowColor = css(RED); g.shadowBlur = 18; g.beginPath(); g.arc(s[0], s[1], 92, -1.6, -1.6 + 6.283 * k); g.stroke(); g.restore(); }
  chip('f. 88v: a cup with a dot is another letter', W / 2, 1000, inout(t, dt + .4, sv + .1)); chip('found by Cameron Wendt', 235, 540, inout(t, rd + .2, sv + .1));
  if (m > 0) { const v = Math.max(1, Math.round(2854852 * (1 - out((t - sv) / 1.5)))); const e = inout(t, sv, end + .1); txt(v.toLocaleString('en-US'), W / 2, 330, { px: 150, w: 600, a: e, c: GOLD, glow: 34 }); txt(v > 1 ? 'places it could sit' : 'place it fits', W / 2, 440, { px: 40, a: e }); const f = e * ss(sv + 1.1, sv + 1.7, t); ar('يوم الغدير لقالت ليلة الغار', W / 2, 610, { px: 84, w: 700, a: f, c: [1, .88, .62], glow: 20, gc: GOLD }); txt('“If I said ‘the day of al-Ghadīr’,', W / 2, 765, { px: 48, it: true, a: f }); txt('she would say ‘the night of the Cave’.”', W / 2, 830, { px: 48, it: true, a: f }); }
}

// ---------- 9. six: the old fur
const I98 = S['98'].items, ROW = [13, 13, 11, 14], AL = [...'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'], ordr = {}; { const c = {}; I98.forEach(i => c[i.s] = (c[i.s] || 0) + 1); Object.keys(c).sort((a, b) => c[b] - c[a]).forEach((s, i) => ordr[s] = i); }
const inferred = new Set(I98.filter(i => i.l === 'د' || i.l === 'ث').map(i => i.i));
const VERSE = [['لي فروةٌ لم أرضَها', 'I have a fur that did not please me;', 'i'], ['طولاً جعلتُ عرضَها', 'I turned its width to length.', 'turned'], ['عتيقةٌ دبّرتُها', 'An old one, I made it do:', 'old'], ['فاعجبْ ورثتُ أرضَها', 'now marvel, I have inherited its land!', 'marvel']];
function sSix(t) {
  const t0 = T('i1'), i2 = T('i2'), end = T('j1') - .7, js = Wd('i1', 'just') - .1, hn = Wd('i1', 'computer'), lk = Wd('i1', 'out') - .2, p = P['98v']; p.at(0, 0, 0);
  const u = t - t0, fl = ss(js, js + .1, t), D0 = 2.55, f = p.pt(.36, .69, 0); look([f[0], f[1], lerp(2.0, D0, ss(t0 - .3, js + 1, t))], [f[0], f[1], 0], 32); p.op(1 - ss(i2 - .2, i2 + .5, t) * .75).dim(lerp(1, .10, ss(js, js + .8, t))); light([1.8, 1, 1.9], [0, -.4, 0], 38, 1); S['98'].rest(0);
  const vh = 2 * D0 * Math.tan(16 * Math.PI / 180), wpt = (x, y) => [f[0] + (x - W / 2) / H * vh, f[1] - (y - H / 2) / H * vh, .10]; let i = 0; const cells = []; const gone = ss(i2 - .35, i2 + .1, t);
  ROW.forEach((n, r) => { for (let j = 0; j < n; j++, i++) { const it = I98[i], q = ss(0, 1, (t - js - i * .012) / .9), h = S['98'].home(it, .03), x = W / 2 + 104 * ((n - 1) / 2 - j), y = 245 + r * 200, g0 = wpt(x, y); it.a = ss(t0 - .1, t0 + .4, t) * (1 - gone); it.col = mixc(INK, inferred.has(i) && t > lk ? RED : GOLD, ss(t0 + .2, js, t)); it.pos = [lerp(h[0], g0[0], q), lerp(h[1], g0[1], q), lerp(h[2], .10, q) + Math.sin(q * 3.14) * .2]; it.sc = lerp(1, 1.0, q); cells.push([x, y, it, i]); } });
  S['98'].flush(); setDust(t, [f[0], f[1], 1], 1.5, .5); render3d({ bloom: .9 });
  if (t > hn - .2 && gone < 1) cells.forEach(([x, y, it, i]) => { const a = ss(hn - .2 + rnd(i) * .3, hn + .2 + rnd(i) * .3, t) * (1 - gone), lt = lerp(hn + .9, lk + .3, ordr[it.s] / 17), done = t > lt, c = done ? it.l : AL[Math.floor(rnd(i * 3 + Math.floor(t * 18)) * 28)], pop = 1 + .5 * (1 - clamp((t - lt) / .3)) * (done ? 1 : 0); ar(c, x, y + 78, { px: 50 * pop, w: 700, a: a * (done ? 1 : .42), c: done ? (inferred.has(i) ? [1, .5, .36] : [1, .9, .68]) : [.75, .62, .45], glow: done ? 12 : 0, gc: GOLD, sh: 0 }); if (done && inferred.has(i)) { g.save(); g.globalAlpha = a; g.strokeStyle = css(RED, .9); g.lineWidth = 2; g.setLineDash([6, 5]); g.beginPath(); g.roundRect(x - 44, y - 48, 88, 162, 12); g.stroke(); g.restore(); } });
  chip('f. 98v: 51 signs, no answer in the book', W / 2, 1035, inout(t, t0 + .4, hn + .1)); chip('15 of the 17 signs from the cipher alone; 2 inferred (red)', W / 2, 1035, inout(t, lk + .2, i2 + .1));
  if (t > i2 - .3) VERSE.forEach((v, k) => { const s = Wd('i2', v[2]) - .15, a = ss(s, s + .5, t) * (1 - ss(end + .25, end + .7, t)), nx = k < 3 ? Wd('i2', VERSE[k + 1][2]) : 1e9, on = 1 - .55 * ss(nx - .1, nx + .4, t); const y = 205 + k * 215; ar(v[0], W / 2, y + (1 - out(a)) * 30, { px: 94, w: 700, a: a * on, c: [1, .85, .55], glow: 30 * on, gc: GOLD }); txt(v[1], W / 2, y + 92 + (1 - out(a)) * 30, { px: 42, it: true, a: a * lerp(.6, 1, on) }); });
}

// ---------- 10. seven: the lion
function sSeven(t) {
  const t0 = T('j1') - .7, j1 = T('j1'), li = Wd('j1', 'lion') - .2, sc = Wd('j1', 'second') - .3, j2 = T('j2'), end = T('m1'), p = P['1r'], u = t - t0, w = ss(j2 - .2, end, t);
  closeUp('1r', .58, lerp(.33, .345, ss(j1, j2, t)), lerp(2.8, 2.2, ss(t0, sc, t)), { drift: lerp(.25, -.1, ss(t0, end, t)), up: .12, ry: -.14 }); const lx = lerp(-2.2, 2.0, ss(t0, end, t)); light([lx, 1.1, 1.5], [.1, .4, 0], 26, .55); p.op(1).dim(lerp(1, .42, ss(li - .2, li + .5, t)) * (1 - .4 * w)).hl(hl('1r', 2, .22 * (1 - ss(sc, sc + .4, t)) * ss(li, li + .4, t)), hl('1r', 3, .22 * (1 - ss(sc, sc + .4, t)) * ss(li, li + .4, t)));
  S['1a'].rest(0); S['1a'].items.forEach((it, j) => { const q = ss(0, .35, t - li - j * .03); it.a = q; it.col = mixc(INK, GOLD, q); it.pos = S['1a'].home(it, .035); }); S['1a'].flush();
  S['1b'].rest(0); S['1b'].items.forEach((it, j) => { const q = ss(0, .4, t - sc - j * .025), fl = .65 + .35 * Math.sin(t * (5 + 4 * rnd(j)) + j * 2), d = ss(0, 1, (t - j2 - .9 - rnd(j) * .7) / 2.4), h = S['1b'].home(it, .04); it.a = q * fl * (1 - d); it.col = RED; it.pos = [h[0] + d * (rnd(j + 5) - .3) * .5, h[1] + d * (.15 + .4 * rnd(j + 2)), h[2] + d * .7 * rnd(j + 7)]; it.sc = 1 + d * .4; it.rot = d * (rnd(j) - .5) * 2.4; }); S['1b'].flush();
  setDust(t, [0, .4, .8], 1.3, .9); render3d({ bloom: .9 }); shadeBox(60, 330, 780, 400, .55, 90);
  const a = inout(t, li + .1, sc + .1); txt('“At the gate of the', 440, 430, { px: 54, it: true, a }); txt('Commander of the Faithful', 440, 500, { px: 54, it: true, a, c: GOLD }); txt('is a lion …”', 440, 570, { px: 54, it: true, a }); chip('f. 1r, verse 1', 440, 660, a);
  const b = inout(t, j2 - .05, end + .1, .3, .4); txt('36', 440, 470, { px: 230, w: 600, a: b, c: [1, .45, .32], glow: 40, gc: RED }); txt('signs, still silent', 440, 635, { px: 48, a: b });
}

// ---------- 11. credit, then back to the trees
function sCredit(t) {
  const t0 = T('k1'), end = T('z1') - .7; hideAll(); look([1.2 * Math.sin(t * .1), .2, 3.6], [1.5 * Math.sin(t * .08 + 1), 0, -7], 55); wall.set({ T: t, mode: 1, op: .32, dark: 0, gather: 0, sweep: lerp(0, 1, ss(t0, end, t)) }); setDust(t, [0, 0, 2], 2.5, .6); render3d({ bloom: .7 });
  shadeBox(300, 280, W - 600, 480, .75, 110); const a = inout(t, t0 - .1, end + .2); txt('Readings made with AI,', W / 2, 370, { px: 66, w: 600, a }); txt('checked against Penn’s photographs', W / 2, 450, { px: 66, w: 600, a }); const b = a * ss(t0 + 1.8, t0 + 2.4, t); txt('Checked, corrected or solved in part by', W / 2, 565, { px: 30, it: true, a: b, c: [.85, .75, .6] }); txt('Brice Dudout  ·  Cameron Wendt  ·  Alan Elbaum', W / 2, 620, { px: 42, a: b, c: GOLD }); txt('Most still await an expert in Arabic', W / 2, 705, { px: 34, it: true, a: a * ss(Wd('k1', 'most') - .1, Wd('k1', 'most') + .4, t) });
}
const Z = ['z2', 'z3', 'z4', 'z5'].map(T), KN = ['kāf', 'bāʾ', 'yāʾ', 'rāʾ'];
const zNote = T('z7') - .35, zForest = T('z8') - .45;
function sFourTrees(t) {
  const t0 = T('z1') - .7, z6 = T('z6'), b0 = TI[4], b1 = TI[7]; PG.at(0, 0, 0).op(1); S.trees.rest(0); const f = PG.pt((b0.u + b1.u) / 2, b0.v, 0), u = ss(t0, Wd('z1', 'four') + .9, t);
  look([f[0] + (1 - u) * .5, f[1] - (1 - u) * .7, lerp(2.4, 1.6, u)], [f[0], f[1] + .0, 0], 32); PG.dim(lerp(1, .13, ss(Wd('z1', 'four') - .2, Wd('z1', 'four') + .7, t))); light([1.4, .6, 1.6], [f[0], f[1], 0], 30, .9);
  const st = Wd('z1', 'four') - .1, k6 = ss(z6 - .45, z6 + .15, t), xs = [.45, .15, -.15, -.45], sp = [];
  four.t.forEach((h, k) => { const it = TI[4 + k], q = ss(0, 1, (t - st - k * .16) / 1.3), H0 = S.trees.home(it, .06), base = [f[0] + xs[k] * .98, f[1] - .30, .02]; h.h = lerp(it.h, .29, q); h.stand = 0; h.base = [lerp(H0[0], base[0], q), lerp(H0[1] - it.h / 2, base[1], q), .06]; h.grow = q; h.tone = q * (1 - .5 * k6); h.glow = .35; const tc = Wd('z1', 'side') - .2 + k * .42; h.cr = (t - tc) / .09; h.cl = (t - tc - .25) / .09; h.yaw = .2 * Math.sin(t + k); sp.push(proj([base[0], base[1], .06])); }); four.flush(); setDust(t, [f[0], f[1], .8], 1.1, .6); render3d({ bloom: 1 });
  sp.forEach((s, k) => { const h = four.t[k], tc = Wd('z1', 'side') - .2 + k * .42, a = ss(tc, tc + .3, t) * (1 - k6); txt(String(h.L), s[0] - 34, s[1] + 52, { px: 50, w: 600, a: a * ss(tc + .25, tc + .5, t), c: RED, glow: 10 }); txt(String(h.R), s[0] + 34, s[1] + 52, { px: 50, w: 600, a, c: GOLD, glow: 10 }); txt('·', s[0], s[1] + 50, { px: 40, a: a * .6 });
    const q = ss(Z[k] - .12, Z[k] + .2, t), x = lerp(s[0], W / 2, k6), y = lerp(285, 300, k6); if (q > 0) { ar(D.trees[4 + k].c, x, y, { px: 190 * back(q) * (1 - .25 * k6), w: 700, a: q * (1 - k6), c: [1, .9, .68], glow: 36, gc: GOLD }); txt(KN[k], s[0], 420, { px: 36, it: true, a: q * (1 - k6), c: [.93, .84, .68] }); } });
  const q = ss(z6 - .12, z6 + .3, t); if (q > 0) { ar('كبير', W / 2, 275, { px: 300 * back(q), w: 700, a: q, c: [1, .9, .66], glow: 60, gc: GOLD }); const bg = T('z6') + LN.z6.words.filter(w => /big/i.test(w[0]))[0][1]; txt('kabīr: big', W / 2, 470, { px: 60, it: true, a: ss(bg - .1, bg + .25, t) }); }
}
function sEnd(t) {
  if (t < zForest) { const t0 = zNote, wr = Wd('z7', 'i') - .1, u = ss(t0, zForest, t), b = L('63v', 7).box; PG.at(0, 0, 0); const f = PG.pt(.42, lerp(.60, .575, u), 0); look([f[0], f[1] - .25, lerp(1.6, 1.42, u)], [f[0], f[1] + .02, 0], 32); PG.op(1).dim(lerp(1, .3, ss(wr - .5, wr, t))).hl(hl('63v', 7, 1)); light([1.5, .4, 1.4], [f[0], f[1], 0], 30, .95); S.trees.rest(0); setDust(t, [f[0], f[1], .8], 1.1, .6); render3d({ bloom: .4 });
    shadeBox(250, 700, W - 500, 260, .75 * ss(wr - .1, wr + .3, t), 80); const a = 1 - ss(zForest - .3, zForest, t); txt('“I have written it in the tree script,', W / 2, 780, { px: 62, it: true, a: a * ss(wr, wr + .4, t) }); const s = Wd('z7', 'whoever') - .25; txt('so that whoever knows it may read it.”', W / 2, 865, { px: 62, it: true, a: a * ss(s, s + .4, t), c: GOLD }); return; }
  const u = t - zForest, k = ss(0, 9, u); PG.at(0, 0, 0).op(1).dim(1); S.trees.rest(0); look([lerp(-.02, -.36, k), lerp(-1.36, -1.62, k), lerp(.10, .30, k)], [-.28, -.35, lerp(.12, .07, k)], 42, [0, 0, 1]); light([.9, .5, .9], [-.35, -.7, 0], 17, .40);
  plantForest((i, it) => back(ss(0, 1, (u - .05 - rnd(i) * .7) / .8)), i => .75 * ss(.2, 1.8, u) * (.5 + .5 * rnd(i + 3)), .4); setDust(t, [-.3, -.8, .3], 1.1, 1); render3d({ bloom: 1.1, tilt: { y: .64, w: .34, px: 6 } });
  const a = ss(T('z8') - .05, T('z8') + .6, t); shadeBox(300, 170, W - 600, 300, .5 * a, 90); txt('Now you can read a tree.', W / 2, 270, { px: 118, w: 600, a, glow: 30, gc: GOLD }); txt('cyphersolver.com', W / 2, 385, { px: 40, a: ss(T('z8') + 1.1, T('z8') + 1.7, t), c: GOLD });
  const c = ss(T('z8') + 1.6, T('z8') + 2.2, t); shadeBox(0, 950, W, 150, .85 * c, 30); txt('Manuscript images: University of Pennsylvania Libraries, Kislak Center, LJS 51, via OPenn (public domain)', W / 2, 1003, { px: 24, a: c * .9, c: [.9, .82, .7] }); txt('Room: 3D model of the Sultan Hasan complex, Cairo, after Pascal Coste (1818–26) · Synthetic voice: Kokoro · Original score', W / 2, 1042, { px: 24, a: c * .9, c: [.9, .82, .7] });
}

// ---------- the cut: [start, scene, crossfade length into it]
const CUT = [[0, sLesson, 0], [tTitle, sForest, .8], [T('b2') - .4, sIwan, 1.2], [T('b3') - .2, sHist, .9], [RIF, sRiffle, .8], [T('b4') - .5, sAuthor, .8], [T('d1') - .6, sKeys, .8], [T('e1') - .7, sTwo, .9], [T('f1') - .7, sThree, .8], [T('g1') - .6, sFour, .8], [T('h1') - .7, sFive, .8], [T('i1') - .6, sSix, .8], [T('j1') - .7, sSeven, .8], [T('m1') - .8, sBack, 1.2], [T('k1') - .5, sCredit, 1.0], [T('z1') - .7, sFourTrees, .7], [zNote, sEnd, .5]];
// cuts inside a scene, dissolved the same way
const INNER = [T('c1') - .1, Wd('c1', 'and') - .05, T('c2') - .15, DW, T('e2') + .1, T('f2') - .05, SPLIT, Wd('h1', 'reader') - .3, zForest];
const tmp = document.createElement('canvas'); tmp.width = W; tmp.height = H; const tctx = tmp.getContext('2d');
function plain(fn, t) { hideAll(); for (const f of F) P[f].clip().hl(); fn(t); }
export function draw(t) {
  let i = CUT.length - 1; while (CUT[i][0] > t) i--; const [t0, fn, xf] = CUT[i]; const du = .55, inn = INNER.find(x => t >= x && t < x + du);
  if (i && t < t0 + xf) { plain(CUT[i - 1][1], t); tctx.globalCompositeOperation = 'copy'; tctx.drawImage(cv, 0, 0); plain(fn, t); g.save(); const u = ss(0, xf, t - t0); g.globalAlpha = 1 - u; const z = 1 + .05 * u; g.drawImage(tmp, W / 2 * (1 - z), H / 2 * (1 - z), W * z, H * z); g.restore(); }
  else if (inn !== undefined) { plain(fn, inn - .001); tctx.globalCompositeOperation = 'copy'; tctx.drawImage(cv, 0, 0); plain(fn, t); g.save(); g.globalAlpha = 1 - ss(0, du, t - inn); g.drawImage(tmp, 0, 0); g.restore(); }
  else plain(fn, t);
  hud(t); finish(Math.round(t * 30), Math.max(1 - ss(0, .9, t), ss(TM.total - 1.3, TM.total - .15, t)));
}
// sound cues for audio.py
const cues = []; const cue = (k, t, v = 1) => cues.push([k, +t.toFixed(3), v]);
LES.forEach(q => { cue('whoosh', q.t0, .5); for (let j = 0; j < q.r; j++) cue('tick', q.tr + j * Math.min(.18, .5 / q.r), 1 + j * .1); for (let j = 0; j < q.l; j++) cue('tock', q.tl + j * Math.min(.18, .5 / q.r), 1 + j * .1); });
[Wd('a4', 'first', 1) + .35, Wd('a5', 'third', 1) + .25].forEach(x => cue('bell', x)); cue('boom', tTitle + .1); cue('grow', tTitle + .1); cue('grow', zForest); cue('boom', zForest + .1);
for (let x = SHOTS.riffle[0] + .5; x < SHOTS.riffle[1] - 1; x += 1.25) cue('page', x + .3, .6); for (let i = 0; i < 9; i++) cue('page', HALF + .2 + i * .3, .5); cue('hit', T('b6') + .3); cue('swell', DW); cue('hit', Wd('d1', 'two')); cue('boom', Wd('d2', 'seven'));
SOLVE.slice(0, 6).forEach((x, i) => cue('solve', x, i)); cue('whoosh', T('e2')); cue('search', Wd('e2', 'eight'), Wd('e2', 'there') - Wd('e2', 'eight')); cue('hit', Wd('e2', 'there')); cue('whoosh', T('f2') + .2); cue('hit', Wd('g2', 'joined') + 1.05); cue('search', Wd('i1', 'computer'), Wd('i1', 'out') - Wd('i1', 'computer')); cue('hit', T('i2')); cue('low', T('j1') - .6); cue('low', T('j2')); cue('dust', T('j2') + .9); Z.forEach(x => cue('bell', x, .8)); cue('hit', T('z6')); cue('solve', T('z6') + .1, 6); cue('page', Wd('h1', 'single'));
window.film = { draw, total: TM.total, cues, shots: SHOTS, marks: { lesson: 0, title: tTitle, book: T('b2'), hist: T('b3'), m1: T('m1'), author: T('b4'), wall: DW, seven: T('d2'), e1: T('e1'), j1: T('j1'), k1: T('k1'), z1: T('z1'), forest: zForest } };
window.grab = async (t, q = .94) => { miss.clear(); draw(t); if (miss.size) { if (PL.size > 60) PL.clear(); await Promise.all([...miss].map(async k => { const im = new Image(); im.src = k; await im.decode().catch(() => console.warn('no plate', k)); if (im.naturalWidth) PL.set(k, im); })); draw(t); } const b = await new Promise(r => cv.toBlob(r, 'image/jpeg', q)); const u = new Uint8Array(await b.arrayBuffer()); let s = ''; for (let i = 0; i < u.length; i += 32768) s += String.fromCharCode.apply(null, u.subarray(i, i + 32768)); return btoa(s); };
window.ready = true;
