// The sound of the reading room (docs/library/), made in the browser (Web Audio): nothing is fetched.
//  - the room itself: a low air, sent through an echo the size of the room (long in the stone halls, shorter in
//    the abbey's library);
//  - what comes in from outside: in Damascus sparrows in the court, in Cairo pigeons under the iwan, in Kraków a
//    bell far off now and then;
//  - footsteps while the visitor walks (fly mode, the flight in), harder on stone than on the rugs;
//  - a page turning, a letter unfolding.
// It starts quietly on the visitor's first click or key (browsers allow no sound before that), and the Sound button
// in the dock (or N) turns it off and on; the choice is kept in this browser (localStorage 'library-sound').
let ctx = null, master = null, verb = null, dry = null, started = false;
const KEY = 'library-sound';
let on = (() => { try { return localStorage.getItem(KEY) !== 'off'; } catch { return true; } })();

function impulse(seconds, decay) {
  const n = Math.floor(ctx.sampleRate * seconds), b = ctx.createBuffer(2, n, ctx.sampleRate);
  for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); for (let i = 0; i < n; i++) d[i] = (Math.random() * 2 - 1) * Math.pow(1 - i / n, decay); }
  return b;
}
function noiseBuffer(seconds, brown = false) {
  const n = Math.floor(ctx.sampleRate * seconds), b = ctx.createBuffer(1, n, ctx.sampleRate), d = b.getChannelData(0);
  let last = 0;
  for (let i = 0; i < n; i++) { const w = Math.random() * 2 - 1; if (brown) { last = (last + .02 * w) / 1.02; d[i] = last * 3.5; } else d[i] = w; }
  return b;
}
let white = null;
function burst({ dur = .2, f = 1000, q = 1, gain = .3, type = 'bandpass', at = 0, attack = .005, wet = .5, pan = 0, sweep = 0 }) {
  const t = ctx.currentTime + at;
  const src = ctx.createBufferSource(); src.buffer = white; src.playbackRate.value = .8 + Math.random() * .4;
  const flt = ctx.createBiquadFilter(); flt.type = type; flt.frequency.setValueAtTime(f, t); flt.Q.value = q;
  if (sweep) flt.frequency.exponentialRampToValueAtTime(Math.max(40, f * sweep), t + dur);
  const g = ctx.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(gain, t + attack); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
  const p = ctx.createStereoPanner(); p.pan.value = pan;
  src.connect(flt).connect(g).connect(p);
  const w = ctx.createGain(); w.gain.value = wet; p.connect(w).connect(verb); p.connect(dry);
  src.start(t, Math.random() * 2); src.stop(t + dur + .05);
}
function tone({ f = 440, f2 = f, dur = .1, gain = .05, at = 0, type = 'sine', pan = 0, wet = .6 }) {
  const t = ctx.currentTime + at;
  const o = ctx.createOscillator(); o.type = type; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(f2, t + dur);
  const g = ctx.createGain(); g.gain.setValueAtTime(0, t); g.gain.linearRampToValueAtTime(gain, t + Math.min(.02, dur / 3)); g.gain.exponentialRampToValueAtTime(.0001, t + dur);
  const p = ctx.createStereoPanner(); p.pan.value = pan;
  o.connect(g).connect(p); const w = ctx.createGain(); w.gain.value = wet; p.connect(w).connect(verb); p.connect(dry);
  o.start(t); o.stop(t + dur + .05);
}

