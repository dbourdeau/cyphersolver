"""Build the bookshelf books for the 3D reading room: docs/library/books/<id>/ and books/index.json.

    python -I targets/_bookshelf/build.py            # every book
    python -I targets/_bookshelf/build.py segur cat9 # some books (index.json is always rewritten in full)

Format: the same as docs/library/voynich/ (pages/<id>.jpg 720x1040, detail/<id>.jpg 1500x2160, pages.json,
leaf-meshes.json, config.json, stack-left/right.jpg). A volume photographed binding to binding is built as itself;
any other book is a facsimile of its pages, with a generated binding and title leaf (see build()).
Inputs: books.py (the shelf), source scans under src/ (fetch.py) and images tracked in the repository.
"""
import os, re, sys, json, math, random, shutil, zlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

Image.MAX_IMAGE_PIXELS = None
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from books import BOOKS, AUTO, ROOT  # noqa: E402

OUT = os.path.join(ROOT, 'docs', 'library', 'books')
PW, PH = 720, 1040          # page
DW, DH = 1500, 2160         # detail
F = 'C:/Windows/Fonts/'
FONT = dict(bold=F + 'palab.ttf', reg=F + 'pala.ttf', it=F + 'palai.ttf', bi=F + 'palabi.ttf')


def sh(s):
    return zlib.crc32(s.encode('utf8'))


def font(kind, size):
    return ImageFont.truetype(FONT[kind], int(size))


def hexrgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgbhex(c):
    return '#%02x%02x%02x' % tuple(int(max(0, min(255, v))) for v in c)


def resolve(p):
    if p.startswith('src/') or p.startswith('../'):
        return os.path.normpath(os.path.join(HERE, p))
    return os.path.join(ROOT, p)


# ------------------------------------------------------------------ textures
def noise(w, h, seed, scales=(4, 16, 64, 256), weights=(0.15, 0.25, 0.3, 0.3)):
    rng = np.random.default_rng(seed)
    acc = np.zeros((h, w), np.float32)
    for s, wt in zip(scales, weights):
        sw, sh = max(2, w // s), max(2, h // s)
        small = rng.random((sh, sw)).astype(np.float32)
        acc += wt * np.asarray(Image.fromarray((small * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC),
                               np.float32) / 255.0
    acc -= acc.min()
    return acc / max(acc.max(), 1e-6)


def tinted(w, h, base, seed, amp=0.18, grain=0.05):
    n = noise(w, h, seed)
    g = np.random.default_rng(seed + 1).random((h, w)).astype(np.float32)
    b = np.array(base, np.float32)[None, None, :]
    f = 1 + amp * (n[..., None] - 0.5) * 2 + grain * (g[..., None] - 0.5)
    return Image.fromarray(np.clip(b * f, 0, 255).astype(np.uint8))


def vignette(img, strength=0.35):
    w, h = img.size
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((x - w / 2) / (w / 2)) ** 2 + ((y - h / 2) / (h / 2)) ** 2) / math.sqrt(2)
    f = 1 - strength * np.clip(d, 0, 1) ** 2.2
    a = np.asarray(img, np.float32) * f[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


PAPER = {'paper': (236, 226, 202), 'vellum': (226, 210, 172), 'print': (238, 230, 210)}


def paper(w, h, kind, seed):
    base = PAPER[kind]
    img = tinted(w, h, base, seed, amp=0.06 if kind != 'vellum' else 0.10, grain=0.04)
    return vignette(img, 0.12 if kind != 'vellum' else 0.2)


def marbled(w, h, seed, palette):
    """Stone/comb marbling: thin stripes pushed around by two layers of domain warp."""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    n1 = noise(w, h, seed + 3, scales=(48, 128, 320), weights=(0.3, 0.4, 0.3))
    n2 = noise(w, h, seed + 7, scales=(48, 128, 320), weights=(0.3, 0.4, 0.3))
    n3 = noise(w, h, seed + 9, scales=(8, 24), weights=(0.5, 0.5))
    u = x + 260 * (n1 - 0.5) + 25 * (n3 - 0.5)
    v = y + 260 * (n2 - 0.5)
    u2 = u + 40 * np.sin(v / 37.0)
    s = (u2 * 0.8 + v * 0.6) / 17.0 + 3.0 * n2
    idx = np.floor(s).astype(int) % len(palette)
    frac = s - np.floor(s)
    pal = np.array(palette, np.float32)
    c0, c1 = pal[idx], pal[(idx + 1) % len(palette)]
    t = np.clip((frac - 0.7) / 0.3, 0, 1)[..., None]
    c = c0 * (1 - t) + c1 * t
    vein = np.exp(-((frac - 0.5) / 0.035) ** 2)[..., None]
    c = c * (1 - 0.35 * vein)
    c *= (0.92 + 0.16 * n3[..., None])
    c = 0.8 * c + 0.2 * np.array((226, 214, 188), np.float32)
    return Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))


