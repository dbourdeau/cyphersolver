"""The 3D and animated scenes of the film (imported by film.py after its own scenes are defined)."""
from PIL import Image, ImageDraw, ImageFilter

import fx
from film import (BG, DIM, F_AR, F_AR_BIG, F_AR_MID, F_BODY, F_H2, F_SMALL, F_TITLE, GOLD, INK, POEM, RED, H, W,
                  abjad_panel, ar, blank, ease, font, label, mix, pan, shade, text_c)


def overlay(im, L, r=16, amt=1.0):
    im = im.convert('RGBA')
    im.alpha_composite(fx.glow(L, r, amt))
    return im.convert('RGB')


def blurred_room(t):
    im = fx.shot('room_out', 0) if fx.has_shot('room_out') else blank()
    im = im.filter(ImageFilter.GaussianBlur(18))
    return Image.blend(im, blank(), 0.62)


def sc_title3d(t, dur):
    im = fx.shot('room_in', t)
    a = ease((t - 4.0) / 1.5) * (1 - ease((t - dur + 2.4) / 1.4))
    if a > 0:
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((0, 330, W, 690), fill=(0, 0, 0, int(120 * a)))
        sh = sh.filter(ImageFilter.GaussianBlur(60))
        im = im.convert('RGBA')
        im.alpha_composite(sh)
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        text_c(d, (W / 2, 420), ar('القلم المشجر'), F_AR_MID, fill=(255, 226, 170, int(255 * a)))
        text_c(d, (W / 2, 540), 'Can you read a tree?', F_TITLE, fill=(255, 248, 232, int(255 * a)))
        text_c(d, (W / 2, 630), 'Ibn al-Durayhim’s cipher casebook  ·  Penn LJS 51', F_SMALL,
               fill=(235, 220, 195, int(230 * a)))
        im = overlay(im, L)
    return im


def sc_treesclose3d(t, dur):
    return label(fx.shot('trees_close', t), 'Penn LJS 51, f. 63v', '3D model from OPenn’s photographs')


def sc_drawtree1(t, dur):
    return label(fx.tree_scene(1, 1, None, t, dur, t0=0.3, step=1.3), 'the first tree on f. 63v, redrawn')


def sc_drawtree2(t, dur):
    return label(fx.tree_scene(3, 3, 'ي', t, dur, t0=0.2, step=0.42, show_letter_at=4.6), 'its neighbour, redrawn')


def sc_abjad_p(t, dur):
    im = fx.parchment()
    abjad_panel(im, u=t / 3.5, y0=420)
    d = ImageDraw.Draw(im)
    if t > 5:
        text_c(d, (W / 2, 720), 'right branches = which word', F_BODY, fill=mix(BG, GOLD, (t - 5) / 0.6))
    if t > 7.5:
        text_c(d, (W / 2, 800), 'left branches = which letter in the word', F_BODY, fill=mix(BG, RED, (t - 7.5) / 0.6))
    return im


def sc_abjad1_p(t, dur):
    im = fx.parchment().convert('RGBA')
    layer, _, _ = fx.draw_tree(1, 1, 99, cx=330, base=960, height=520, scale=0.8)
    im.alpha_composite(layer)
    im = im.convert('RGB')
    abjad_panel(im, hi_word=1, hi_place=1 if t > 1.2 else None, y0=300)
    if t > 2.5:
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        a = int(255 * ease((t - 2.5) / 0.6))
        d = ImageDraw.Draw(L)
        text_c(d, (1150, 740), ar('ا'), F_AR_BIG, fill=(255, 236, 196, a))
        text_c(d, (1150, 900), 'alif', F_BODY, fill=(220, 200, 170, a))
        im = overlay(im, L, 18, 1.3)
    return im


def sc_macro3d(t, dur):
    return label(fx.shot('macro63', t), 'Penn LJS 51, f. 63v', '79 trees, a red letter over each')


def sc_book3d(t, dur):
    im = fx.shot('open_book', t)
    d = ImageDraw.Draw(im, 'RGBA')
    return label(im, 'Penn LJS 51', '3D model from OPenn’s photographs')


def sc_case3d(t, dur):
    return label(fx.shot('casebook57', t), 'Penn LJS 51, f. 57v', 'a cipher with red letters, then the answer in clear')


def sc_book106(t, dur):
    return label(fx.shot('turn106', t), 'Penn LJS 51, the last leaf', '3D model from OPenn’s photographs')


def sc_open_r(t, dur):
    im = blurred_room(t)
    d = ImageDraw.Draw(im)
    text_c(d, (W / 2, 200), 'Still open', F_H2, fill=GOLD)
    rows = ['7 ciphers with a missing or incomplete answer',
            'the order of the quires: a physical check of the binding at Penn',
            'readings made by a model and checked on Penn’s master images',
            'f. 106v corrected by Alan Elbaum; the rest awaits an Arabist']
    for i, r in enumerate(rows):
        a = (t - 0.6 - i * (dur / 5)) / 0.7
        if a > 0:
            text_c(d, (W / 2, 370 + i * 115), r, F_BODY, fill=mix(BG, INK, a))
    return im