// what comes in from outside, per room
const OUTSIDE = {
  zahiriyya() {                                   // sparrows: short bright chirps in little runs
    const pan = Math.random() * 1.6 - .8, n = 2 + Math.floor(Math.random() * 5);
    for (let i = 0; i < n; i++) { const f = 3200 + Math.random() * 1800; tone({ f, f2: f * (1.15 + Math.random() * .3), dur: .05 + Math.random() * .05, gain: .012, at: i * (.09 + Math.random() * .08), pan, wet: .8 }); }
    return 2500 + Math.random() * 7000;
  },
  sultanhasan() {                                 // a pigeon's coo under the vault
    const pan = Math.random() * 1.4 - .7, base = 330 + Math.random() * 60;
    for (let i = 0; i < 3; i++) tone({ f: base * (i === 1 ? 1.12 : 1), f2: base * .9, dur: i === 2 ? .7 : .32, gain: .02, at: i * .42, pan, wet: 1, type: 'triangle' });
    return 7000 + Math.random() * 9000;
  },
  mogila() {                                      // a bell far off: a few inharmonic partials, a long decay
    const base = 220 + Math.random() * 30;
    for (const [m, g] of [[1, .02], [2.0, .011], [2.4, .008], [3.0, .006], [4.2, .004]]) tone({ f: base * m, f2: base * m * .998, dur: 4.5, gain: g, wet: .9, pan: -.4 });
    return 38000 + Math.random() * 40000;
  },
};

let room = 'zahiriyya';
function start() {
  if (started || !on) return;
  const AC = window.AudioContext || window.webkitAudioContext; if (!AC) return;
  ctx = new AC(); started = true;
  master = ctx.createGain(); master.gain.value = 0; master.connect(ctx.destination);
  master.gain.linearRampToValueAtTime(.9, ctx.currentTime + 2.5);
  dry = ctx.createGain(); dry.gain.value = .55; dry.connect(master);
  verb = ctx.createConvolver(); verb.buffer = impulse(room === 'mogila' ? 1.7 : 3.4, room === 'mogila' ? 3.2 : 2.4);
  const vg = ctx.createGain(); vg.gain.value = .6; verb.connect(vg).connect(master);
  white = noiseBuffer(3);
  // the room's air: brown noise, low and slow
  const air = ctx.createBufferSource(); air.buffer = noiseBuffer(6, true); air.loop = true;
  const lp = ctx.createBiquadFilter(); lp.type = 'lowpass'; lp.frequency.value = room === 'mogila' ? 260 : 420;
  const ag = ctx.createGain(); ag.gain.value = room === 'mogila' ? .05 : .07;
  air.connect(lp).connect(ag); ag.connect(dry); ag.connect(verb); air.start();
  const out = OUTSIDE[room];
  const next = () => setTimeout(() => { if (on && document.visibilityState === 'visible') next.delay = out(); next(); }, next.delay || 4000);
  next();
}
for (const ev of ['pointerdown', 'keydown', 'touchstart']) addEventListener(ev, () => start(), { once: false, passive: true });
document.addEventListener('visibilitychange', () => { if (!ctx) return; document.visibilityState === 'visible' && on ? ctx.resume() : ctx.suspend(); });

export const sound = {
  setRoom(r) { room = r; },
  page(strength = 1) {
    if (!ctx || !on) return;
    burst({ dur: .38, f: 2600, q: .7, gain: .07 * strength, attack: .06, sweep: .45, wet: .35 });
    burst({ dur: .12, f: 5200, q: 2, gain: .025 * strength, at: .18, wet: .2 });     // the leaf settling
  },
  step(soft = false) {
    if (!ctx || !on) return;
    burst({ dur: soft ? .12 : .09, f: soft ? 180 : 260, q: 1.2, gain: soft ? .05 : .09, type: 'lowpass', wet: soft ? .25 : .7, pan: Math.random() * .2 - .1 });
    if (!soft) burst({ dur: .04, f: 3000, q: 3, gain: .012, wet: .8 });              // the heel on stone
  },
  toggle(b) {
    on = b ?? !on; try { localStorage.setItem(KEY, on ? 'on' : 'off'); } catch {}
    if (on) { if (!started) start(); else ctx.resume(); } else ctx?.suspend();
    return on;
  },
  get on() { return on; },
};

// footsteps: the camera's own movement while it walks, about two steps a second at walking pace
export function walker(camera, { floorY = -4, soft = () => false } = {}) {
  let last = null, travelled = 0;
  return () => {
    const p = camera.position;
    if (last) {
      const d = Math.hypot(p.x - last.x, p.z - last.z);
      if (d > 0 && d < 3) { travelled += d; if (travelled > 3.4) { travelled = 0; sound.step(soft(p)); } }
    }
    last = { x: p.x, z: p.z };
    return false;
  };
}