MARBLE = [
    [(52, 70, 108), (150, 64, 50), (206, 182, 124), (226, 216, 194), (74, 96, 76), (190, 120, 70)],
    [(112, 44, 42), (44, 58, 92), (200, 170, 110), (232, 222, 200), (92, 116, 138), (60, 40, 36)],
    [(38, 76, 78), (182, 146, 84), (138, 58, 44), (230, 220, 196), (46, 48, 74), (120, 140, 110)],
]


def leather(w, h, color, seed, style):
    base = hexrgb(color)
    if style == 'vellum':
        img = tinted(w, h, base, seed, amp=0.16, grain=0.04)
        img = vignette(img, 0.35)
    elif style == 'cloth':
        img = tinted(w, h, base, seed, amp=0.08, grain=0.10)
        a = np.asarray(img, np.float32)
        y, x = np.mgrid[0:h, 0:w]
        weave = 1 + 0.05 * (np.sin(x * 1.9) * np.sin(y * 1.9))
        img = Image.fromarray(np.clip(a * weave[..., None], 0, 255).astype(np.uint8))
        img = vignette(img, 0.4)
    else:
        img = tinted(w, h, base, seed, amp=0.22, grain=0.10)
        # pebbled grain
        g = noise(w, h, seed + 11, scales=(2, 3), weights=(0.5, 0.5))
        a = np.asarray(img, np.float32) * (0.94 + 0.12 * g[..., None])
        img = vignette(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)), 0.45)
    return img


def gold_fill(size, seed=0):
    w, h = size
    y = np.linspace(0, 1, h, dtype=np.float32)[:, None]
    n = noise(w, h, seed + 5, scales=(4, 16), weights=(0.5, 0.5))
    t = 0.5 + 0.5 * np.sin(y * 9) * 0.6 + (n - 0.5) * 0.5
    lo, hi = np.array((150, 108, 38), np.float32), np.array((240, 205, 120), np.float32)
    c = lo[None, None] * (1 - t[..., None]) + hi[None, None] * t[..., None]
    return Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))


def draw_gilt_text(img, xy, text, fnt, gilt, ink=(70, 45, 25), anchor='mm', seed=0):
    """Gilt: shadow + gold gradient through a text mask; ink: plain dark ink."""
    w, h = img.size
    mask = Image.new('L', (w, h), 0)
    ImageDraw.Draw(mask).text(xy, text, font=fnt, anchor=anchor, fill=255)
    if gilt:
        shd = mask.filter(ImageFilter.GaussianBlur(1.2))
        dark = Image.new('RGB', (w, h), (20, 12, 6))
        img.paste(dark, (2, 2), shd.point(lambda v: int(v * 0.8)))
        img.paste(gold_fill((w, h), seed), (0, 0), mask)
    else:
        img.paste(Image.new('RGB', (w, h), ink), (0, 0), mask)


def gilt_line(img, box, gilt, width=2, ink=(70, 45, 25), seed=0):
    w, h = img.size
    m = Image.new('L', (w, h), 0)
    ImageDraw.Draw(m).rectangle(box, outline=255, width=width)
    if gilt:
        img.paste(gold_fill((w, h), seed), (0, 0), m)
    else:
        img.paste(Image.new('RGB', (w, h), ink), (0, 0), m)


def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ''
    for wd in words:
        t = (cur + ' ' + wd).strip()
        if fnt.getlength(t) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines


