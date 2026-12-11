"""Count printed lines on Entick pages (1795_0 setting) from the page images, with the IA OCR to name each line.

Working aid for the 8 Dec 2026 session. A page is fetched once into img/ (git-ignored) as a half-size JPEG of
image p + 35. Each column's text rows are found by horizontal ink projection; the running head (first band) is
dropped; column b continues the count from column a. Each OCR line is snapped to its band to give the headword.

    python linecount.py check            # compare with the blind counts in entick_lines.tsv (pages present in img/ or fetched)
    python linecount.py page 96 145 ...  # print numbered lines
"""
import html
import re
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).parent
IMG = HERE / 'img'
ID = 'bim_eighteenth-century_enticks-new-spelling-di_entick-john_1795_0'
_HOCR = None


def hocr_pages():
    global _HOCR
    if _HOCR is None:
        _HOCR = (IMG / 'hocr.html').read_text(encoding='utf-8')
    return _HOCR


def fetch(p):
    f = IMG / f'p{p}.jpg'
    if not f.exists():
        n = p + 35
        url = f'https://archive.org/download/{ID}/{ID}_jp2.zip/{ID}_jp2%2F{ID}_{n:04d}.jp2&ext=jpg'
        subprocess.run(['curl', '-sL', '-o', str(f), url], check=True)
    return f


def ocr_lines(p):
    txt = hocr_pages()
    m = re.search(r'<div class="ocr_page" id="page_%06d"[^>]*bbox 0 0 (\d+) (\d+)' % (p + 35), txt)
    W, H = int(m.group(1)), int(m.group(2))
    end = txt.find('<div class="ocr_page"', m.end())
    seg = txt[m.end():end if end > 0 else len(txt)]
    out = []
    for lm in re.finditer(r'<span class="ocr_line" id="[^"]+" title="bbox (\d+) (\d+) (\d+) (\d+)[^"]*">(.*?)</span>\s*(?=<span class="ocr_line"|</p>)', seg, re.S):
        x0, y0, x1, y1 = map(int, lm.groups()[:4])
        words = [html.unescape(w) for w in re.findall(r'>([^<]*)</span>', lm.group(5)) if w.strip()]
        out.append((x0, y0, x1, y1, ' '.join(words)))
    return W, H, out


def bands(col):
    """Text rows in a column image (2-D bool ink array): list of (top, bottom)."""
    prof = col.sum(axis=1).astype(float)
    thr = max(3, 0.02 * col.shape[1])
    on = prof > thr
    rows, start = [], None
    for y, v in enumerate(on):
        if v and start is None:
            start = y
        elif not v and start is not None:
            rows.append([start, y]); start = None
    if start is not None:
        rows.append([start, len(on)])
    rows = [r for r in rows if r[1] - r[0] >= 6]
    # merge fragments closer than a third of the pitch (descenders, accents)
    if len(rows) > 3:
        pitch = np.median(np.diff([(a + b) / 2 for a, b in rows]))
        merged = [rows[0]]
        for r in rows[1:]:
            if (r[0] + r[1]) / 2 - (merged[-1][0] + merged[-1][1]) / 2 < pitch * 0.45:
                merged[-1][1] = r[1]
            else:
                merged.append(r)
        rows = merged
    return rows


def count(p):
    im = np.asarray(Image.open(fetch(p)).convert('L'))
    W, H, ocr = ocr_lines(p)
    s = im.shape[1] / W
    # page area: longest bright run of columns and of rows (drops the scanner's dark border and the facing page)
    def run(v):
        best, cur, st = (0, 0), 0, 0
        for i, b in enumerate(v):
            if b:
                if cur == 0: st = i
                cur += 1
                if cur > best[1] - best[0]: best = (st, i + 1)
            else:
                cur = 0
        return best
    cx0, cx1 = run(np.median(im, axis=0) > 150)
    ry0, ry1 = run(np.percentile(im[:, cx0:cx1], 90, axis=1) > 150)
    page = np.zeros(im.shape, bool); page[ry0:ry1, cx0 + 25:cx1 - 25] = True
    ink = (im < 110) & page
    h, w = ink.shape
    # columns: split at the emptiest vertical strip in the middle third
    vprof = ink[int(h * .2):int(h * .8)].sum(axis=0)
    a3, b3 = cx0 + (cx1 - cx0) // 3, cx0 + 2 * (cx1 - cx0) // 3
    sm = np.convolve(vprof[a3:b3], np.ones(9), 'same')
    mid = a3 + int(np.argmax(sm))   # the column rule is the darkest vertical strip
    ink[:, mid - 12:mid + 12] = False
    # body region: drop the running head: rows above the first wide rule / gap
    res = []
    n = 0
    for ci, (x0, x1) in enumerate(((cx0, mid), (mid, cx1))):
        rows = bands(ink[:, x0:x1])
        heights = [b - a for a, b in rows]
        # running head = first band; drop bands that are tiny ink (page edge noise) at top/bottom
        rows = [r for r in rows if ink[r[0]:r[1], x0:x1].sum() > 400]
        if ci == 0:
            head = rows[0]
        rows = [r for r in rows if r[0] > head[1] + 5]
        # drop catchword / signature line at the bottom: a band far below the regular grid
        cents = [(a + b) / 2 for a, b in rows]
        pitch = float(np.median(np.diff(cents)))
        while len(rows) > 2 and cents[-1] - cents[-2] > pitch * 1.6:
            rows.pop(); cents.pop()
        lab = []
        for a, b in rows:
            n += 1
            cy = (a + b) / 2 / s
            cand = [o for o in ocr if (o[0] * s >= x0 - 40) and (o[0] * s < x1 - 40) and abs((o[1] + o[3]) / 2 - cy) < pitch / s * 0.5]
            text = ' | '.join(o[4] for o in sorted(cand))
            lab.append((n, 'ab'[ci], a, text))
        res.extend(lab)
    return res


def norm(t):
    return re.sub(r'[^a-z]', '', t.replace('ſ', 's').lower())


def check():
    ref = {}
    for l in open(HERE / 'entick_lines.tsv', encoding='utf-8'):
        if l.startswith('#') or l.startswith('page'):
            continue
        f = l.rstrip('\n').split('\t')
        if len(f) > 5 and f[4] == 'E' and int(f[0]) < 442:
            ref.setdefault(int(f[0]), []).append((int(f[1]), norm(f[5])))
    pages = [int(a) for a in sys.argv[2:]] or sorted(ref)
    ok = bad = 0
    for p in pages:
        if p not in ref:
            continue
        lines = count(p)
        by = {n: norm(t) for n, c, a, t in lines}
        for n, w in ref[p]:
            hit = [k for k, t in by.items() if t.startswith(w[:5])]
            good = n in hit
            ok += good; bad += not good
            if not good:
                print(f'MISS {p},{n} {w}: counter has {hit}  (lines={len(lines)})')
    print(f'check: {ok} ok, {bad} miss')


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        check()
    else:
        for p in map(int, sys.argv[2:]):
            for n, c, a, t in count(p):
                print(f'{p},{n}\t{c}\t{t[:80]}')
