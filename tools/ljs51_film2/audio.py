"""Soundtrack of the film: narration + original synthesised score + effects from build/cues.json -> build/mix.wav (48 kHz stereo).

The score is written here, note by note: a plucked string (Karplus-Strong) and a low drone in maqam Hijaz on D, a frame
drum that comes in with the countdown of the seven ciphers and stops for the last page. No samples are used.
"""
import json, wave
from pathlib import Path
import numpy as np
from scipy.signal import butter, fftconvolve, lfilter, resample_poly, sosfilt
HERE = Path(__file__).resolve().parent; B = HERE / 'build'; SR = 48000; R = np.random.default_rng(51)
TM = json.load(open(B / 'timing.json', encoding='utf8')); CJ = json.load(open(B / 'cues.json')); M = CJ['marks']; TOT = TM['total']; N = int(TOT * SR)
bus = lambda: np.zeros((N + SR * 8, 2)); vo, mus, fx = bus(), bus(), bus()
def flt(x, f, kind='low', o=2): return sosfilt(butter(o, np.array(f) / (SR / 2), kind, output='sos'), x, axis=0)
def put(b, x, t, g=1., pan=0.):
    i = int(t * SR)
    if i < 0: x = x[-i:]; i = 0
    n = min(len(x), len(b) - i); p = (pan + 1) * np.pi / 4; b[i:i + n, 0] += x[:n] * g * np.cos(p) * 1.2; b[i:i + n, 1] += x[:n] * g * np.sin(p) * 1.2