def fit_lines(text, kind, size, maxw, maxlines, minsize=12):
    while True:
        f = font(kind, size)
        ls = wrap(text, f, maxw)
        if len(ls) <= maxlines or size <= minsize:
            return f, ls
        size -= 1


# ------------------------------------------------------------------ generated faces
def cover(b, outside=True, back=False):
    c = b['cover']
    seed = sh(b['id']) % 10000 + (50 if back else 0)
    img = leather(PW, PH, c['color'], seed, c['style'])
    gilt = c.get('gilt', False)
    ink = (60, 40, 22) if c['style'] == 'vellum' else (225, 215, 190)
    if c['style'] in ('leather', 'cloth'):
        gilt_line(img, (34, 34, PW - 35, PH - 35), gilt, 3, ink, seed)
        gilt_line(img, (48, 48, PW - 49, PH - 49), gilt, 1, ink, seed)
        for cx, cy in [(48, 48), (PW - 49, 48), (48, PH - 49), (PW - 49, PH - 49)]:
            m = Image.new('L', (PW, PH), 0)
            ImageDraw.Draw(m).regular_polygon((cx, cy, 9), 4, rotation=45, fill=255)
            img.paste(gold_fill((PW, PH), seed) if gilt else Image.new('RGB', (PW, PH), ink), (0, 0), m)
    if back:
        return img
    d = ImageDraw.Draw(img)
    if c.get('medallion'):
        m = Image.new('L', (PW, PH), 0)
        md = ImageDraw.Draw(m)
        cx, cy = PW / 2, PH * 0.66
        md.ellipse((cx - 105, cy - 150, cx + 105, cy + 150), outline=255, width=3)
        md.ellipse((cx - 91, cy - 132, cx + 91, cy + 132), outline=255, width=1)
        for k in range(16):
            a = k * math.pi / 8
            md.line((cx + 34 * math.cos(a), cy + 48 * math.sin(a),
                     cx + 80 * math.cos(a), cy + 114 * math.sin(a)), fill=255, width=2)
        md.regular_polygon((cx, cy, 16), 8, fill=255)
        img.paste(gold_fill((PW, PH), seed), (0, 0), m)
        ty = 150
    else:
        ty = 230
    if c['style'] == 'vellum':
        # archival limp vellum: ink title written high on the board
        f, ls = fit_lines(b['title'], 'bi', 46, PW - 170, 4)
        y = 180
        for ln in ls:
            draw_gilt_text(img, (PW / 2, y), ln, f, False, (62, 40, 22))
            y += f.size * 1.2
        draw_gilt_text(img, (PW / 2, y + 26), b['date'], font('it', 34), False, (62, 40, 22))
        draw_gilt_text(img, (PW / 2, PH - 150), b['shelf'].split(',')[0], font('it', 22), False, (90, 66, 40))
        return img
    # gilt (or ink) title panel
    f, ls = fit_lines(b['title'].upper(), 'bold', 40, PW - 210, 4, 22)
    lh = f.size * 1.25
    ph = lh * len(ls) + 120
    top = ty if c.get('medallion') else (PH * 0.36 - ph / 2)
    gilt_line(img, (100, top - 30, PW - 101, top + ph), gilt, 2, ink, seed)
    y = top + 10 + lh / 2
    for ln in ls:
        draw_gilt_text(img, (PW / 2, y), ln, f, gilt, ink, seed=seed)
        y += lh
    m = Image.new('L', (PW, PH), 0)
    ImageDraw.Draw(m).line((PW / 2 - 60, y + 4, PW / 2 + 60, y + 4), fill=255, width=2)
    img.paste(gold_fill((PW, PH), seed) if gilt else Image.new('RGB', (PW, PH), ink), (0, 0), m)
    draw_gilt_text(img, (PW / 2, y + 40), b['date'], font('it', 30), gilt, ink, seed=seed)
    return img


def endpaper(b, n):
    if b['cover']['style'] == 'vellum':
        return paper(PW, PH, 'vellum', n)
    img = marbled(PW, PH, sh(b['id']) % 1000 + n, MARBLE[sh(b['id']) % len(MARBLE)])
    return vignette(img, 0.15)


