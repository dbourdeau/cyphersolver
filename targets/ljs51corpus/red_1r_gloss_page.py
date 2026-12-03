"""Write a local page for checking the red gloss of every sign of 1r.2 (f. 1r), one sign at a time.

python targets/ljs51corpus/red_1r_gloss_page.py <review.json> <transcription.tsv>

For each sign (boxes of the review export, mapped onto the OPenn master) it writes three pictures in
output/ljs51/red_1r/gloss/img/: <id>_ctx.png the stretch of the line around the sign, box drawn, so the reader can see
which sign a red letter sits over; <id>_c.png the sign and the space above it in colour, contrast raised; <id>_r.png
the red ink alone, dark on white. The page (gloss/index.html) shows them large with the transcription's reading,
and the reader confirms it or picks the letter on a keypad (or types it). Saved in the browser; exported as
ljs51-1r2-glosses.json. Serve output/ljs51 on 127.0.0.1:8790 and open /red_1r/gloss/.
"""
import csv, hashlib, json, sys
from pathlib import Path
import numpy as np
import cv2
from PIL import Image

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT / 'tools')); sys.path.insert(0, str(HERE))
OUTD = Path(r'C:/Users/dbour/cypher/output/ljs51/red_1r')
MASTER = Path(r'C:/Users/dbour/cypher/output/ljs51/master/0084_0006.tif')
IMG = '0084_0006'


def main():
    from red_1r_review_draw import lines_of
    from build_ljs51_detail import register_page
    review = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    tsv = {r['sign']: r for r in csv.DictReader((l for l in open(sys.argv[2], encoding='utf-8') if not l.startswith('#')), delimiter='\t')}
    Image.MAX_IMAGE_PIXELS = None
    m = np.asarray(Image.open(MASTER).convert('RGB'))
    page = cv2.imread(str(ROOT / 'docs/ljs51-book/pages' / f'{IMG}.jpg'), cv2.IMREAD_GRAYSCALE)
    ph, pw = page.shape
    T = register_page(m[..., ::-1].copy(), page, IMG, cv2.SIFT_create(nfeatures=1400), cv2.BFMatcher())
    Ti = cv2.invertAffineTransform(T)
    lab = cv2.cvtColor(m[..., ::-1].copy(), cv2.COLOR_BGR2LAB).astype(np.float32)
    A = lab[..., 1]; pa = np.median(A)
    # colour, contrast raised
    f = m.astype(np.float32); lo, hi = np.percentile(f, [1, 99.6]); col = (np.clip((f - lo) / (hi - lo), 0, 1) ** 1.25 * 255).astype(np.uint8)
    # red alone: a* above the paper, dark on white
    red = np.clip((A - pa - 2) / 10, 0, 1)
    redimg = (255 - red * 255).astype(np.uint8)
    out = OUTD / 'gloss'; (out / 'img').mkdir(parents=True, exist_ok=True)
    L = lines_of(review)
    signs = []
    for ln, d in sorted(L.items()):
        mb = []
        for b in d['boxes']:
            pts = np.float32([(b[0] * pw, b[1] * ph), (b[2] * pw, b[1] * ph), (b[0] * pw, b[3] * ph), (b[2] * pw, b[3] * ph)]) @ Ti[:, :2].T + Ti[:, 2]
            lo_, hi_ = pts.min(0), pts.max(0); mb.append([int(lo_[0]), int(lo_[1]), int(hi_[0]), int(hi_[1])])
        for i, (x0, y0, x1, y1) in enumerate(mb):
            sid = f'{ln}.{i + 1}'
            h = y1 - y0; gy = max(70, int(h * 1.1))
            X0, X1, Y0, Y1 = max(0, x0 - 30), x1 + 30, max(0, y0 - gy), y1 + 8
            c = col[Y0:Y1, X0:X1].copy()
            cv2.rectangle(c, (x0 - X0, y0 - Y0), (x1 - X0, y1 - Y0), (60, 140, 255), 2)
            im = Image.fromarray(c); s = 420 / im.height; im.resize((int(im.width * s), 420), Image.LANCZOS).save(out / 'img' / f'{sid}_c.png')
            r = redimg[Y0:Y1, X0:X1].copy()
            r = cv2.cvtColor(r, cv2.COLOR_GRAY2RGB)
            cv2.rectangle(r, (x0 - X0, y0 - Y0), (x1 - X0, y1 - Y0), (170, 170, 170), 1)
            im = Image.fromarray(r); s = 420 / im.height; im.resize((int(im.width * s), 420), Image.LANCZOS).save(out / 'img' / f'{sid}_r.png')
            # context: the neighbours on each side
            cx0 = max(0, x0 - 260); cx1 = x1 + 260
            c = col[Y0 - 10:Y1 + 10, cx0:cx1].copy()
            cv2.rectangle(c, (x0 - cx0, y0 - Y0 + 10), (x1 - cx0, y1 - Y0 + 10), (40, 120, 255), 3)
            for j, (a0, b0, a1, b1) in enumerate(mb):
                if j != i and a1 > cx0 and a0 < cx1:
                    cv2.rectangle(c, (a0 - cx0, b0 - Y0 + 10), (a1 - cx0, b1 - Y0 + 10), (150, 150, 150), 1)
            im = Image.fromarray(c); s = 200 / im.height; im.resize((int(im.width * s), 200), Image.LANCZOS).save(out / 'img' / f'{sid}_ctx.png')
            r = tsv.get(sid, {})
            signs.append({'id': sid, 'gloss': r.get('gloss', '?'), 'conf': r.get('conf', ''), 'type': r.get('type', 'X')})
    stamp = hashlib.sha1(json.dumps(signs, ensure_ascii=False).encode()).hexdigest()[:8]
    page = (HERE / 'red_1r_gloss_template.html').read_text(encoding='utf-8')
    (out / 'index.html').write_text(page.replace('/*DATA*/null', json.dumps({'stamp': stamp, 'signs': signs}, ensure_ascii=False)), encoding='utf-8')
    print(out / 'index.html', len(signs))


if __name__ == '__main__':
    main()
