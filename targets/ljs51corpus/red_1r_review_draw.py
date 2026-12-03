"""Draw a sign-review export's boxes, lassos and tracings for f. 1r on the viewer-frame page image.

python targets/ljs51corpus/red_1r_review_draw.py <review.json> <out.png>

Each cipher line of f. 1r is drawn as edited in the review (lines not in the export: the red-gloss re-cut of
red_recut_1r.py, in orange, since the review page started from it), boxes numbered from the right, lassos in green,
tracings in blue, red glosses left as they are.
"""
import json, sys
from pathlib import Path
import numpy as np
import cv2

ROOT = Path(__file__).resolve().parents[2]
IMG = '0084_0006'


def lines_of(review):
    signs = json.loads((ROOT / 'docs/ljs51-book/signs.json').read_text())[IMG]
    cipher = {r[0]: r for r in signs if r[1] == 'cipher'}
    edited = {b['line']: b for b in review['boxes'] if b['image'] == IMG}
    rc = json.loads(Path(r'C:/Users/dbour/cypher/output/ljs51/red_1r/recut.json').read_text(encoding='utf-8'))
    recut = {}
    for row in rc['rows']:
        bx = [x for x in row['signs'] if x.get('box')]
        my = sorted((x['box'][1] + x['box'][3]) / 2 for x in bx)[len(bx) // 2]
        ln = min(cipher.values(), key=lambda r: abs((r[2][1] + r[2][3]) / 2 - my))[0]
        recut[ln] = [x['box'] for x in sorted(bx, key=lambda x: -(x['box'][0] + x['box'][2]))]
    out = {}
    for ln, r in cipher.items():
        if ln in edited:
            e = edited[ln]
            out[ln] = {'source': 'review', 'boxes': e['boxes'], 'lassos': e.get('lassos') or [None] * len(e['boxes']), 'line_box': r[2]}
        else:
            out[ln] = {'source': 'recut', 'boxes': recut.get(ln, []), 'lassos': [None] * len(recut.get(ln, [])), 'line_box': r[2]}
        out[ln]['traces'] = [t for t in review['traces'] if t['image'] == IMG and t['line'] == ln]
    return out


def main():
    review = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    im = cv2.imread(str(ROOT / 'docs/ljs51-book/detail' / f'{IMG}.jpg'))
    H, W = im.shape[:2]
    L = lines_of(review)
    strips = []
    for ln, d in sorted(L.items()):
        x0, y0, x1, y1 = d['line_box']
        allb = d['boxes'] + [d['line_box']]
        ry0 = int(max(0, min(b[1] for b in allb) * H - 40)); ry1 = int(min(H, max(b[3] for b in allb) * H + 10))
        rx0 = int(max(0, min(b[0] for b in allb) * W - 15)); rx1 = int(min(W, max(b[2] for b in allb) * W + 15))
        s = im[ry0:ry1, rx0:rx1].copy()
        P = lambda x, y: (int(x * W) - rx0, int(y * H) - ry0)
        for i, (b, p) in enumerate(zip(d['boxes'], d['lassos'])):
            col = (0, 140, 255) if d['source'] == 'recut' else (200, 60, 0)
            if p:
                pts = np.array([P(p[j], p[j + 1]) for j in range(0, len(p) - 1, 2)], np.int32)
                cv2.polylines(s, [pts], True, (0, 150, 0), 2)
            else:
                cv2.rectangle(s, P(b[0], b[1]), P(b[2], b[3]), col, 2)
            cv2.putText(s, str(i + 1), P(b[0], b[3] + 0.012), cv2.FONT_HERSHEY_SIMPLEX, .5, (0, 0, 0), 2)
        for t in d['traces']:
            for sk in t['strokes']:
                pts = np.array([P(sk[j], sk[j + 1]) for j in range(0, len(sk) - 1, 2)], np.int32)
                cv2.polylines(s, [pts], False, (255, 120, 0), 2)
        cv2.putText(s, f'line {ln} ({d["source"]})', (4, 16), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 0, 160), 2)
        strips.append(s)
    w = max(s.shape[1] for s in strips)
    sheet = np.vstack([cv2.copyMakeBorder(s, 0, 6, 0, w - s.shape[1], cv2.BORDER_CONSTANT, value=(255, 255, 255)) for s in strips])
    cv2.imwrite(sys.argv[2], sheet)
    print(sys.argv[2], {ln: (d['source'], len(d['boxes']), len(d['traces'])) for ln, d in L.items()})


if __name__ == '__main__':
    main()
