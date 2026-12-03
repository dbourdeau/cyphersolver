"""Red letters of f. 1r cut the same way as redref.py (window above each reviewed sign box). Writes red_1r/red1r.npz and a sheet."""
import json, sys, numpy as np, cv2
sys.path.insert(0, 'C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2')
import redref as R
O = R.O
M = json.load(open(O + 'red_1r/review/master_boxes.json'))
K = json.load(open('C:/Users/dbour/cypher-signrev/targets/ljs51corpus/keys_eye/1r.2.json', encoding='utf8'))
let = {a: b for a, b, *_ in K['reading']['verse_1']['letters']}
img = cv2.imread(O + 'master/0084_0006.tif')
UP = int(sys.argv[1]) if len(sys.argv) > 1 else 78
def mask(i):
    b = M[i]; x0, x1 = b[0] - 16, b[2] + 16; y0, y1 = b[1] - UP, b[1] + 2
    big = img[y0 - 60:y1 + 60, x0 - 60:x1 + 60]
    lab = cv2.cvtColor(big, cv2.COLOR_BGR2LAB).astype(np.float32)
    # red = a* high and not dark ink: remove the black signs by lightness
    a = lab[..., 1] - cv2.GaussianBlur(lab[..., 1], (0, 0), 25)
    a[lab[..., 0] < 0.72 * np.median(lab[..., 0])] = 0
    a = cv2.GaussianBlur(a, (0, 0), 1.0)[60:-60, 60:-60]
    t = max(2.0, 0.45 * np.percentile(a, 99.7))
    m = np.clip((a - t) / (t + 1e-6), 0, 1)
    # keep the components that matter: drop specks under 4% of the largest
    n, lb, st, _ = cv2.connectedComponentsWithStats((m > 0).astype(np.uint8), 8)
    if n > 1:
        big_a = st[1:, 4].max()
        for k in range(1, n):
            if st[k, 4] < 0.04 * big_a: m[lb == k] = 0
    return m
ids = sorted(M, key=lambda s: tuple(map(int, s.split('.'))))
X = []; meta = []
for i in ids:
    m = R.norm(mask(i))
    if m is None: m = np.zeros((R.S, R.S), np.float32)
    X.append(m); meta.append([i, let.get(i)])
X = np.stack(X); np.savez_compressed(O + 'red_1r/red1r.npz', X=X, meta=np.array(meta, dtype=object))
rows = []
for r in range(0, len(ids), 20):
    cells = []
    for j in range(r, min(r + 20, len(ids))):
        c = cv2.resize(255 - (X[j] * 255).astype(np.uint8), (96, 96), interpolation=cv2.INTER_NEAREST)
        c = cv2.copyMakeBorder(c, 22, 2, 2, 2, cv2.BORDER_CONSTANT, value=255)
        cv2.putText(c, ids[j], (2, 16), cv2.FONT_HERSHEY_SIMPLEX, 0.5, 0, 1); cells.append(c)
    while len(cells) < 20: cells.append(np.full_like(cells[0], 255))
    rows.append(np.hstack(cells))
cv2.imwrite(O + 'red_1r/red1r_sheet.png', np.vstack(rows)); print(len(ids))
