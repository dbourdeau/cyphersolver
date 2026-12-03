"""One tile per sign of f. 1r (cipher 1r.2) with its red gloss above it, from a sign-review export.

python targets/ljs51corpus/red_1r_tiles.py <review.json> <outdir>

Boxes per line as in red_1r_review_draw.lines_of (the review's edits, else the red-gloss re-cut). Each tile: the box
widened upward to take in the gloss zone (0.9 of the box height), red ink strengthened, the reader's tracing drawn
in blue, labelled <line>.<n> (n from the right). One sheet per line, right to left as on the page.
"""
import json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).resolve().parent))
from red_1r_review_draw import lines_of, ROOT, IMG


def main():
    review = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
    im = cv2.imread(str(ROOT / 'docs/ljs51-book/detail' / f'{IMG}.jpg'))
    H, W = im.shape[:2]
    lab = cv2.cvtColor(im, cv2.COLOR_BGR2LAB).astype(np.float32)
    A = lab[..., 1]; pa = np.median(A)
    red = np.clip((A - pa - 3) / 9, 0, 1)
    g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    g = 255 - (255 - g) * 0.75
    vis = np.stack([g, g, g], -1)
    vis[..., 2] = vis[..., 2] * (1 - red) + 235 * red
    vis[..., 1] *= (1 - red); vis[..., 0] *= (1 - red)
    vis = vis.astype(np.uint8)
    L = lines_of(review)
    for ln, d in sorted(L.items()):
        tiles = []
        for i, b in enumerate(d['boxes']):
            x0, y0, x1, y1 = int(b[0] * W), int(b[1] * H), int(b[2] * W), int(b[3] * H)
            gy = int(max(28, (y1 - y0) * 0.9))
            X0, Y0, X1, Y1 = max(0, x0 - 6), max(0, y0 - gy), min(W, x1 + 6), min(H, y1 + 4)
            t = vis[Y0:Y1, X0:X1].copy()
            for tr in d['traces']:
                for sk in tr['strokes']:
                    pts = np.array([(int(sk[j] * W) - X0, int(sk[j + 1] * H) - Y0) for j in range(0, len(sk) - 1, 2)], np.int32)
                    cv2.polylines(t, [pts], False, (255, 140, 30), 1)
            cv2.rectangle(t, (x0 - X0, y0 - Y0), (x1 - X0, y1 - Y0), (120, 120, 120), 1)
            T = Image.fromarray(t[..., ::-1]); s = 190 / T.height
            T = T.resize((max(40, int(T.width * s)), 190), Image.LANCZOS)
            C = Image.new('RGB', (max(T.width, 54), 208), 'white'); C.paste(T, (0, 0))
            ImageDraw.Draw(C).text((2, 194), f'{ln}.{i + 1}', fill=(0, 0, 180))
            tiles.append(C)
        rows, cur, w = [], [], 0
        for t in tiles:
            if w + t.width > 1250 and cur:
                rows.append(cur); cur, w = [], 0
            cur.append(t); w += t.width + 4
        rows.append(cur)
        Wd = max(sum(t.width + 4 for t in r) for r in rows)
        sheet = Image.new('RGB', (Wd, 212 * len(rows)), 'white')
        for ri, r in enumerate(rows):
            x = Wd
            for t in r:
                x -= t.width + 4; sheet.paste(t, (x, ri * 212))
        sheet.save(out / f'line{ln}.png')
    print(out)


if __name__ == '__main__':
    main()
