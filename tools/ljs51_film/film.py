"""Render the LJS 51 film "Can you read a tree?" (Nov 2026 remake).

    <venv with kokoro, pillow, numpy, soundfile, arabic-reshaper, python-bidi>/python tools/ljs51_film/film.py OUT.mp4
        [--voice-only] [--still SECONDS PNG] [--sheet PNG] [--fps 30]

script.json holds the narration (one line per entry, with the scene it plays over). Every voice line is spoken by
Kokoro (hexgrad, Apache-2.0), voice af_heart, and cached in vo/ by text. Frames are drawn here at 1920x1080 from
OPenn's master TIFFs of LJS 51 (output/ljs51/master/, git-ignored) and the f. 63v tree crops
(output/ljs51/crops/eye_63v.trees/). Captions are burned in and also written as a .vtt next to the video.
"""
import argparse
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
import fx  # noqa: E402  (imports film lazily)
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
MASTER = ROOT / 'output/ljs51/master'
TREES = ROOT / 'output/ljs51/crops/eye_63v.trees'
VO = HERE / 'vo'
W, H = 1920, 1080
SR = 24000
Image.MAX_IMAGE_PIXELS = None

BG = (22, 18, 14)
INK = (238, 228, 208)
DIM = (160, 148, 128)
GOLD = (214, 170, 92)
RED = (196, 72, 52)

FONT_DIR = Path('C:/Windows/Fonts')


def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)


F_CAP = font('cambria.ttc', 40)
F_BODY = font('cambria.ttc', 46)
F_SMALL = font('cambria.ttc', 30)
F_TITLE = font('cambriab.ttf', 96)
F_H2 = font('cambriab.ttf', 64)
F_BIG = font('cambriab.ttf', 180)
F_AR = font('arial.ttf', 64)
F_AR_BIG = font('arial.ttf', 220)
F_AR_MID = font('arial.ttf', 92)


def ar(text):
    import arabic_reshaper
    from bidi.algorithm import get_display
    return get_display(arabic_reshaper.reshape(text))


# ---------------------------------------------------------------- images

_page_cache = {}
PAD = 900


