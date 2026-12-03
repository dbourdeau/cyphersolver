"""Collect every catalogued sign occurrence of Penn LJS 51 as a normalised image.

python targets/ljs51corpus/shapes/crop.py [--jobs 12]

Reads docs/ljs51-signs/catalogue.json (cipher -> label -> [image, line, k, letter, how]) and the segmenter's 64-px
crops in output/ljs51/signs_v3/<nnnn>/ (index.json: line, pos = k + 1), the crops the site's glyph sprites are made from
(git-ignored, main checkout; set LJS51_SIGNS to point elsewhere). Writes output/ljs51/shapes/occ/<image>_<line>_<k>.png
(ink white on black, 64 x 64, aspect kept, ink box centred, specks under 2% of the largest piece dropped) and
output/ljs51/shapes/occ.json.
"""
import json, os, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[3]
DOCS = ROOT / 'docs'
SEG = Path(os.environ.get('LJS51_SIGNS', r'C:/Users/dbour/cypher/output/ljs51/signs_v3'))
OUT = Path(os.environ.get('LJS51_SHAPES', r'C:/Users/dbour/cypher/output/ljs51/shapes'))
S = 64


def occurrences():
    cat = json.loads((DOCS / 'ljs51-signs/catalogue.json').read_text(encoding='utf-8'))
    occ = []
    for c, labs in cat['chains'].items():
        for lab, inst in labs.items():
            for img, line, k, let, how in inst:
                occ.append({'cipher': c, 'label': lab, 'image': img, 'line': line, 'k': k, 'letter': let, 'how': how})
    return occ


def norm(a):
    """a: ink depth 0..1 of a 64-px segmenter crop -> recentred 64-px image (ink white on black) and the ink box size"""
    from scipy import ndimage
    m = a > 0.3
    if m.sum() < 6:
        return None
    lab, n = ndimage.label(m)
    sizes = ndimage.sum(m, lab, range(1, n + 1))
    keep = np.isin(lab, [i + 1 for i in range(n) if sizes[i] >= max(4, 0.02 * sizes.max())])
    ys, xs = np.nonzero(keep)
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    g = np.where(keep, a, 0)[y0:y1, x0:x1]
    hh, ww = g.shape
    side = max(hh, ww)
    pad = np.zeros((side, side), np.float32)
    pad[(side - hh) // 2:(side - hh) // 2 + hh, (side - ww) // 2:(side - ww) // 2 + ww] = g
    im = Image.fromarray((np.clip(pad, 0, 1) * 255).astype(np.uint8)).resize((S - 8, S - 8), Image.LANCZOS)
    out = Image.new('L', (S, S), 0)
    out.paste(im, (4, 4))
    return out, (hh, ww)


def do_image(args):
    img, items = args
    d = SEG / img[-4:]
    try:
        idx = json.loads((d / 'index.json').read_text(encoding='utf-8'))
    except FileNotFoundError:
        return [(i, None) for i, _ in items]
    files = {(r['line'], r['pos']): r['file'] for r in idx if r['kind'] == 'sign'}
    res = []
    for i, (line, k) in items:
        fn = files.get((line, k + 1))
        if not fn:
            res.append((i, None)); continue
        a = 1 - np.asarray(Image.open(d / fn).convert('L'), np.float32) / 255
        r = norm(a)
        if r is None:
            res.append((i, None)); continue
        im, (hh, ww) = r
        name = f'{img}_{line}_{k}.png'
        im.save(OUT / 'occ' / name)
        res.append((i, {'file': name, 'h': int(hh), 'w': int(ww)}))
    return res


def main():
    jobs = int(sys.argv[sys.argv.index('--jobs') + 1]) if '--jobs' in sys.argv else 12
    (OUT / 'occ').mkdir(parents=True, exist_ok=True)
    occ = occurrences()
    by = {}
    for i, o in enumerate(occ):
        by.setdefault(o['image'], []).append((i, (o['line'], o['k'])))
    miss = 0
    with ProcessPoolExecutor(jobs) as ex:
        for res in ex.map(do_image, list(by.items())):
            for i, r in res:
                if r is None:
                    miss += 1; occ[i]['file'] = None
                else:
                    occ[i].update(r)
    (OUT / 'occ.json').write_text(json.dumps(occ, ensure_ascii=False), encoding='utf-8')
    print(f'{len(occ)} occurrences, {len(occ) - miss} collected, {miss} missing')


if __name__ == '__main__':
    main()