def sc_end3d(t, dur):
    im = fx.shot('room_out', t)
    a = ease((t - 2.0) / 1.5)
    if a > 0:
        sh = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).rectangle((0, 380, W, 640), fill=(0, 0, 0, int(150 * a)))
        ImageDraw.Draw(sh).rectangle((0, 975, W, H), fill=(0, 0, 0, int(160 * a)))
        sh = sh.filter(ImageFilter.GaussianBlur(50))
        im = im.convert('RGBA')
        im.alpha_composite(sh)
        L = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        d = ImageDraw.Draw(L)
        text_c(d, (W / 2, 470), 'Can you read a tree?', F_TITLE, fill=(255, 248, 232, int(255 * a)))
        text_c(d, (W / 2, 570), 'cyphersolver  ·  Ibn al-Durayhim’s cipher casebook', F_SMALL,
               fill=(235, 220, 195, int(235 * a)))
        text_c(d, (W / 2, 1010), 'Images: University of Pennsylvania Libraries, Kislak Center, LJS 51, via OPenn (public '
               'domain). 3D model and readings: Cyphersolver. Synthetic voice: Kokoro. Original score.',
               font('cambria.ttc', 24), fill=(225, 210, 185, int(220 * a)))
        im = overlay(im, L, 16, 0.9)
    b = ease((t - dur + 2.0) / 2.0)
    return Image.blend(im, blank(), b) if b > 0 else im


def sc_poem_t(which, t, dur):
    im = shade(pan('106v', (100, 1150, 1700, 2250), (160, 1200, 1640, 2200), t / max(dur, 1)))
    im = Image.blend(im, blank(), 0.8)
    for i, (a1, a2, e1, e2) in enumerate(POEM):
        y = 260 + i * 330
        if which is None:
            u = 1.0
        elif which == i:
            u = min(1.0, t / max(dur * 0.55, 1))
        else:
            u = 1.0 if which > i else 0.0
        dimmed = which is not None and which != i
        if u > 0:
            col = (120, 108, 92) if dimmed else (255, 226, 160)
            im = fx.typed_arabic(im, a1 + '   ' + a2, (W / 2, y), F_AR, u, color=col)
            if not dimmed and which is not None:
                d = ImageDraw.Draw(im)
                c = mix(BG, GOLD, (t - dur * 0.35) / 0.8)
                text_c(d, (W / 2, y + 100), e1, F_SMALL, fill=c)
                text_c(d, (W / 2, y + 145), e2, F_SMALL, fill=c)
    d = ImageDraw.Draw(im)
    text_c(d, (W / 2, 960), 'ṭawīl metre · rhyme -ḍā · [...] the damaged word, still unread', font('cambriai.ttf', 28),
           fill=DIM)
    return im


def sc_history(t, dur):
    im = blurred_room(t)
    d = ImageDraw.Draw(im)
    x0, x1, y = 200, 1720, 470
    def X(year):
        return x0 + (year - 800) / (1500 - 800) * (x1 - x0)
    d.line((x0, y, x1, y), fill=(120, 106, 86), width=3)
    for yr in range(800, 1501, 100):
        d.line((X(yr), y - 8, X(yr), y + 8), fill=(120, 106, 86), width=2)
        text_c(d, (X(yr), y + 36), str(yr), F_SMALL, fill=(130, 116, 96))
    text_c(d, (W / 2, 170), 'Cipher in the medieval Arab world', F_H2, fill=GOLD)
    marks = [(850, 'al-Kindī', 'treatise'), (1268, 'Ibn ʿAdlān', 'treatise'), (1361, 'Ibn al-Durayhim', 'treatise'),
             (1412, 'al-Qalqashandī', 'chancery manual')]
    for i, (yr, who, what) in enumerate(marks):
        a = (t - 0.6 - i * 1.4) / 0.6
        if a > 0:
            c = mix(BG, INK, a)
            d.ellipse((X(yr) - 9, y - 9, X(yr) + 9, y + 9), fill=c)
            yy = y - 70 - (i % 2) * 70
            d.line((X(yr), y - 12, X(yr), yy + 22), fill=mix(BG, DIM, a), width=2)
            text_c(d, (X(yr), yy), who, F_SMALL, fill=c)
            text_c(d, (X(yr), yy - 34), what, font('cambriai.ttf', 24), fill=mix(BG, DIM, a))
    tb = dur * 0.5
    if t > tb:
        a = (t - tb) / 0.8
        d.rectangle((X(1325), y + 70, X(1361), y + 96), fill=mix(BG, GOLD, a))
        text_c(d, (X(1343), y + 150), 'Penn LJS 51', F_BODY, fill=mix(BG, GOLD, a))
        text_c(d, (X(1343), y + 205), 'the messages themselves, c. 1325–1361', F_SMALL, fill=mix(BG, INK, a))
        text_c(d, (W / 2, 880), 'treatises survive; real cipher letters almost never do', font('cambriai.ttf', 34), fill=mix(BG, DIM, a))
    return im


SCENES3D = {
    'history': sc_history,
    'title3d': sc_title3d, 'treesclose3d': sc_treesclose3d, 'drawtree1': sc_drawtree1, 'drawtree2': sc_drawtree2,
    'macro3d': sc_macro3d, 'case3d': sc_case3d, 'end3d': sc_end3d, 'book3d': sc_book3d, 'book106': sc_book106,
    'abjad': sc_abjad_p, 'abjad1': sc_abjad1_p, 'open': sc_open_r,
    'poem': lambda t, d: sc_poem_t(None, t, d), 'poem1': lambda t, d: sc_poem_t(0, t, d),
    'poem2': lambda t, d: sc_poem_t(1, t, d),
}