def folio_image(folio):
    """Master TIFF for a folio like '63v', downscaled by 2 (1170 x 1480)."""
    if folio not in _page_cache:
        n = int(folio[:-1])
        idx = 6 + 2 * (n - 1) + (1 if folio.endswith('v') else 0)
        im = Image.open(MASTER / f'0084_{idx:04d}.tif').convert('RGB')
        im = im.resize((im.width // 2, im.height // 2), Image.LANCZOS)
        pad = Image.new('RGB', (im.width + 2 * PAD, im.height + 2 * PAD), BG)
        pad.paste(im, (PAD, PAD))
        _page_cache[folio] = pad
    return _page_cache[folio]


_tree_cache = {}


def tree_image(name):
    if name not in _tree_cache:
        _tree_cache[name] = Image.open(TREES / f'{name}_3x.png').convert('RGB')
    return _tree_cache[name]


def ease(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    return tuple(x + (y - x) * u for x, y in zip(a, b))


def mix(a, b, u):
    return tuple(int(round(x + (y - x) * max(0, min(1, u)))) for x, y in zip(a, b))


def pan(folio, box_a, box_b, u, size=(W, H)):
    """Crop a box (master px) that moves from box_a to box_b, fitted to size keeping the aspect of size."""
    img = folio_image(folio)
    x0, y0, x1, y1 = [v / 2 for v in lerp(box_a, box_b, ease(u))]
    tw, th = size
    bw, bh = x1 - x0, y1 - y0
    ar_ = tw / th
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    if bw / bh > ar_:
        bh = bw / ar_
    else:
        bw = bh * ar_
    box = (cx - bw / 2 + PAD, cy - bh / 2 + PAD, cx + bw / 2 + PAD, cy + bh / 2 + PAD)
    return img.resize(size, Image.BILINEAR, box=box)


def vignette():
    y, x = np.mgrid[0:H, 0:W]
    d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
    v = np.clip(1.0 - 0.45 * np.clip(d - 0.55, 0, None) ** 1.4, 0.45, 1)
    return v[..., None]


VIG = vignette()


def shade(im):
    a = np.asarray(im, dtype=np.float32) * VIG
    return Image.fromarray(a.astype(np.uint8))


def blank():
    return Image.new('RGB', (W, H), BG)


def text_c(d, xy, s, f, fill=INK, anchor='mm'):
    d.text(xy, s, font=f, fill=fill, anchor=anchor)


def label(im, s, sub=None):
    """Folio label in the top-left corner."""
    d = ImageDraw.Draw(im, 'RGBA')
    tw = d.textlength(s, font=F_SMALL)
    d.rounded_rectangle((40, 36, 40 + tw + 40, 90), 10, fill=(0, 0, 0, 150))
    d.text((60, 63), s, font=F_SMALL, fill=INK, anchor='lm')
    if sub:
        d.text((60, 112), sub, font=font('cambriai.ttf', 26), fill=DIM, anchor='lm')
    return im


def wrap(d, s, f, maxw):
    words, lines, cur = s.split(), [], ''
    for w_ in words:
        t = (cur + ' ' + w_).strip()
        if d.textlength(t, font=f) > maxw and cur:
            lines.append(cur)
            cur = w_
        else:
            cur = t
    if cur:
        lines.append(cur)
    return lines


# ---------------------------------------------------------------- abjad grid

ABJAD = ['ابجد', 'هوز', 'حطي', 'كلمن', 'سعفص', 'قرشت', 'ثخذ', 'ضظغ']
ABJAD_LAT = ['abjad', 'hawwaz', 'ḥuṭṭī', 'kalaman', 'saʿfaṣ', 'qarashat', 'thakhadh', 'ḍaẓagh']


def abjad_panel(im, hi_word=None, hi_place=None, u=1.0, y0=300):
    d = ImageDraw.Draw(im, 'RGBA')
    n = len(ABJAD)
    cw = 200
    x_right = W / 2 + cw * n / 2
    for i, wd in enumerate(ABJAD):
        a = ease(u * n - i)
        if a <= 0:
            continue
        cx = x_right - cw * (i + 0.5)
        col = GOLD if hi_word == i + 1 else INK
        alpha = int(255 * a)
        text_c(d, (cx, y0 - 70), str(i + 1), F_SMALL, fill=DIM + (alpha,))
        text_c(d, (cx, y0), ar(wd), F_AR, fill=col + (alpha,))
        text_c(d, (cx, y0 + 70), ABJAD_LAT[i], font('cambriai.ttf', 28), fill=DIM + (alpha,))
        if hi_word == i + 1:
            d.rounded_rectangle((cx - 90, y0 - 110, cx + 90, y0 + 105), 16, outline=GOLD + (alpha,), width=4)
            if hi_place:
                letters = list(wd)
                for j, ch in enumerate(letters):
                    yy = y0 + 200 + j * 100
                    c = RED if j + 1 == hi_place else DIM
                    text_c(d, (cx, yy), ar(ch), F_AR, fill=c + (alpha,))
                    text_c(d, (cx - 75, yy), str(j + 1), F_SMALL, fill=DIM + (alpha,))


# ---------------------------------------------------------------- scenes
# each scene: f(t, dur) -> Image


def sc_tree(name, right, left, letter, t, dur, t_counts=(1.6, 2.6, 3.6)):
    im = blank()
    tr = tree_image(name)
    s = 860 / tr.height
    tr2 = tr.resize((int(tr.width * s), 860), Image.LANCZOS)
    im.paste(tr2, (W // 2 - tr2.width // 2, 110))
    d = ImageDraw.Draw(im)
    cx = W // 2
    if t > t_counts[0]:
        a = ease((t - t_counts[0]) / 0.5)
        text_c(d, (cx + 330, 480), 'right', F_SMALL, fill=mix(BG, DIM, a))
        text_c(d, (cx + 330, 560), str(right), F_BIG, fill=mix(BG, GOLD, a))
    if t > t_counts[1]:
        a = ease((t - t_counts[1]) / 0.5)
        text_c(d, (cx - 330, 480), 'left', F_SMALL, fill=mix(BG, DIM, a))
        text_c(d, (cx - 330, 560), str(left), F_BIG, fill=mix(BG, RED, a))
    if letter and t > t_counts[2]:
        a = ease((t - t_counts[2]) / 0.6)
        text_c(d, (cx + 640, 520), ar(letter), F_AR_BIG, fill=mix(BG, INK, a))
    return label(im, 'Penn LJS 51, f. 63v', 'one tree, one letter')


def sc_tree1(t, dur):
    return sc_tree('tree_1_01', 1, 1, None, t, dur, (2.2, 3.4, 99))


def sc_abjad(t, dur):
    im = blank()
    abjad_panel(im, u=t / 3.5, y0=420)
    d = ImageDraw.Draw(im)
    if t > 5:
        a = ease((t - 5) / 0.6)
        text_c(d, (W / 2, 720), 'right branches = which word', F_BODY, fill=mix(BG, GOLD, a))
    if t > 7.5:
        a = ease((t - 7.5) / 0.6)
        text_c(d, (W / 2, 800), 'left branches = which letter in the word', F_BODY, fill=mix(BG, RED, a))
    return im


def sc_abjad1(t, dur):
    im = blank()
    abjad_panel(im, hi_word=1, hi_place=1 if t > 1.2 else None, y0=300)
    d = ImageDraw.Draw(im)
    tr = tree_image('tree_1_01')
    tr2 = tr.resize((int(tr.width * 600 / tr.height), 600), Image.LANCZOS)
    im.paste(tr2, (140, 380))
    if t > 2.5:
        a = ease((t - 2.5) / 0.6)
        text_c(d, (1150, 760), ar('ا'), F_AR_BIG, fill=mix(BG, INK, a))
        text_c(d, (1150, 920), 'alif', F_BODY, fill=mix(BG, DIM, a))
    return im


def sc_tree2(t, dur):
    im = sc_tree('tree_1_02', 3, 3, 'ي', t, dur, (1.0, 1.8, 4.0))
    return im


TREE_BOX = (120, 1460, 1600, 2400)
TOP_BOX = (120, 440, 1600, 1480)


def sc_page63(t, dur):
    im = shade(pan('63v', (0, 300, 2339, 2700), TREE_BOX, t / max(dur, 1)))
    return label(im, 'Penn LJS 51, f. 63v', '79 trees, a red letter over each')


def sc_page63top(t, dur):
    im = shade(pan('63v', TOP_BOX, (120, 1250, 1600, 1980), t / max(dur, 1)))
    return label(im, 'f. 63v', 'the couplet in signs, the compiler’s note, the trees')


def sc_book(t, dur):
    im = blank()
    pg = folio_image('63v').crop((PAD, PAD, PAD + 1170, PAD + 1480))
    s = 900 / pg.height
    p = pg.resize((int(pg.width * s), 900), Image.LANCZOS)
    im.paste(p, (120, 90))
    d = ImageDraw.Draw(im)
    x = 120 + p.width + 110
    text_c(d, (x, 200), 'Penn LJS 51', F_H2, fill=INK, anchor='lm')
    rows = ['106 leaves of Arabic', 'beginning and end lost', 'thirteen lines to the page',
            'copy: 15th century, possibly Syria', 'University of Pennsylvania, Kislak Center']
    for i, r in enumerate(rows):
        a = ease((t - 0.8 - i * 0.9) / 0.6)
        if a > 0:
            text_c(d, (x, 330 + i * 90), r, F_BODY, fill=mix(BG, INK if i < 4 else DIM, a), anchor='lm')
    return im


def sc_page57(t, dur):
    im = shade(pan('57v', (100, 380, 1650, 2380), (300, 820, 1600, 1950), t / max(dur, 1)))
    return label(im, 'f. 57v', 'a cipher, red letters over its signs, then the answer in clear')


def sc_count(t, dur):
    im = blank()
    d = ImageDraw.Draw(im)
    n, ok = 209, 200
    cols = 19
    r = 15
    gx, gy = 70, 62
    x0 = W / 2 - (cols - 1) * gx / 2
    y0 = 300
    shown = int(min(n, t / 3.0 * n))
    for i in range(shown):
        cx, cy = x0 + (i % cols) * gx, y0 + (i // cols) * gy
        c = GOLD if i < ok else (90, 80, 70)
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=c)
    text_c(d, (W / 2, 150), f'{min(shown, n)} ciphers', F_H2, fill=INK)
    if t > 3.5:
        a = ease((t - 3.5) / 0.6)
        text_c(d, (W / 2, 1000), '200 with the compiler’s full answer', F_BODY, fill=mix(BG, GOLD, a))
    return im


def sc_page102(t, dur):
    im = shade(pan('102v', (100, 300, 2200, 2600), (250, 1000, 2150, 1900), t / max(dur, 1)))
    return label(im, 'f. 102v', '“in my book Miftāḥ al-kunūz fī ḥall al-marmūz”')


def sc_page50(t, dur):
    im = shade(pan('50r', (500, 300, 2300, 2500), (650, 1180, 2280, 1520), t / max(dur, 1)))
    return label(im, 'f. 50r', '“the laqab of the remote ancestor is al-Durayhim, in the diminutive”')


def sc_name(t, dur):
    im = blank()
    d = ImageDraw.Draw(im)
    a = ease(t / 1.0)
    text_c(d, (W / 2, 300), ar('تاج الدين ابن الدريهم'), F_AR_MID, fill=mix(BG, GOLD, a))
    text_c(d, (W / 2, 450), 'Tāj al-Dīn Ibn al-Durayhim', F_H2, fill=mix(BG, INK, a))
    text_c(d, (W / 2, 540), 'cryptologist · 1312–1361 · very probably the compiler', F_BODY, fill=mix(BG, DIM, a))
    if dur > 12 and t > dur * 0.5:
        b = ease((t - dur * 0.5) / 0.8)
        text_c(d, (W / 2, 720), 'patron: ʿAlāʾ al-Dīn Ibn Faḍl Allāh, head of the chancery in Cairo', F_SMALL, fill=mix(BG, INK, b))
        text_c(d, (W / 2, 790), 'correspondent: Shihāb al-Dīn Aḥmad al-Mutarjim, “the best solver of ciphers of his age” (al-Ṣafadī)',
               F_SMALL, fill=mix(BG, INK, b))
    return im


def sc_keys(t, dur):
    u = t / max(dur, 1)
    im = shade(pan('57v', (100, 850, 1650, 1300), (500, 860, 1650, 1120), u))
    d = ImageDraw.Draw(im, 'RGBA')
    if t > dur * 0.45:
        a = ease((t - dur * 0.45) / 0.8)
        d.rounded_rectangle((W / 2 - 520, 640, W / 2 + 520, 810), 18, fill=(0, 0, 0, int(190 * a)))
        text_c(d, (W / 2, 700), '1,291 of 1,296 red letters', F_H2, fill=GOLD + (int(255 * a),))
        text_c(d, (W / 2, 770), 'agree with the rebuilt keys', F_BODY, fill=INK + (int(255 * a),))
    return label(im, 'f. 57v', 'red letters: a solver’s hints over the signs')


def sc_page14(t, dur):
    im = shade(pan('14v', (100, 300, 2200, 2600), (300, 1250, 2100, 2450), t / max(dur, 1)))
    return label(im, 'f. 14v', 'the taṣḥīfī: one sign for every letter of the same shape')


def sc_quire(t, dur):
    im = blank()
    a_img = pan('46v', (100, 2000, 1900, 2560), (100, 2000, 1900, 2560), 0, size=(880, 300))
    b_img = pan('13r', (300, 300, 2100, 900), (300, 300, 2100, 900), 0, size=(880, 300))
    im.paste(a_img, (W // 2 - 880 - 30, 360))
    im.paste(b_img, (W // 2 + 30, 360))
    d = ImageDraw.Draw(im)
    text_c(d, (W // 2 - 470, 320), 'f. 46v, foot', F_SMALL, fill=DIM)
    text_c(d, (W // 2 + 470, 320), 'f. 13r, top', F_SMALL, fill=DIM)
    text_c(d, (W // 2, 720), 'one cipher, 77 signs, split inside a word', F_BODY, fill=INK)
    if t > dur * 0.6:
        a = ease((t - dur * 0.6) / 0.8)
        text_c(d, (W // 2, 820), 'quire 3 (ff. 13–20) belongs between ff. 46 and 47', F_BODY, fill=mix(BG, GOLD, a))
    return im


def sc_page48(t, dur):
    im = shade(pan('48r', (500, 1450, 2300, 2500), (300, 300, 2300, 2600), t / max(dur, 1)))
    d = ImageDraw.Draw(im, 'RGBA')
    if t > dur * 0.55:
        a = ease((t - dur * 0.55) / 0.8)
        d.rounded_rectangle((W / 2 - 600, 700, W / 2 + 600, 820), 18, fill=(0, 0, 0, int(190 * a)))
        text_c(d, (W / 2, 760), 'its plaintext: the rhymed-prose riddle on f. 21r', F_BODY, fill=GOLD + (int(255 * a),))
    return label(im, 'f. 48r', '“the fourth of them”: a cipher with no answer beside it')


def sc_page106(t, dur):
    im = shade(pan('106v', (100, 300, 2200, 2600), (200, 1050, 1700, 1500), t / max(dur, 1)))
    return label(im, 'f. 106v, the last leaf', 'wa-kataba lī Ibn al-Qabāqibī …')


def sc_page106red(t, dur):
    im = shade(pan('106v', (200, 1050, 1700, 1500), (1000, 1120, 1600, 1360), t / max(dur, 1)))
    return label(im, 'f. 106v', 'five red letters over the first signs')


POEM = [('وناعسة الأجفان قد جعل الهوى', '[...] مهجتي مثوى وخدي لها أرضا',
         'Many a girl with drowsy eyelids: love has made my heart', '[her] dwelling, and my cheek the ground beneath her.'),
        ('سهرت وأجفاني صحاح ولم أنم', 'ونامت ولم تسهر وأجفانها مرضى',
         'I lay awake, though my eyelids are sound, and did not sleep;', 'she slept, and did not lie awake, though her eyelids are sick.')]


def sc_poem(which, t, dur):
    im = shade(pan('106v', (100, 1150, 1700, 2250), (100, 1150, 1700, 2250), 0))
    im = Image.blend(im, blank(), 0.78)
    d = ImageDraw.Draw(im)
    for i, (a1, a2, e1, e2) in enumerate(POEM):
        y = 260 + i * 330
        on = which is None or which == i
        c = INK if on else (80, 72, 62)
        ce = GOLD if on and which is not None else (DIM if which is None else (70, 64, 56))
        text_c(d, (W / 2 + 420, y), ar(a1), F_AR, fill=c)
        text_c(d, (W / 2 - 420, y), ar(a2), F_AR, fill=c)
        text_c(d, (W / 2, y + 100), e1, F_SMALL, fill=ce)
        text_c(d, (W / 2, y + 145), e2, F_SMALL, fill=ce)
    text_c(d, (W / 2, 960), 'ṭawīl metre · rhyme -ḍā · [...] the damaged word, still unread', font('cambriai.ttf', 28), fill=DIM)
    return im


def sc_page106end(t, dur):
    im = shade(pan('106v', (150, 2200, 1650, 2450), (150, 2150, 1650, 2500), t / max(dur, 1)))
    a = ease((t - dur + 1.2) / 1.2)
    if a > 0:
        im = Image.blend(im, blank(), a)
    return label(im, 'f. 106v', '“I deciphered it immediately in his presence, and found that he …”')


def sc_open(t, dur):
    im = blank()
    d = ImageDraw.Draw(im)
    text_c(d, (W / 2, 180), 'Still open', F_H2, fill=GOLD)
    rows = ['7 ciphers with a missing or incomplete answer',
            'the order of the quires: a physical check of the binding at Penn',
            'readings made by a model and checked on Penn’s master images',
            'f. 106v corrected by Alan Elbaum; the rest awaits an Arabist']
    for i, r in enumerate(rows):
        a = ease((t - 0.6 - i * (dur / 5)) / 0.7)
        if a > 0:
            text_c(d, (W / 2, 360 + i * 120), r, F_BODY, fill=mix(BG, INK, a))
    return im


def sc_end(t, dur):
    im = blank()
    tr = tree_image('tree_1_01')
    tr2 = tr.resize((int(tr.width * 520 / tr.height), 520), Image.LANCZOS)
    im.paste(tr2, (W // 2 - tr2.width // 2, 90))
    d = ImageDraw.Draw(im)
    text_c(d, (W / 2, 700), 'Can you read a tree?', F_TITLE, fill=INK)
    text_c(d, (W / 2, 800), 'Ibn al-Durayhim’s cipher casebook · Penn LJS 51 · cyphersolver', F_SMALL, fill=DIM)
    text_c(d, (W / 2, 930), 'Images: University of Pennsylvania Libraries, Kislak Center, LJS 51, via OPenn (public domain). '
           'Synthetic voice: Kokoro.', font('cambria.ttc', 24), fill=DIM)
    a = ease((t - dur + 1.5) / 1.5)
    if a > 0:
        im = Image.blend(im, blank(), a)
    return im


def sc_title(t, dur):
    im = sc_tree1(0, 1)
    im = Image.blend(im, blank(), 0.35)
    d = ImageDraw.Draw(im)
    a = ease(t / 0.8) * (1 - ease((t - dur + 0.8) / 0.8))
    text_c(d, (W / 2, 960), 'Can you read a tree?', F_H2, fill=mix(BG, INK, a))
    return im


CLIPS = ROOT / 'output/ljs51_film'
_clip_n = {}


def clip(name, t, speed=1.0):
    d = CLIPS / f'fr_{name}'
    if name not in _clip_n:
        _clip_n[name] = len(list(d.glob('*.jpg')))
    i = max(1, min(_clip_n[name], 1 + int(t * 30 * speed)))
    return Image.open(d / f'{i:04d}.jpg').convert('RGB')


def sc_book3d(t, dur):
    im = shade(clip('closed', t, 0.9))
    d = ImageDraw.Draw(im, 'RGBA')
    rows = ['106 leaves of Arabic', 'beginning and end lost', 'copy: 15th century, possibly Syria']
    for i, r in enumerate(rows):
        a = ease((t - 1.0 - i * 1.2) / 0.6)
        if a > 0:
            d.text((80, 300 + i * 70), r, font=F_BODY, fill=INK + (int(255 * a),), anchor='lm')
    return label(im, 'Penn LJS 51', '3D model from OPenn’s photographs (cyphersolver)')


def sc_book63(t, dur):
    return label(shade(clip('f63v', t)), 'Penn LJS 51, turning to f. 63v', '3D model from OPenn’s photographs')


def sc_book106(t, dur):
    return label(shade(clip('f106v', t)), 'Penn LJS 51, the last leaf', '3D model from OPenn’s photographs')


SCENES = {
    'book3d': sc_book3d, 'book63': sc_book63, 'book106': sc_book106,
    'tree1': sc_tree1, 'abjad': sc_abjad, 'abjad1': sc_abjad1, 'tree2': sc_tree2,
    'page63': sc_page63, 'page63top': sc_page63top, 'book': sc_book, 'page57': sc_page57,
    'count': sc_count, 'page102': sc_page102, 'page50': sc_page50, 'name': sc_name, 'keys': sc_keys,
    'page14': sc_page14, 'quire': sc_quire, 'page48': sc_page48, 'page106': sc_page106,
    'page106red': sc_page106red, 'poem': lambda t, d: sc_poem(None, t, d),
    'poem1': lambda t, d: sc_poem(0, t, d), 'poem2': lambda t, d: sc_poem(1, t, d),
    'page106end': sc_page106end, 'open': sc_open, 'end': sc_end,
}


# ---------------------------------------------------------------- voice + timeline

def rise(a, sr, tail=0.55, semis=4.0):
    """Questions: bend the pitch of the last word up (WORLD vocoder), so the line ends asking."""
    import pyworld as pw
    x = a.astype(np.float64)
    f0, t = pw.harvest(x, sr, frame_period=5.0)
    sp = pw.cheaptrick(x, f0, t, sr)
    ap = pw.d4c(x, f0, t, sr)
    voiced = np.nonzero(f0 > 0)[0]
    end = t[voiced[-1]] if len(voiced) else t[-1]
    u = np.clip((t - (end - tail)) / tail, 0, 1)
    f0 = f0 * 2 ** (semis * u ** 1.6 / 12)
    y = pw.synthesize(f0, sp, ap, sr, frame_period=5.0)[:len(a)]
    return y.astype(np.float32)


def voice(lines, vname):
    VO.mkdir(exist_ok=True)
    pipe = None
    out = {}
    for ln in lines:
        say = ln.get('say', ln['text'])
        h = hashlib.sha1(f'{vname}|1.0|{say}'.encode()).hexdigest()[:10]
        p = VO / f"{ln['id']}_{h}.wav"
        if not p.exists():
            import soundfile as sf
            if pipe is None:
                from kokoro import KPipeline
                pipe = KPipeline(lang_code='b' if vname.startswith('b') else 'a')
            chunks = [np.asarray(a) for _, _, a in pipe(say, voice=vname, speed=1.0)]
            sf.write(p, np.concatenate(chunks), SR)
            print('voiced', ln['id'], file=sys.stderr)
        import soundfile as sf
        a, sr = sf.read(p, dtype='float32')
        assert sr == SR
        if ln['text'].rstrip().endswith('?'):
            a = rise(a, SR)
        out[ln['id']] = a
    return out


LEAD = 10.5


def timeline(lines, audio):
    """Start time of each line; scene spans."""
    t = LEAD  # title flight
    items, scenes = [], []
    prev_scene = None
    for ln in lines:
        if ln['scene'] != prev_scene:
            t += 0.7 if prev_scene else 0
            scenes.append([ln['scene'], t - (0.5 if prev_scene else t), None])
            prev_scene = ln['scene']
        dur = len(audio[ln['id']]) / SR
        items.append((t, t + dur, ln))
        t += dur + 0.4
    t += 5.0
    for i, s in enumerate(scenes):
        s[2] = scenes[i + 1][1] if i + 1 < len(scenes) else t
    scenes.insert(0, ['title3d', 0.0, LEAD])
    scenes[1][1] = LEAD
    return items, scenes, t


def caption(im, s):
    d = ImageDraw.Draw(im, 'RGBA')
    lines = wrap(d, s, F_CAP, 1500)
    lh = 54
    y1 = H - 50
    y0 = y1 - lh * len(lines) - 24
    d.rectangle((0, y0 - 10, W, H), fill=(0, 0, 0, 0))
    for i, l in enumerate(lines):
        y = y0 + 12 + i * lh + lh / 2
        tw = d.textlength(l, font=F_CAP)
        d.rounded_rectangle((W / 2 - tw / 2 - 18, y - 27, W / 2 + tw / 2 + 18, y + 27), 8, fill=(0, 0, 0, 175))
        d.text((W / 2, y), l, font=F_CAP, fill=(255, 250, 240), anchor='mm')
    return im


def scene_fn(name):
    import scenes3d
    return scenes3d.SCENES3D.get(name) or SCENES[name]


def frame_at(t, items, scenes):
    import fx
    cur = None
    for k, (name, a, b) in enumerate(scenes):
        if a <= t < b or (k == len(scenes) - 1 and t >= a):
            cur = k
            break
    name, a, b = scenes[cur]
    im = scene_fn(name)(t - a, b - a)
    xf = 0.8
    if cur + 1 < len(scenes) and t > b - xf:
        n2, a2, b2 = scenes[cur + 1]
        im = Image.blend(im, scene_fn(n2)(t - a2, b2 - a2), ease((t - (b - xf)) / xf))
    flat = name.startswith('page') or name in ('keys', 'quire', 'poem', 'poem1', 'poem2', 'drawtree1', 'drawtree2',
                                               'abjad', 'abjad1')
    im = fx.finish(im, t, motes=flat or name in ('title3d', 'end3d', 'macro3d'),
                   light=name.startswith('page') or name == 'keys')
    for s0, s1, ln in items:
        if s0 - 0.1 <= t < s1 + 0.35:
            im = caption(im, ln['text'])
            break
    return im


def soundtrack(items, total, audio):
    n = int(total * SR) + SR
    mix = np.zeros(n, dtype=np.float32)
    # quiet drone: D and A with slow swell
    tt = np.arange(n) / SR
    env = np.clip(tt / 4, 0, 1) * np.clip((total - tt) / 4, 0, 1)
    drone = (np.sin(2 * np.pi * 73.42 * tt) * 0.5 + np.sin(2 * np.pi * 110.0 * tt) * 0.3
             + np.sin(2 * np.pi * 146.83 * tt) * 0.15) * (0.6 + 0.4 * np.sin(2 * np.pi * tt / 11))
    voice_track = np.zeros(n, dtype=np.float32)
    for s0, s1, ln in items:
        a = audio[ln['id']]
        i = int(s0 * SR)
        voice_track[i:i + len(a)] += a
    duck = np.convolve(np.abs(voice_track) > 0.01, np.ones(SR // 3) / (SR // 3), 'same')
    import fx
    music = fx.score(total, SR, beats=[s[1] for s in SCENES_T[1:]])[:n]
    mix[:len(music)] += music * (1.0 - 0.6 * np.clip(duck[:len(music)] * 3, 0, 1))
    mix += voice_track * 0.95
    return np.clip(mix, -1, 1)


def vtt(items, path):
    def ts(x):
        h, r = divmod(x, 3600)
        m, s = divmod(r, 60)
        return f'{int(h):02d}:{int(m):02d}:{s:06.3f}'
    out = ['WEBVTT', '']
    for s0, s1, ln in items:
        out += [f'{ts(s0)} --> {ts(s1 + 0.3)}', ln['text'], '']
    Path(path).write_text('\n'.join(out), encoding='utf8')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--still', nargs=2)
    ap.add_argument('--sheet')
    ap.add_argument('--voice-only', action='store_true')
    args = ap.parse_args()
    script = json.loads((HERE / 'script.json').read_text(encoding='utf8'))
    lines = script['lines']
    audio = voice(lines, script['voice'])
    if args.voice_only:
        return
    items, scenes, total = timeline(lines, audio)
    global SCENES_T
    SCENES_T = scenes
    print(f'total {total:.1f} s, {len(scenes)} scenes', file=sys.stderr)
    if args.still:
        frame_at(float(args.still[0]), items, scenes).save(args.still[1])
        return
    if args.sheet:
        ts = [s[1] + (s[2] - s[1]) * 0.6 for s in scenes]
        th = [frame_at(t, items, scenes).resize((480, 270)) for t in ts]
        cols = 5
        sheet = Image.new('RGB', (480 * cols, 270 * math.ceil(len(th) / cols)))
        for i, im in enumerate(th):
            sheet.paste(im, ((i % cols) * 480, (i // cols) * 270))
        sheet.save(args.sheet)
        return
    out = Path(args.out)
    wav = out.with_suffix('.wav')
    import soundfile as sf
    sf.write(wav, soundtrack(items, total, audio), SR)
    vtt(items, out.with_suffix('.vtt'))
    nframes = int(total * args.fps)
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
           '-r', str(args.fps), '-i', '-', '-i', str(wav), '-c:v', 'libx264', '-preset', 'medium', '-crf', '20',
           '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', str(out)]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(nframes):
        p.stdin.write(frame_at(i / args.fps, items, scenes).tobytes())
        if i % 300 == 0:
            print(f'frame {i}/{nframes}', file=sys.stderr, flush=True)
    p.stdin.close()
    p.wait()
    wav.unlink()
    print('wrote', out, file=sys.stderr)


if __name__ == '__main__':
    main()
