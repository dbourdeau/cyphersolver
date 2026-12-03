"""Route 2 (2 Dec 2026): reference set of the red letters written over cipher signs on every glossed page of LJS 51.
Writes output/ljs51/red_1r/redref.npz (48-px red masks, letters, page, cipher) and contact sheets. Run from the main checkout."""
import json, os, collections, sys, numpy as np, cv2
O = 'C:/Users/dbour/cypher/output/ljs51/'
occ = json.load(open(O + 'shapes/occ.json', encoding='utf8'))
L = {(o['image'][-4:], o['line'], o['k'] + 1): (o['cipher'], o['letter']) for o in occ}
S = 48
def redmap(c):
    lab = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32)
    a = lab[..., 1] - cv2.medianBlur(lab[..., 1].astype(np.uint8), 51).astype(np.float32) if min(c.shape[:2]) > 60 else lab[..., 1] - np.median(lab[..., 1])
    return a
def norm(m):
    ys, xs = np.nonzero(m > 0)
    if len(ys) < 12: return None
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    g = m[y0:y1, x0:x1]; h, w = g.shape; side = max(h, w)
    pad = np.zeros((side, side), np.float32); pad[(side - h) // 2:(side - h) // 2 + h, (side - w) // 2:(side - w) // 2 + w] = g
    out = np.zeros((S, S), np.float32); out[4:-4, 4:-4] = cv2.resize(pad, (S - 8, S - 8), interpolation=cv2.INTER_AREA)
    return out / max(out.max(), 1e-6)
def mask_for(img, boxes, pad=6):
    x0 = max(min(b[0] for b in boxes) - pad, 0); y0 = max(min(b[1] for b in boxes) - pad, 0)
    x1 = max(b[2] for b in boxes) + pad; y1 = max(b[3] for b in boxes) + pad
    big = img[max(y0 - 60, 0):y1 + 60, max(x0 - 60, 0):x1 + 60]
    a = redmap(big)[(y0 - max(y0 - 60, 0)):(y0 - max(y0 - 60, 0)) + (y1 - y0), (x0 - max(x0 - 60, 0)):(x0 - max(x0 - 60, 0)) + (x1 - x0)]
    t = max(6.0, 0.35 * np.percentile(a, 99.5))
    m = np.clip((a - t) / (t + 1e-6), 0, 1)
    return m
if __name__ == '__main__':
    X = []; meta = []
    for d in sorted(os.listdir(O + 'signs_v3')):
        try: idx = json.load(open(O + 'signs_v3/' + d + '/index.json', encoding='utf8'))
        except Exception: continue
        rs = [r for r in idx if r['kind'] == 'sign' and r.get('red')]
        if not rs: continue
        img = cv2.imread(O + 'master/0084_%s.tif' % d)
        if img is None: print('no master', d); continue
        for r in rs:
            c = L.get((d, r['line'], r['pos']))
            m = norm(mask_for(img, r['red']))
            if m is None: continue
            X.append(m); meta.append([d, r['line'], r['pos'], c[0] if c else None, c[1] if c else None])
    X = np.stack(X); np.savez_compressed(O + 'red_1r/redref.npz', X=X, meta=np.array(meta, dtype=object))
    print(len(X), collections.Counter(m[0] for m in meta).most_common(40))
    for name, letters in [('a', 'طظفقكم'), ('b', 'جحخعغشص'), ('c', 'بتثنيدذ')]:
        rows = []
        for ch in letters:
            ii = [i for i, m in enumerate(meta) if m[4] == ch and m[0] != '0006'][:22]
            row = np.hstack([X[i] for i in ii] + [np.zeros((S, S), np.float32)] * (22 - len(ii)))
            rows.append(row)
        cv2.imwrite(O + 'red_1r/redref_%s.png' % name, 255 - (np.vstack(rows) * 255).astype(np.uint8))