def title_page(b):
    img = paper(PW, PH, b['paper'], 7)
    ink = (48, 34, 22)
    f, ls = fit_lines(b['title'], 'bold', 40, PW - 160, 4, 24)
    y = 230
    d = ImageDraw.Draw(img)
    for ln in ls:
        d.text((PW / 2, y), ln, font=f, fill=ink, anchor='mm')
        y += f.size * 1.25
    y += 18
    d.text((PW / 2, y), b['date'], font=font('it', 28), fill=ink, anchor='mm')
    y += 40
    d.text((PW / 2, y), b['place'], font=font('reg', 22), fill=(80, 62, 44), anchor='mm')
    y += 60
    d.line((PW / 2 - 90, y, PW / 2 + 90, y), fill=(120, 90, 60), width=1)
    y += 46
    fs, ls = fit_lines(b['shelf'], 'reg', 21, PW - 170, 3, 15)
    for ln in ls:
        d.text((PW / 2, y), ln, font=fs, fill=(70, 54, 38), anchor='mm')
        y += fs.size * 1.35
    y += 44
    fo, ls = fit_lines(b['outcome'], 'it', 24, PW - 170, 3, 16)
    col = (120, 30, 24) if b['kind'] == 'solved' else (40, 60, 100)
    for ln in ls:
        d.text((PW / 2, y), ln, font=fo, fill=col, anchor='mm')
        y += fo.size * 1.35
    # foot: image credit and provenance of this facsimile
    fc, ls = fit_lines('Images: ' + b['credit'], 'reg', 15, PW - 170, 4, 11)
    yy = PH - 120 - len(ls) * fc.size * 1.35
    for ln in ls:
        d.text((PW / 2, yy), ln, font=fc, fill=(96, 80, 60), anchor='mm')
        yy += fc.size * 1.35
    d.text((PW / 2, PH - 78), 'A facsimile for the Cyphersolver reading room', font=font('it', 15),
           fill=(110, 92, 70), anchor='mm')
    if b.get('slug'):
        d.text((PW / 2, PH - 56), 'Write-up: %s.html' % b['slug'], font=font('reg', 13), fill=(110, 92, 70),
               anchor='mm')
    return img


def spine(b):
    w, h = 260, 1040
    c = b['cover']
    img = leather(w, h, c['color'], sh(b['id']) % 1000 + 99, c['style'])
    gilt = c.get('gilt', False)
    ink = (62, 40, 22) if c['style'] == 'vellum' else (225, 215, 190)
    a = np.asarray(img, np.float32)
    bands = [150, 300, 750, 900] if c['style'] != 'vellum' else []
    for by in bands:
        yy = np.arange(h)[:, None]
        prof = np.exp(-((yy - by) / 9.0) ** 2)
        a = a * (1 + 0.25 * prof[..., None]) - 30 * np.exp(-((yy - by - 13) / 4.0) ** 2)[..., None]
    x = np.linspace(-1, 1, w)[None, :]
    a = a * (0.75 + 0.25 * np.cos(x * 1.3))[..., None]
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    for by in bands:
        gilt_line(img, (18, by - 3, w - 19, by + 3), gilt, 1, ink, 3)
    # title, vertical, reading top to bottom
    L, H2 = 560 if bands else 760, 150
    txt = Image.new('L', (L, H2), 0)
    f, ls = fit_lines(b['shortTitle'].upper(), 'bold', 46, L - 30, 2, 20)
    td = ImageDraw.Draw(txt)
    lh = f.size * 1.15
    y0 = H2 / 2 - lh * (len(ls) - 1) / 2
    for i, ln in enumerate(ls):
        td.text((L / 2, y0 + i * lh), ln, font=f, fill=255, anchor='mm')
    rot = txt.rotate(-90, expand=True)
    ox, oy = (w - H2) // 2, (h - L) // 2 if not bands else 310 + (440 - L) // 2
    if bands:
        oy = 300 + (450 - L) // 2
    full = Image.new('L', (w, h), 0)
    full.paste(rot, (ox, oy))
    fill = gold_fill((w, h), 4) if gilt else Image.new('RGB', (w, h), ink)
    if gilt:
        shd = full.filter(ImageFilter.GaussianBlur(1.2))
        img.paste(Image.new('RGB', (w, h), (20, 12, 6)), (2, 2), shd.point(lambda v: int(v * 0.8)))
    img.paste(fill, (0, 0), full)
    d8 = Image.new('L', (w, h), 0)
    dd = ImageDraw.Draw(d8)
    fd, ld = fit_lines(b['date'], 'it', 30, w - 50, 2, 16)
    yy = (bands[2] + bands[3]) / 2 - (len(ld) - 1) * fd.size * 0.6 if bands else h - 120
    for ln in ld:
        dd.text((w / 2, yy), ln, font=fd, fill=255, anchor='mm')
        yy += fd.size * 1.2
    img.paste(fill, (0, 0), d8)
    return img


