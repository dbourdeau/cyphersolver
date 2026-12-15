"""Write a local page for grouping the 78 signs of 1r.2 (f. 1r) into sign types.

python targets/ljs51corpus/red_1r_group_page.py <review.json> <transcription.tsv>

Writes output/ljs51/red_1r/group/index.html with, for each sign of the review's boxes: the sign on the master
(ink only), the sign with its red gloss above (red strengthened), and the reader's tracing redrawn. The page starts
from the types and glosses of the transcription TSV; a reader moves signs between groups, and each group shows the
letters its members' glosses give, flagged when they disagree. Marks stay in the browser; the export is
ljs51-1r2-groups.json. Serve output/ljs51 (python -m http.server 8790 --bind 127.0.0.1 --directory output/ljs51) and
open /red_1r/group/.
"""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'tools'))
OUTD = Path(r'C:/Users/dbour/cypher/output/ljs51/red_1r')
MASTER = Path(r'C:/Users/dbour/cypher/output/ljs51/master/0084_0006.tif')
IMG = '0084_0006'


def main():
    review = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    tsv = [r for r in csv.DictReader((l for l in open(sys.argv[2], encoding='utf-8') if not l.startswith('#')), delimiter='\t')]
    sys.path.insert(0, str(HERE))
    from red_1r_review_draw import lines_of
    from build_ljs51_detail import register_page
    Image.MAX_IMAGE_PIXELS = None
    m = np.asarray(Image.open(MASTER).convert('RGB'))
    page = cv2.imread(str(ROOT / 'docs/ljs51-book/pages' / f'{IMG}.jpg'), cv2.IMREAD_GRAYSCALE)
    ph, pw = page.shape
    T = register_page(m[..., ::-1].copy(), page, IMG, cv2.SIFT_create(nfeatures=1400), cv2.BFMatcher())
    Ti = cv2.invertAffineTransform(T)
    lab = cv2.cvtColor(m[..., ::-1].copy(), cv2.COLOR_BGR2LAB).astype(np.float32)
    A = lab[..., 1]; pa = np.median(A)
    g = cv2.cvtColor(m, cv2.COLOR_RGB2GRAY).astype(np.float32)
    red = np.clip((A - pa - 2.5) / 8, 0, 1)
    v = 255 - (255 - g) * 0.7
    gl = np.stack([v, v, v], -1)
    gl[..., 0] = gl[..., 0] * (1 - red) + 225 * red; gl[..., 1] *= (1 - red); gl[..., 2] *= (1 - red)
    gl = gl.astype(np.uint8)
    ink = np.clip((g - np.percentile(g, 1)) / (np.median(g) - np.percentile(g, 1)), 0, 1)
    ink = (np.clip(ink * 1.15, 0, 1) * 255).astype(np.uint8)
    L = lines_of(review)
    out = OUTD / 'group'; (out / 'img').mkdir(parents=True, exist_ok=True)
    meta = {r['sign']: r for r in tsv}
    signs = []
    for ln, d in sorted(L.items()):
        strokes = [sk for t in d['traces'] for sk in t['strokes']]
        for i, b in enumerate(d['boxes']):
            sid = f'{ln}.{i + 1}'
            pts = np.float32([(b[0] * pw, b[1] * ph), (b[2] * pw, b[1] * ph), (b[0] * pw, b[3] * ph), (b[2] * pw, b[3] * ph)]) @ Ti[:, :2].T + Ti[:, 2]
            lo, hi = pts.min(0), pts.max(0)
            x0, y0, x1, y1 = int(lo[0]), int(lo[1]), int(hi[0]), int(hi[1])
            # the sign alone
            c = ink[y0 - 4:y1 + 4, x0 - 4:x1 + 4]
            im = Image.fromarray(c); s = 96 / max(im.size); im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
            C = Image.new('L', (100, 100), 255); C.paste(im, ((100 - im.width) // 2, (100 - im.height) // 2)); C.save(out / 'img' / f'{sid}_s.png')
            # with the gloss
            h = y1 - y0
            c = gl[max(0, y0 - max(60, h)):y1 + 4, x0 - 25:x1 + 25].copy()
            cv2.rectangle(c, (25, c.shape[0] - h - 4), (c.shape[1] - 25, c.shape[0] - 4), (150, 150, 150), 1)
            im = Image.fromarray(c); s = 150 / im.height; im = im.resize((max(1, int(im.width * s)), 150), Image.LANCZOS); im.save(out / 'img' / f'{sid}_g.png')
            # tracing
            inside = lambda x, y: b[0] - .004 <= x <= b[2] + .004 and b[1] - .004 <= y <= b[3] + .004
            mine = []
            for sk in strokes:
                q = [(sk[j], sk[j + 1]) for j in range(0, len(sk) - 1, 2)]
                if q and sum(inside(x, y) for x, y in q) > 0.6 * len(q):
                    mine.append(q)
            if mine:
                allp = [p for q in mine for p in q]
                xs = [p[0] * 1800 for p in allp]; ys = [p[1] * 2600 for p in allp]
                ax, bx, ay, by = min(xs), max(xs), min(ys), max(ys); sc = 80 / max(bx - ax, by - ay, 1)
                ox, oy = 10 + (80 - (bx - ax) * sc) / 2, 10 + (80 - (by - ay) * sc) / 2
                C = Image.new('L', (100, 100), 255); D = ImageDraw.Draw(C)
                for q in mine:
                    qq = [(ox + (x * 1800 - ax) * sc, oy + (y * 2600 - ay) * sc) for x, y in q]
                    if len(qq) > 1:
                        D.line(qq, fill=0, width=4, joint='curve')
                C.save(out / 'img' / f'{sid}_t.png')
            r = meta.get(sid, {})
            signs.append({'id': sid, 'line': ln, 'n': i + 1, 'traced': bool(mine), 'type': r.get('type', 'X'),
                          'gloss': r.get('gloss', '?'), 'conf': r.get('conf', ''), 'div': r.get('div_before') == '1', 'note': r.get('note', '')})
    # starting groups: my types; every unique sign (X) starts in a group of its own
    start = {}
    for s in signs:
        start[s['id']] = s['type'] if s['type'] != 'X' else 'x' + s['id']
    names = {}
    if len(sys.argv) > 3:      # a proposal: {group name: [sign ids]}; every other sign starts alone
        prop = json.loads(Path(sys.argv[3]).read_text(encoding='utf-8'))
        start = {s['id']: 'x' + s['id'] for s in signs}
        for i, (name, mem) in enumerate(prop.items()):
            for sid in mem:
                start[sid] = f'p{i}'
            names[f'p{i}'] = name
    stamp = hashlib.sha1(json.dumps([[s['id'] for s in signs], start]).encode()).hexdigest()[:8]
    page = (HERE / 'red_1r_group_template.html').read_text(encoding='utf-8')
    page = page.replace('/*DATA*/null', json.dumps({'stamp': stamp, 'signs': signs, 'start': start, 'names': names}, ensure_ascii=False))
    (out / 'index.html').write_text(page, encoding='utf-8')
    print(out / 'index.html', len(signs), 'signs', sum(s['traced'] for s in signs), 'traced')


if __name__ == '__main__':
    main()
