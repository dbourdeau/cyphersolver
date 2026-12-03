"""Re-cut the cipher sign boxes of f. 1r (0084_0006, cipher 1r.2) from its red letter glosses.

python targets/ljs51corpus/red_recut_1r.py

On f. 1r a reader wrote the plaintext letter in red above most of the black cipher signs; the segmenter's boxes on
this page are misplaced (many sit on the red letters or on bare paper). The signs are cut again here, on the OPenn
master (output/ljs51/master/0084_0006.tif):
  1. red ink: Lab a* above the paper's; the glosses are the red pieces of output/ljs51/red_1r/red_glosses.json
     (found by colour, one record per piece) joined with their dots;
  2. each of the six cipher rows is the band between its glosses and the next row's glosses;
  3. black ink in the band (dark, not red), its connected pieces grouped into signs by horizontal overlap (a dot
     group above or beside a stroke joins it);
  4. each gloss is paired with the sign under it (largest horizontal overlap).
Writes output/ljs51/red_1r/recut.json: rows of signs right to left, each with its box on the master and as a
fraction of the viewer frame (signs.json / docs/ljs51-book/detail), the gloss number(s) above it, and a sheet
recut_signs.png with every sign numbered r<row>.<n>.
"""
import json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'tools'))
OUTD = Path(r'C:/Users/dbour/cypher/output/ljs51/red_1r')
MASTER = Path(r'C:/Users/dbour/cypher/output/ljs51/master/0084_0006.tif')
IMG = '0084_0006'
# gloss pieces that are one letter (a letter and its dot, or a letter in two strokes)
JOIN = [(3, 4), (23, 24), (36, 37), (39, 40), (44, 45), (48, 49), (59, 60), (69, 70)]