# ------------------------------------------------------------------ image pages
def autotrim(im, thr=40):
    g = np.asarray(im.convert('L'), np.float32)
    h, w = g.shape
    rows = g.mean(axis=1)
    cols = g.mean(axis=0)
    def span(v, n):
        lo, hi = 0, n
        while lo < n * 0.25 and v[lo] < thr:
            lo += 1
        while hi > n * 0.75 and v[hi - 1] < thr:
            hi -= 1
        return lo, hi
    y0, y1 = span(rows, h)
    x0, x1 = span(cols, w)
    return im.crop((x0, y0, x1, y1))


def half(im, side):
    g = np.asarray(im.convert('L'), np.float32)
    h, w = g.shape
    band = g[int(h * 0.15):int(h * 0.85)]
    col = band.mean(axis=0)
    k = max(3, w // 200)
    col = np.convolve(col, np.ones(k) / k, mode='same')
    a, z = int(w * 0.38), int(w * 0.62)
    gx = a + int(np.argmin(col[a:z]))
    return im.crop((0, 0, gx, h)) if side == 'L' else im.crop((gx, 0, w, h))


# ------------------------------------------------------------------ meshes, stacks
def rect_mesh(nx=30, ny=44, W=450, H=650):
    V, I = [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x, y = round(W * i / nx, 2), round(H * j / ny, 2)
            V.append([x, y, x, y])
    idx = lambda i, j: j * (nx + 1) + i
    for j in range(ny):
        for i in range(nx):
            a, bq, c, dq = idx(i, j), idx(i + 1, j), idx(i, j + 1), idx(i + 1, j + 1)
            I += [a, c, bq, bq, c, dq]          # same winding as the Voynich meshes
    loop = [idx(0, j) for j in range(ny + 1)] + [idx(i, ny) for i in range(1, nx + 1)] \
        + [idx(nx, j) for j in range(ny - 1, -1, -1)] + [idx(i, 0) for i in range(nx - 1, 0, -1)]
    return dict(vertices=V, indices=I, borders=[loop])


def stack_texture(kind, seed):
    w, h = 784, 1280
    base = np.array({'paper': (214, 200, 170), 'print': (222, 210, 182), 'vellum': (196, 176, 136)}[kind], np.float32)
    rng = np.random.default_rng(seed)
    cols = noise(w, 1, seed, scales=(1, 2, 4, 8), weights=(0.4, 0.3, 0.2, 0.1))[0]
    lines = (cols - 0.5) * 0.30
    n = noise(w, h, seed + 1, scales=(8, 64, 256), weights=(0.3, 0.4, 0.3))
    f = 1 + lines[None, :] + 0.10 * (n - 0.5)
    if kind == 'vellum':
        wav = 18 * np.sin(np.arange(h) / 140.0)[:, None] + 0 * f
        f = f + 0.06 * np.sin((np.arange(w)[None, :] + wav) / 9.0)
    a = base[None, None, :] * f[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


# ------------------------------------------------------------------ book
# ------------------------------------------------------------------ the book
# Every book is built the same way. Where the volume is photographed from binding to binding (books.py volume=...),
# it is built as itself: its own boards, pastedowns and spine, every view a leaf. Otherwise the book is a
# reproduction, a facsimile of the pages the write-up shows, bound in a plain generated binding with a title leaf, as
# a printed facsimile is. In both, a page is the photograph of the page, edge to edge: no card, frame, caption or label
# is drawn on it (labels, credits and captions stay in pages.json for the reader's panel).
def source(pg):
    """The photographed page as itself: the crop the book asks for, then the dark ground of the photograph trimmed."""
    src = Image.open(resolve(pg['path'])).convert('RGB')
    if pg['opts'].get('box'):
        x0, y0, x1, y1 = pg['opts']['box']
        src = src.crop((int(x0 * src.width), int(y0 * src.height), int(x1 * src.width), int(y1 * src.height)))
    if pg['opts'].get('half'):
        src = half(src, pg['opts']['half'])
    if pg['opts'].get('trim', True):
        src = autotrim(src, thr=60)
    return src


def facsimile(b, src, aspect):
    """The page at detail size. A photograph close to the leaf's shape fills it; one of another shape (a letter
    folded across, a strip) is printed on the facsimile's paper at the largest size that fits, as a facsimile does."""
    ar = src.width / src.height
    if abs(ar / aspect - 1) < .12:
        return src.resize((DW, DH), Image.LANCZOS)
    img = paper(DW, DH, b['paper'], sh(str(src.size)) % 10000)
    m = int(DW * .035)
    r = min((DW - 2 * m) / src.width, (DH - 2 * m) / src.height)
    nw, nh = max(1, int(src.width * r)), max(1, int(src.height * r))
    img.paste(src.resize((nw, nh), Image.LANCZOS), ((DW - nw) // 2, (DH - nh) // 2))
    return img


def build(b):
    bid = b['id']
    od = os.path.join(OUT, bid)
    if os.path.isdir(od):
        shutil.rmtree(od)
    os.makedirs(os.path.join(od, 'pages'))
    os.makedirs(os.path.join(od, 'detail'))
    n = [0]

    def nid():
        n[0] += 1
        return 'p%03d' % (n[0] - 1)

    def save(img_page, det=None):
        i = nid()
        img_page.save(os.path.join(od, 'pages', i + '.jpg'), quality=80, optimize=True)
        if det is not None:
            det.save(os.path.join(od, 'detail', i + '.jpg'), quality=66, optimize=True)
        return i

    vol = b.get('volume')
    pgs = list(b['pages'])
    by_view = {}
    if vol:
        by_view = {int(re.search(r'(\d+)\.jpg$', pg['path']).group(1)): pg for pg in pgs}
        a, z = vol['leaves']
        body = [by_view[v] for v in range(a, z + 1)]
    else:
        body = pgs
    srcs = [source(pg) for pg in body]
    aspect = float(np.clip(np.median([s.width / s.height for s in srcs]), .55, 1.0)) if srcs else .692

    def face(pg, src, label=None, stretch=False):
        det = src.resize((DW, DH), Image.LANCZOS) if stretch else facsimile(b, src, aspect)
        i = save(det.resize((PW, PH), Image.LANCZOS), det)
        f = {'id': i, 'label': label or pg['label'], 'credit': pg['credit']}
        if pg['opts'].get('caption'):
            f['caption'] = pg['opts']['caption']
        return f

    leaves = []
    cov_aspect = None
    if vol:                                      # the volume's own boards
        fs = source(by_view[vol['front']])
        cov_aspect = fs.width / fs.height
        f0 = face(by_view[vol['front']], fs, 'Front board (outside)', True)
        f1 = face(by_view[vol['front_inside']], source(by_view[vol['front_inside']]), 'Front board (inside)', True)
        leaves.append({'folio': 'cover', 'front': f0, 'back': f1, 'board': True})
    else:                                        # a facsimile's binding and title leaf
        f0 = save(cover(b))
        f1 = save(endpaper(b, 1))
        leaves.append({'folio': 'cover', 'front': {'id': f0, 'label': 'Front cover (outside)'},
                       'back': {'id': f1, 'label': 'Front cover (inside)'}, 'board': True})
        t0 = save(title_page(b))
        t1 = save(paper(PW, PH, b['paper'], 8))
        leaves.append({'folio': 'title', 'front': {'id': t0, 'label': 'Title leaf'},
                       'back': {'id': t1, 'label': 'Title leaf verso (blank)'}})
    faces = [face(pg, src) for pg, src in zip(body, srcs)]
    if len(faces) % 2:
        faces.append({'id': save(paper(PW, PH, b['paper'], 9)), 'label': 'Blank'})
    for k in range(0, len(faces), 2):
        leaves.append({'folio': k // 2 + 1, 'front': faces[k], 'back': faces[k + 1]})
    if vol:
        e0 = face(by_view[vol['back_inside']], source(by_view[vol['back_inside']]), 'Back board (inside)', True)
        e1 = face(by_view[vol['back']], source(by_view[vol['back']]), 'Back board (outside)', True)
        leaves.append({'folio': 'back cover', 'front': e0, 'back': e1, 'board': True})
    else:
        e0 = save(endpaper(b, 2))
        e1 = save(cover(b, back=True))
        leaves.append({'folio': 'back cover', 'front': {'id': e0, 'label': 'Back cover (inside)'},
                       'back': {'id': e1, 'label': 'Back cover (outside)'}, 'board': True})
    sid = nid()
    sp = source(by_view[vol['spine']]).resize((260, PH), Image.LANCZOS) if vol else spine(b)
    sp.save(os.path.join(od, 'pages', sid + '.jpg'), quality=82, optimize=True)
    return finish(b, od, leaves, sid, len(pgs), aspect, cov_aspect)


def finish(b, od, leaves, sid, npages, leaf_aspect=0.692, cov_aspect=None):
    bid = b['id']
    pages = leaves + [{'spine': {'id': sid, 'label': 'Spine'}}]
    json.dump(pages, open(os.path.join(od, 'pages.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    mesh = rect_mesh()
    meshes = {lf['front']['id']: mesh for lf in leaves if not lf.get('board')}
    json.dump(meshes, open(os.path.join(od, 'leaf-meshes.json'), 'w'), separators=(',', ':'))
    st = stack_texture(b['paper'], sh(bid) % 1000)
    st.save(os.path.join(od, 'stack-left.jpg'), quality=80)
    st.transpose(Image.FLIP_LEFT_RIGHT).save(os.path.join(od, 'stack-right.jpg'), quality=80)
    nleaves = len(leaves)
    cfg = {
        'title': b['title'], 'shortTitle': b['shortTitle'], 'direction': b.get('direction', 'ltr'),
        'dims': {'leafAspect': round(leaf_aspect, 3), 'coverToLeafHeight': 1.03 if cov_aspect else 1.04,
                 'coverToLeafWidth': round(max(1.02, cov_aspect * 1.03 / leaf_aspect), 3) if cov_aspect else 1.05,
                 'pagesThickness': round(max(0.03, 0.004 * nleaves), 3), 'boardThickness': 0.02,
                 'heightMm': b['heightMm']},
        'credit': b['credit'], 'slug': b.get('slug'), 'catalogueId': b.get('catalogueId'), 'kind': b['kind'],
        'date': b['date'], 'place': b['place'], 'shelfmark': b['shelf'], 'outcome': b['outcome'],
        'leafCount': nleaves, 'imagePages': npages, **({'volume': True} if b.get('volume') else {}),
    }
    json.dump(cfg, open(os.path.join(od, 'config.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(bid, 'leaves', nleaves, 'image pages', npages, flush=True)
    return nleaves


def spine_colors(b):
    c = b['cover']
    if c['style'] == 'vellum':
        return c['color'], '#4a3420'
    return c['color'], '#d9b968' if c.get('gilt') else '#e6dcc4'


def leaf_count(bid):
    p = os.path.join(OUT, bid, 'pages.json')
    if not os.path.exists(p):
        return None
    return sum(1 for x in json.load(open(p, encoding='utf8')) if 'front' in x)


def write_index():
    vpages = json.load(open(os.path.join(ROOT, 'docs', 'library', 'voynich', 'pages.json'), encoding='utf8'))
    lpages = json.load(open(os.path.join(ROOT, 'docs', 'library', 'pages.json'), encoding='utf8'))
    idx = [
        {'id': 'ljs51', 'title': 'Ibn al-Durayhim\u2019s Cipher Casebook (Penn LJS 51)', 'shortTitle': 'LJS 51',
         'kind': 'solved', 'builtin': True, 'date': 'c. 1350', 'place': 'Syria / Egypt',
         'spine': {'color': '#5b3b22', 'text': '#d9b968'}, 'slug': 'qaysarani1350', 'catalogueId': None,
         'direction': 'rtl', 'leaves': len(lpages) // 2,
         'credit': 'University of Pennsylvania Libraries, Lawrence J. Schoenberg Collection, LJS 51'},
        {'id': 'voynich', 'title': 'The Voynich Manuscript (Beinecke MS 408)', 'shortTitle': 'Voynich MS',
         'kind': 'unsolved', 'builtin': True, 'date': 'early 15th century', 'place': 'Central Europe',
         'spine': {'color': '#cdb88c', 'text': '#4a3420'}, 'slug': 'voynich', 'catalogueId': None,
         'direction': 'ltr', 'leaves': sum(1 for x in vpages if 'front' in x),
         'credit': 'Beinecke Rare Book & Manuscript Library, Yale University, MS 408 (open access / public domain)'},
    ]
    idx[0].update(outcome='Key from adjacent plaintext', shelf='Penn LJS 51', faces=faces_of(lpages, builtin='ljs51'))
    idx[1].update(outcome='Not solved', shelf='Beinecke MS 408', faces=faces_of(vpages))
    for b in BOOKS:
        col, txt = spine_colors(b)
        p = os.path.join(OUT, b['id'], 'pages.json')
        idx.append({'id': b['id'], 'title': b['title'], 'shortTitle': b['shortTitle'], 'kind': b['kind'],
                    'date': b['date'], 'place': b['place'], 'spine': {'color': col, 'text': txt},
                    'slug': b.get('slug'), 'catalogueId': b.get('catalogueId'),
                    'direction': b.get('direction', 'ltr'), 'leaves': leaf_count(b['id']), 'credit': b['credit'],
                    'outcome': b.get('outcome'), 'shelf': b.get('shelf'),
                    'auto': any(x is b for x in AUTO) or None,
                    'faces': faces_of(json.load(open(p, encoding='utf8'))) if os.path.exists(p) else None})
    # when each book's write-up first went up (docs/_dates.json), for the catalogue's newest-first order and the
    # new-acquisitions display; and the special collections: the books that give the whole document
    dates = json.load(open(os.path.join(ROOT, 'docs', '_dates.json'), encoding='utf8')).get('pages', {})
    for e in idx:
        slug = e.get('slug')
        e['added'] = dates.get(slug, {}).get('first') if slug and e.get('kind') != 'unsolved' else None
        e['special'] = e['id'] in SPECIAL or None
    json.dump(idx, open(os.path.join(OUT, 'index.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)


# complete facsimiles of a whole document (the others are excerpts): LJS 51 and MS 408 in full, the Agenais
# mémoire, ff. 152-156 and its dorse, and the Napoleon III-Eugénie dispatch volume NAF 11355
SPECIAL = {'ljs51', 'voynich', 'memoire1560', 'naf11355'}   # naf11355: NAF 11355, all 78 views of the volume


def faces_of(pages, builtin=None):
    # the three faces a book shows on the shelf (spine, front and back boards), so the shelf need not fetch each
    # book's pages.json; the pages themselves load only when the book is opened
    if builtin == 'ljs51':
        return {'spine': pages[-1]['id'], 'front': pages[0]['id'], 'back': pages[-2]['id']}
    leaves = [p for p in pages if 'front' in p]
    sp = next((p['spine']['id'] for p in pages if 'spine' in p), None)
    return {'spine': sp, 'front': leaves[0]['front']['id'], 'back': leaves[-1]['back']['id']}


if __name__ == '__main__':
    if sys.argv[1:] == ['--index']:          # rewrite index.json only
        write_index(); sys.exit()
    want = set(sys.argv[1:])
    os.makedirs(OUT, exist_ok=True)
    for b in BOOKS:
        if not want or b['id'] in want:
            build(b)
    write_index()