def tt(d): return np.arange(int(d * SR)) / SR
SC = [0, 1, 4, 5, 7, 8, 10]                                    # Hijaz: D Eb F# G A Bb C
def hz(deg, octv=0): return 146.832 * 2 ** ((SC[deg % 7] + 12 * (deg // 7)) / 12 + octv)
_pl = {}
def pluck(f, d=2.6, br=.5):
    k = (round(f, 2), d, br)
    if k not in _pl:
        out = 0
        for det in (1, 1.0025):                               # paired course, as on an oud
            p = SR / (f * det) - .5; n = int(p); fr = p - n; x = np.zeros(int(d * SR)); b = R.uniform(-1, 1, n); x[:n] = lfilter([br], [1, br - 1], b); x[:n] -= np.roll(x[:n], n // 6) * .6
            a = np.zeros(n + 3); a[0] = 1; g = .9965 ** (220 / f) if f > 220 else .9965; a[n] = -g * .5 * (1 - fr); a[n + 1] = -g * .5; a[n + 2] = -g * .5 * fr; out = out + lfilter([1.], a, x)
        t = tt(d); out = flt(out, 4200) * np.minimum(1, (d - t) / .3); _pl[k] = out / np.abs(out).max()
    return _pl[k]
def drum(kind):
    t = tt(.9 if kind == 'dum' else .25); n = R.normal(size=len(t))
    if kind == 'dum': return np.sin(2 * np.pi * (74 * t + 5 * (1 - np.exp(-t * 30)))) * np.exp(-t * 6.5) + flt(n, 500) * np.exp(-t * 60) * .5
    return flt(n, [900, 4200], 'band') * np.exp(-t * 42) * .8 + np.sin(2 * np.pi * 330 * t) * np.exp(-t * 45) * .25
def bell(f, d=2.8): t = tt(d); return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k) for r, a, k in ((1, 1, 1.8), (2.0, .45, 2.8), (3.01, .22, 4.5), (5.4, .08, 9)))
def swish(d, lo, hi, pk=.5):
    t = tt(d); n = R.normal(size=len(t)); u = t / d; e = np.where(u < pk, (u / pk) ** 2, ((1 - u) / (1 - pk)) ** 1.6); a = flt(n, lo); c = flt(n, [lo, hi], 'band'); return (a * (1 - e) * .3 + c) * e
def boom(d=3.2): t = tt(d); return np.sin(2 * np.pi * (38 * t + 3.2 * (1 - np.exp(-t * 9)))) * np.exp(-t * 1.5) + flt(R.normal(size=len(t)), 160) * np.exp(-t * 5) * 1.5
def swell(d): t = tt(d); return flt(R.normal(size=len(t)), [250, 3000], 'band') * (t / d) ** 3

# ---- voice
for l in TM['lines']:
    w = wave.open(str(HERE / 'vo' / l['wav'])); r = w.getframerate(); x = np.frombuffer(w.readframes(w.getnframes()), '<i2') / 32768.
    x = resample_poly(x, SR, r); x = flt(x, 75, 'high'); x = x + .22 * flt(x, [2500, 6000], 'band', 1); x /= np.sqrt(np.mean(x[np.abs(x) > .02] ** 2)) / .11; x = np.tanh(x * 1.5) / 1.5; put(vo, x, l['t'], 1.)

# ---- score
def drone(a, b, notes, g):
    t = tt(b - a + 3); x = np.zeros((len(t), 2)); e = np.minimum(1, t / 2.5) * np.minimum(1, (t[-1] - t) / 3)
    for f in notes:
        for c in (0, 1):
            for h in range(1, 7): x[:, c] += np.sin(2 * np.pi * f * h * (1 + (c - .5) * .0016) * t + 1.3 * h + 2 * c) / h ** 1.7 * (1 + .25 * np.sin(2 * np.pi * (.07 + .02 * h) * t + h + c))
    x = flt(x, 900) * e[:, None] * g * .33; i = int(max(0, a) * SR); n = min(len(x), len(mus) - i); mus[i:i + n] += x[:n]
D1, A1, G1, Eb = 73.416, 110., 97.999, 77.782; ck = {k: [c for c in CJ['cues'] if c[0] == k] for k in {c[0] for c in CJ['cues']}}
drone(0, M['title'], [D1, A1], .030); drone(M['title'], M['book'], [D1, A1, 146.83], .046); drone(M['book'], M['wall'], [D1, A1], .034); drone(M['wall'], M['seven'], [D1, A1, 146.83, 185.], .040); drone(M['seven'], M['e1'], [Eb, D1], .034)
drone(M['e1'], M['j1'] - 1.2, [D1, A1], .032); drone(M['j1'] - .4, M['m1'], [D1, Eb * 2], .026); drone(M['m1'], M['z1'], [G1, D1 * 2], .034); drone(M['z1'], M['forest'], [D1, A1], .036); drone(M['forest'], TOT, [D1, A1, 146.83, 220.], .046)
def phrase(t0, t1, step, seq, g, oc=0, hum=.012):
    t = t0; i = 0
    while t < t1:
        n = seq[i % len(seq)]
        if n is not None: put(mus, pluck(hz(n, oc)), t + R.normal() * hum, g * R.uniform(.75, 1), .35 * np.sin(i * 1.3))
        t += step; i += 1
_ = None
phrase(.2, M['title'] - .6, .74, [0, _, _, 4, _, 3, _, _, 2, _, 1, _, 0, _, _, _], .085)
phrase(M['title'] + .25, M['book'] - .2, .55, [0, _, _, _, 4, _, _, _, 3, _, 2, _, 1, _, _, _], .10)
phrase(M['title'] + .25, M['book'] - .2, 4.4, [0, 3], .09, -1)
phrase(M['book'], M['wall'] - 1, .68, [0, _, 2, 3, 4, _, _, 3, 5, 4, _, 2, 1, _, 0, _], .085)
phrase(M['wall'], M['seven'], .72, [0, _, 4, _, 3, _, 2, _], .08)
BPM = 84; bt = 60 / BPM; t = M['e1']; bar = 0; end = M['j1'] - 1.6                    # the countdown: maqsum, thickening ciphers by cipher
solved = [c[1] for c in ck['solve']]; ost = [[0, _, _, _, 4, _, _, _], [3, _, _, _, 2, _, 1, _], [0, _, _, _, 5, _, 4, _], [3, _, 2, _, 1, _, _, _]]
while t < end:
    lv = sum(s < t for s in solved); fade = min(1, (end - t) / 2.5); g = (.055 + .006 * lv) * fade
    for q, k in ((0, 'dum'), (2, 'dum'), (3, 'tek')): put(mus, drum(k), t + q * bt, g * (1.2 if k == 'dum' else .3), 0 if k == 'dum' else .25)
    for j, n in enumerate(ost[bar % 4]):
        if n is not None: put(mus, pluck(hz(n + (7 if lv > 3 and bar % 2 else 0))), t + j * bt / 2, (.075 + .007 * lv) * fade, .3 * np.sin(j))
    if bar % 2 == 0: put(mus, pluck(hz(0, -1)), t, .13 * fade)
    t += 4 * bt; bar += 1
phrase(M['j1'] + .3, M['m1'] - 1, 1.5, [1, _, 0, _, 3, 1, _, 0], .075)
phrase(M['m1'], M['z1'] - .3, .74, [3, 4, 5, 7, _, 5, 4, _], .08)
phrase(M['z1'], ck['bell'][-4][1] - .8, .62, [0, _, 4, _, 3, _, 2, _], .085)
phrase(ck['solve'][-1][1] + .3, M['forest'] - .5, .66, [7, 4, 2, _, 3, 2, 1, _, 0, _, _, _], .085)
phrase(M['forest'] + .2, TOT - 2.4, .55, [0, _, _, _, 4, _, _, _, 3, _, 2, _, 1, _, _, _], .10); phrase(M['forest'] + .2, TOT - 2.4, 4.4, [0, 3], .09, -1)
for k, n in enumerate((0, 4, 7)): put(mus, pluck(hz(n), 2.6), TOT - 2.2 + k * .05, .2)

# ---- effects
PENTA = [0, 2, 3, 4, 7, 9, 11]
for k, t, v in CJ['cues']:
    if k == 'whoosh': put(fx, swish(.8, 400, 3500), t - .3, .10 * v)
    elif k in ('tick', 'tock'): put(fx, pluck(hz(7 if k == 'tick' else 4) * 2 ** ((v - 1) * 10 * 2 / 12 / 1.0 * .5), .9, .8), t, .16, .4 if k == 'tick' else -.4)
    elif k == 'bell': put(fx, bell(587.33), t, .055 * v); put(fx, bell(880), t + .04, .03 * v, .3)
    elif k == 'boom': put(fx, boom(), t, .18)
    elif k == 'low': put(fx, boom(4), t, .20)
    elif k == 'hit': put(fx, drum('dum'), t, .26); put(fx, pluck(hz(0, -1)), t, .16)
    elif k == 'swell': put(fx, swell(1.6), t - 1.4, .16)
    elif k == 'grow':
        for j in range(40): put(fx, drum('tek')[:4000], t + .2 + 2.4 * (j / 40) ** .8 + R.uniform(0, .05), .035 * R.uniform(.4, 1), R.uniform(-.8, .8))
    elif k == 'page': put(fx, swish(.75, 1200, 7000, .35), t - .2, .11, .3)
    elif k == 'solve':
        for j, n in enumerate((0, 2, 4)): put(fx, bell(hz(PENTA[min(6, int(v))] + n, 1), 2.2), t + j * .07, .04, (j - 1) * .4)
    elif k == 'search':
        n = int(v * 15)
        for j in range(n): put(fx, bell(hz(7 + int(R.integers(0, 10)), 1), .16), t + j / 15, .014 + .012 * j / n, R.uniform(-.7, .7))
    elif k == 'dust': put(fx, swish(3, 1500, 6000, .3), t, .05)

# ---- room, ducking, level
def verb(x, d, wet):
    t = tt(d); out = np.zeros_like(x)
    for c in (0, 1): ir = flt(R.normal(size=len(t)) * np.exp(-t * 6.9 / d), 5200); ir[:int(.012 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2)); out[:, c] = fftconvolve(x[:, c], ir)[:len(x)]
    return x + wet * out
env = np.convolve(np.abs(vo[::48].mean(1)), np.ones(250) / 250, 'same'); act = (env > .006).astype(float); act = np.convolve(act, np.hanning(500) / np.hanning(500).sum(), 'same'); duck = np.interp(np.arange(len(vo)), np.arange(len(act)) * 48, act)[:, None]
music = verb(mus, 2.4, .38) * (1 - .35 * duck) * .50; eff = verb(fx, 2.0, .35) * (1 - .35 * duck) * .48; voice = verb(vo, .5, .05)
mix = (voice + music + eff)[:N]; f = np.minimum(1, np.minimum(np.arange(N) / (.4 * SR), (N - np.arange(N)) / (1.1 * SR)))[:, None]; mix *= f
sp = voice[:N][duck[:N, 0] > .9]; mu = (music + eff)[:N][duck[:N, 0] > .9]; op = (music + eff)[:N][duck[:N, 0] < .1]; np.save(B / 'music.npy', (music + eff)[:N:6].mean(1).astype('f4')); db = lambda x: round(20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9), 1)
print('voice', db(sp), 'dB; music under it', db(mu), 'dB; music in the clear', db(op), 'dB; peak', round(np.abs(mix).max(), 2))
with wave.open(str(B / 'mix.wav'), 'wb') as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.tanh(mix * 1.9) * 29000).astype('<i2').tobytes())