def main():
    Image.MAX_IMAGE_PIXELS = None
    m = np.asarray(Image.open(MASTER).convert('RGB'))
    H, W = m.shape[:2]
    lab = cv2.cvtColor(m[..., ::-1].copy(), cv2.COLOR_BGR2LAB).astype(np.float32)
    L, A = lab[..., 0], lab[..., 1]
    pa, pl = np.median(A), np.median(L)
    red = ((A > pa + 6) & (L < pl - 3)).astype(np.uint8)
    black = ((L < pl - 45) & (A < pa + 6)).astype(np.uint8)
    black[cv2.dilate(red, np.ones((5, 5), np.uint8)) > 0] = 0
    black = cv2.morphologyEx(black, cv2.MORPH_OPEN, np.ones((2, 2), np.uint8))
    G = {g['g']: g for g in json.loads((OUTD / 'red_glosses.json').read_text(encoding='utf-8'))}
    joined = {}
    for a, b in JOIN:
        joined[b] = a
    gl = {}
    for n, g in G.items():
        k = joined.get(n, n)
        r = g['red_box']
        if k in gl:
            q = gl[k]['box']; gl[k]['box'] = [min(q[0], r[0]), min(q[1], r[1]), max(q[2], r[2]), max(q[3], r[3])]; gl[k]['parts'].append(n)
        else:
            gl[k] = {'g': k, 'row': g['row'], 'box': list(r), 'parts': [n]}
    rows = sorted({g['row'] for g in gl.values()})
    top = {r: np.median([g['box'][1] for g in gl.values() if g['row'] == r]) for r in rows}
    bot = {r: np.median([g['box'][3] for g in gl.values() if g['row'] == r]) for r in rows}
    out = []
    for r in rows:
        y0 = int(bot[r] - 8)
        y1 = int(top[r + 1] + 18) if r + 1 in top else int(bot[r] + 150)
        x0, x1 = 540, 2090
        n, lab_b, stt, _ = cv2.connectedComponentsWithStats(black[y0:y1, x0:x1])
        comps = [[int(s[0]) + x0, int(s[1]) + y0, int(s[0] + s[2]) + x0, int(s[1] + s[3]) + y0, int(s[4])] for s in stt[1:] if s[4] >= 15]
        # a piece mostly outside the band (a descender of the row above, a gloss row's neighbour) is cut away
        comps = [c for c in comps if (min(c[3], y1) - max(c[1], y0)) > 0.5 * (c[3] - c[1]) or c[4] > 400]
        comps.sort(key=lambda c: -c[4])
        signs = []
        for c in comps:
            for s in signs:
                ov = min(c[2], s[2]) - max(c[0], s[0])
                if ov > 0.35 * min(c[2] - c[0], s[2] - s[0]) or (c[4] < 120 and ov > -6):
                    s[:] = [min(s[0], c[0]), min(s[1], c[1]), max(s[2], c[2]), max(s[3], c[3]), s[4] + c[4]]; break
            else:
                signs.append(c[:])
        signs = [s for s in signs if s[4] >= 150 and (s[3] - s[1]) >= 18]
        signs.sort(key=lambda s: -(s[0] + s[2]))
        recs = [{'id': f'r{r}.{i + 1}', 'row': r, 'box_master': s[:4], 'ink': s[4], 'glosses': []} for i, s in enumerate(signs)]
        for g in [g for g in gl.values() if g['row'] == r]:
            b = g['box']; cx = (b[0] + b[2]) / 2
            best = max([x for x in recs if x['box_master']], key=lambda s: (min(b[2] + 15, s['box_master'][2]) - max(b[0] - 15, s['box_master'][0])) - 0.02 * abs(s['box_master'][1] - b[3]), default=None)
            if best and min(b[2] + 15, best['box_master'][2]) - max(b[0] - 15, best['box_master'][0]) > 0:
                best['glosses'].append(g['g'])
            else:
                recs.append({'id': f'r{r}.g{g["g"]}', 'row': r, 'box_master': None, 'glosses': [g['g']], 'note': 'gloss with no sign found under it'})
        out.append({'row': r, 'band': [y0, y1], 'signs': recs})
        print('row', r, 'signs', len(signs), 'glossed', sum(1 for s in recs if s['glosses'] and s['box_master']), 'glosses', sum(1 for g in gl.values() if g['row'] == r))
    # master -> viewer frame
    from build_ljs51_detail import register_page
    page = cv2.imread(str(ROOT / 'docs/ljs51-book/pages' / f'{IMG}.jpg'), cv2.IMREAD_GRAYSCALE)
    T = register_page(m[..., ::-1].copy(), page, IMG, cv2.SIFT_create(nfeatures=1400), cv2.BFMatcher())
    ph, pw = page.shape
    for row in out:
        for s in row['signs']:
            if not s['box_master']:
                continue
            x0, y0, x1, y1 = s['box_master']
            pts = np.float32([(x0, y0), (x1, y0), (x0, y1), (x1, y1)]) @ T[:, :2].T + T[:, 2]
            lo, hi = pts.min(0), pts.max(0)
            s['box'] = [round(lo[0] / pw, 4), round(lo[1] / ph, 4), round(hi[0] / pw, 4), round(hi[1] / ph, 4)]
    (OUTD / 'recut.json').write_text(json.dumps({'image': IMG, 'glosses': gl, 'rows': out}, indent=1), encoding='utf-8')
    # sheet: each row's band with numbered boxes, red glosses kept
    strips = []
    for row in out:
        y0, y1 = row['band'][0] - 70, row['band'][1] + 5
        s = m[y0:y1, 540:2090][..., ::-1].copy()
        for sg in row['signs']:
            if not sg['box_master']:
                continue
            a, b, c, d = sg['box_master']
            col = (0, 150, 0) if sg['glosses'] else (200, 110, 0)
            cv2.rectangle(s, (a - 540, b - y0), (c - 540, d - y0), col, 2)
            cv2.putText(s, sg['id'].split('.')[1], (a - 540, d - y0 + 16), cv2.FONT_HERSHEY_SIMPLEX, .55, col, 2)
        cv2.putText(s, f'row {row["row"]}', (6, 22), cv2.FONT_HERSHEY_SIMPLEX, .7, (0, 0, 0), 2)
        strips.append(s)
    w = max(s.shape[1] for s in strips)
    sheet = np.vstack([cv2.copyMakeBorder(s, 0, 8, 0, w - s.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255)) for s in strips])
    cv2.imwrite(str(OUTD / 'recut_signs.png'), cv2.resize(sheet, None, fx=0.8, fy=0.8, interpolation=cv2.INTER_AREA))
    print(OUTD / 'recut_signs.png')


if __name__ == '__main__':
    main()
