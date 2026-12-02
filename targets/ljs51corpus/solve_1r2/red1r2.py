"""Red letters of f. 1r, second cut: decorrelation stretch per line, red = stretched pixels near pure red, red pieces
assigned to the sign whose box centre is nearest in x. Writes red_1r/red1r.npz and red1r_sheet.png."""
import json, sys, numpy as np, cv2, collections
sys.path.insert(0, 'C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2')
import redref as R
O = R.O
M = json.load(open(O + 'red_1r/review/master_boxes.json'))
K = json.load(open('C:/Users/dbour/cypher-signrev/targets/ljs51corpus/keys_eye/1r.2.json', encoding='utf8'))
let = {a: b for a, b, *_ in K['reading']['verse_1']['letters']}
img = cv2.imread(O + 'master/0084_0006.tif')
TH = float(sys.argv[1]) if len(sys.argv) > 1 else 70
NEAR = int(sys.argv[2]) if len(sys.argv) > 2 else 14
def dstretch(c, scale=40.0):
    x = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float64)
    for k in range(3): x[..., k] -= cv2.GaussianBlur(x[..., k], (0, 0), 25)
    f = x.reshape(-1, 3); mu = f.mean(0); w, v = np.linalg.eigh(np.cov((f - mu).T))
    y = ((f - mu) @ (v @ np.diag(scale / np.sqrt(w + 1e-6)) @ v.T).T).reshape(x.shape)
    y[..., 0] = np.clip(y[..., 0] + 150, 0, 255); y[..., 1:] = np.clip(y[..., 1:] + 128, 0, 255)
    return cv2.cvtColor(y.astype(np.uint8), cv2.COLOR_LAB2BGR)
X = []; meta = []
for ln in sorted({k.split('.')[0] for k in M}, key=int):
    ids = sorted([k for k in M if k.startswith(ln + '.')], key=lambda s: int(s.split('.')[1]))
    y0 = min(M[k][1] for k in ids) - 100; y1 = max(M[k][3] for k in ids) + 12
    x0 = min(M[k][0] for k in ids) - 220; x1 = max(M[k][2] for k in ids) + 40
    d = dstretch(img[y0:y1, x0:x1]).astype(np.float32)
    red = d[..., 2] - np.maximum(d[..., 0], d[..., 1])
    red = cv2.GaussianBlur(red, (0, 0), 0.8)
    soft = np.clip((red - TH) / 60.0, 0, 1)
    # only the band above the signs
    top = {k: M[k][1] - y0 for k in ids}
    n, lb, st, cen = cv2.connectedComponentsWithStats((soft > 0).astype(np.uint8), 8)
    per = collections.defaultdict(list)
    for c in range(1, n):
        if st[c, 4] < 5: continue
        cx, cy = cen[c]
        k = min(ids, key=lambda s: abs((M[s][0] + M[s][2]) / 2 - x0 - cx))
        b = M[k]
        if cy > b[1] - y0 + 0.35 * (b[3] - b[1]): continue          # below the top third of the sign: not a gloss
        if abs((b[0] + b[2]) / 2 - x0 - cx) > 0.5 * (b[2] - b[0]) + 26: continue
        per[k].append(c)
    for k in ids:
        m = np.zeros_like(soft)
        if per[k]:
            cb = max(per[k], key=lambda c: st[c, 4]); big = st[cb, 4]
            bx0, by0, bw, bh = st[cb, :4]
            for c in per[k]:
                x_, y_, w_, h_ = st[c, :4]
                gap = max(bx0 - (x_ + w_), x_ - (bx0 + bw), by0 - (y_ + h_), y_ - (by0 + bh), 0)
                if st[c, 4] >= 0.25 * big or (gap <= NEAR and st[c, 4] >= 0.03 * big): m[lb == c] = soft[lb == c]
        r = R.norm(m) if per[k] else None
        X.append(r if r is not None else np.zeros((R.S, R.S), np.float32)); meta.append([k, let.get(k)])
X = np.stack(X); np.savez_compressed(O + 'red_1r/red1r.npz', X=X, meta=np.array(meta, dtype=object))
rows = []; ids = [m[0] for m in meta]
for r in range(0, len(ids), 20):
    cells = []
    for j in range(r, min(r + 20, len(ids))):
        c = cv2.resize(255 - (X[j] * 255).astype(np.uint8), (96, 96), interpolation=cv2.INTER_NEAREST)
        c = cv2.copyMakeBorder(c, 22, 2, 2, 2, cv2.BORDER_CONSTANT, value=255)
        cv2.putText(c, ids[j], (2, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, 0, 1); cells.append(c)
    while len(cells) < 20: cells.append(np.full_like(cells[0], 255))
    rows.append(np.hstack(cells))
cv2.imwrite(O + 'red_1r/red1r_sheet.png', np.vstack(rows)); print(len(ids))
