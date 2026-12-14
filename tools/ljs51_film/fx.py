"""Cinematic layers for film.py: animated trees, 3D shot playback, grain, motes, light, typed reveals, score."""
import math
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

import film as F

W, H = F.W, F.H
SHOTS = F.ROOT / 'output/ljs51_film'
RNG = np.random.default_rng(7)

# ---------------------------------------------------------------- 3D shot playback

_n = {}


def shot(name, t, hold_start=0.0):
    d = SHOTS / f'shot_{name}'
    if name not in _n:
        _n[name] = len(list(d.glob('*.jpg')))
    i = max(1, min(_n[name], 1 + int(max(0.0, t - hold_start) * 30)))
    return Image.open(d / f'{i:04d}.jpg').convert('RGB')


def has_shot(name):
    d = SHOTS / f'shot_{name}'
    return d.exists() and any(d.glob('*.jpg'))


# ---------------------------------------------------------------- finishing

_grain = [np.clip(RNG.normal(0, 1, (H // 2, W // 2)), -3, 3).astype(np.float32) for _ in range(6)]
_motes = RNG.random((70, 5))  # x, y, size, speed, phase


def finish(im, t, motes=False, light=False, strength=1.0):
    a = np.asarray(im, dtype=np.float32)
    if light:
        # a slow warm light sweeping across the frame
        xs = np.linspace(0, 1, W, dtype=np.float32)[None, :]
        ys = np.linspace(0, 1, H, dtype=np.float32)[:, None]
        c = (t * 0.035) % 1.6 - 0.3
        band = np.exp(-((xs * 0.8 + ys * 0.35 - c) ** 2) / 0.05)
        a = a * (1 + 0.16 * band[..., None] * np.array([1.0, 0.92, 0.75], dtype=np.float32))
    # warm grade: lift shadows toward brown, roll highlights
    a = a * np.array([1.03, 1.0, 0.93], dtype=np.float32) + np.array([4, 2, 0], dtype=np.float32)
    g = _grain[int(t * 24) % len(_grain)]
    g = np.repeat(np.repeat(g, 2, 0), 2, 1)[..., None]
    a = a + g * 5.5 * strength
    a = np.clip(a, 0, 255).astype(np.uint8)
    out = Image.fromarray(a)
    if motes:
        out = add_motes(out, t)
    return out


def add_motes(im, t):
    layer = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for x, y, s, sp, ph in _motes:
        px = (x * W + 40 * math.sin(t * 0.3 + ph * 6)) % W
        py = (y * H - t * (8 + 22 * sp)) % H
        r = 1.2 + 3.2 * s
        a = int(70 + 120 * (0.5 + 0.5 * math.sin(t * (0.8 + sp) + ph * 9)))
        d.ellipse((px - r, py - r, px + r, py + r), fill=(255, 214, 150, a))
    layer = layer.filter(ImageFilter.GaussianBlur(1.6))
    im = im.convert('RGBA')
    im.alpha_composite(layer)
    return im.convert('RGB')


def glow(layer, radius=14, amount=1.6):
    """Add a bloom of an RGBA layer under itself."""
    b = layer.filter(ImageFilter.GaussianBlur(radius))
    arr = np.asarray(b, dtype=np.float32)
    arr[..., 3] = np.clip(arr[..., 3] * amount, 0, 255)
    b = Image.fromarray(arr.astype(np.uint8))
    b.alpha_composite(layer)
    return b


# ---------------------------------------------------------------- parchment

_parch = None


def parchment():
    global _parch
    if _parch is None:
        pg = F.folio_image('57v')
        # an empty stretch of the leaf, enlarged and darkened into a backdrop
        tex = pg.crop((F.PAD + 300, F.PAD + 1215, F.PAD + 900, F.PAD + 1330)).resize((W, H), Image.BICUBIC)
        tex = tex.filter(ImageFilter.GaussianBlur(5))
        a = np.asarray(tex, dtype=np.float32) * 0.45 * F.VIG
        _parch = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    return _parch.copy()


# ---------------------------------------------------------------- animated tree

INKC = (40, 28, 18, 255)


def draw_tree(left, right, t, cx=W // 2, base=930, height=620, scale=1.0, t0=0.0, step=0.42, ink=(236, 212, 160)):
    """RGBA layer of a tree drawn over time: stem, then right branches, then left. Returns (layer, nr, nl)."""
    ss = 2
    L = Image.new('RGBA', (W * ss // 2, H * ss // 2), (0, 0, 0, 0))  # half-res canvas x2 = full res
    L = Image.new('RGBA', (W * ss, H * ss), (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    k = ss
    tt = t - t0
    stem_u = F.ease(tt / 0.9)
    top = base - height * scale
    if stem_u > 0:
        y1 = base - (base - top) * stem_u
        d.line((cx * k, base * k, cx * k, y1 * k), fill=ink + (255,), width=int(17 * scale * k))
    n = max(left, right)
    nr = nl = 0
    blen = 150 * scale
    for side, count, start in (('r', right, 1.0), ('l', left, 1.0 + step * right + 0.35)):
        for j in range(count):
            u = F.ease((tt - start - j * step) / 0.32)
            if u <= 0:
                continue
            if side == 'r':
                nr = j + 1
            else:
                nl = j + 1
            # branches alternate up the stem; the top pair forms the fork
            frac = 1 - (j + (0.5 if side == 'l' else 0)) / (n + 0.6)
            y0 = base - (base - top) * (0.22 + 0.74 * frac)
            sgn = 1 if side == 'r' else -1
            ang = math.radians(48)
            x1 = cx + sgn * blen * math.sin(ang) * u
            y1 = y0 - blen * math.cos(ang) * u
            col = (226, 178, 96) if side == 'r' else (214, 92, 66)
            d.line((cx * k, y0 * k, x1 * k, y1 * k), fill=col + (255,), width=int(13 * scale * k))
    L = L.resize((W, H), Image.LANCZOS)
    return glow(L, 16, 1.8), nr, nl


def tree_scene(left, right, letter, t, dur, t0=0.6, step=0.5, show_letter_at=None, caption_top=None):
    im = parchment().convert('RGBA')
    layer, nr, nl = draw_tree(left, right, t, t0=t0, step=step)
    im.alpha_composite(layer)
    d = ImageDraw.Draw(im)
    cx = W // 2
    if nr:
        F.text_c(d, (cx + 430, 380), 'right', F.F_SMALL, fill=(200, 180, 150))
        F.text_c(d, (cx + 430, 520), str(nr), F.F_BIG, fill=(232, 186, 100))
    if nl:
        F.text_c(d, (cx - 430, 380), 'left', F.F_SMALL, fill=(200, 180, 150))
        F.text_c(d, (cx - 430, 520), str(nl), F.F_BIG, fill=(222, 100, 74))
    if letter and show_letter_at is not None and t > show_letter_at:
        a = F.ease((t - show_letter_at) / 0.7)
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        F.text_c(ImageDraw.Draw(L), (cx + 720, 520), F.ar(letter), F.F_AR_BIG, fill=(255, 236, 196, int(255 * a)))
        im.alpha_composite(glow(L, 18, 1.4))
    return im.convert('RGB')


# ---------------------------------------------------------------- typed Arabic

def typed_arabic(im, text, xy, font, u, color=(255, 226, 160)):
    """Reveal an Arabic line right to left: u in 0..1. Shaped once, revealed by a moving mask from the right."""
    L = Image.new('RGBA', im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(L)
    s = F.ar(text)
    bb = d.textbbox(xy, s, font=font, anchor='mm')
    d.text(xy, s, font=font, fill=color + (255,), anchor='mm')
    x_cut = bb[2] - (bb[2] - bb[0]) * u
    m = Image.new('L', im.size, 0)
    md = ImageDraw.Draw(m)
    md.rectangle((x_cut, 0, im.size[0], im.size[1]), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(14))
    arr = np.asarray(L).copy()
    arr[..., 3] = (arr[..., 3].astype(np.float32) * np.asarray(m, dtype=np.float32) / 255).astype(np.uint8)
    L = Image.fromarray(arr)
    im = im.convert('RGBA')
    im.alpha_composite(glow(L, 12, 1.2))
    return im.convert('RGB')


# ---------------------------------------------------------------- score

def pluck(freq, dur, sr, bright=0.5, seed=0):
    n = int(dur * sr)
    p = max(2, int(sr / freq))
    rng = np.random.default_rng(seed)
    buf = rng.uniform(-1, 1, p).astype(np.float32)
    out = np.zeros(n, dtype=np.float32)
    decay = 0.996
    for i in range(n):
        j = i % p
        v = buf[j]
        out[i] = v
        buf[j] = decay * (bright * v + (1 - bright) * 0.5 * (v + buf[(j + 1) % p]))
    env = np.exp(-np.arange(n) / sr * 1.8)
    return out * env


def score(total, sr, beats):
    """Plucked strings in maqam hijaz on D, sparse phrases; a frame-drum hit at each scene change."""
    n = int(total * sr) + sr
    mix = np.zeros(n, dtype=np.float32)
    D = 146.83
    scale = [0, 1, 4, 5, 7, 8, 10, 12]  # hijaz: D Eb F# G A Bb C D
    rng = np.random.default_rng(3)
    cache = {}
    phrases = [[0, 1, 4, 1, 0], [4, 5, 7, 5, 4, 1], [7, 8, 7, 5, 4], [0, 4, 5, 7], [5, 4, 1, 0]]
    t = 3.0
    k = 0
    while t < total - 4:
        ph = phrases[k % len(phrases)]
        for j, deg in enumerate(ph):
            semis = scale[deg % len(scale)] + 12 * (deg // len(scale))
            f = D * 2 ** (semis / 12)
            key = round(f, 2)
            if key not in cache:
                cache[key] = pluck(f, 2.4, sr, 0.55, seed=int(f))
            s = int((t + j * 0.42 + rng.uniform(-0.03, 0.03)) * sr)
            a = cache[key]
            mix[s:s + len(a)] += a[: max(0, min(len(a), n - s))] * 0.11
        t += len(ph) * 0.42 + rng.choice([3.2, 4.4, 5.6])
        k += 1
    tt = np.arange(n) / sr
    drone = (np.sin(2 * np.pi * 73.42 * tt) * 0.5 + np.sin(2 * np.pi * 110.0 * tt) * 0.25
             + np.sin(2 * np.pi * 146.83 * tt) * 0.12) * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 13))
    env = np.clip(tt / 5, 0, 1) * np.clip((total - tt) / 5, 0, 1)
    mix += drone * env * 0.05
    # frame drum: low thump + noise burst
    hit_len = int(0.5 * sr)
    ht = np.arange(hit_len) / sr
    thump = (np.sin(2 * np.pi * 62 * ht * (1 - 0.3 * ht)) * np.exp(-ht * 9)
             + np.random.default_rng(1).normal(0, 1, hit_len) * np.exp(-ht * 40) * 0.15).astype(np.float32)
    for b in beats:
        s = int(b * sr)
        if 0 <= s < n - hit_len:
            mix[s:s + hit_len] += thump * 0.22
    return mix * env.clip(0.0, 1.0).max()
