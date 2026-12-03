"""Shape matching of 1r.2 verse 2 signs against verse 1 signs (letters known), calibrated on verse 1 pairs."""
import json, itertools, sys
import cv2, numpy as np
IM = 'C:/Users/dbour/cypher/output/ljs51/'
OUT = 'C:/Users/dbour/AppData/Local/Temp/sl/'
img = cv2.imread(IM + 'master/0084_0006.tif')
M = json.load(open(IM + 'red_1r/review/master_boxes.json'))
K = json.load(open('targets/ljs51corpus/keys_eye/1r.2.json', encoding='utf-8'))
R = K['reading']
V1 = {r[0]: r[1] for r in R['verse_1']['letters']}
V2 = [r[0] for r in R['verse_2']['letters']]
LAB = {}
for sh in K['shapes']:
    for s in sh['signs']:
        LAB[s] = sh['label']
N = 64


def ink(i, pad=6):
    x0, y0, x1, y1 = M[i]
    X0, Y0 = max(0, x0 - 40), max(0, y0 - 40)
    c = img[Y0:y1 + 40, X0:x1 + 40]
    lab = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float32)
    L, a = lab[..., 0], lab[..., 1]
    bg = cv2.medianBlur(L.astype(np.uint8), 51).astype(np.float32)
    d = bg - L                               # darkness above local background
    red = (a - np.median(a)) > 7
    d[red] = 0
    sub = d[y0 - Y0 - pad:y1 - Y0 + pad, x0 - X0 - pad:x1 - X0 + pad]
    sub = cv2.GaussianBlur(sub, (0, 0), 0.8)
    v = np.clip(sub, 0, None)
    hi = np.percentile(v, 99.5)
    t = max(6.0, 0.33 * hi)                  # relative threshold: faded signs keep their strokes
    m = (v > t).astype(np.uint8)
    n, lb, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] >= 12:
            keep[lb == k] = 1
    return keep


def norm(m):
    ys, xs = np.nonzero(m)
    if len(xs) < 20:
        return np.zeros((N, N), np.uint8), (0, 0)
    c = m[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    h, w = c.shape
    s = 48.0 / max(h, w)
    c = cv2.resize(c * 255, (max(1, int(round(w * s))), max(1, int(round(h * s)))), interpolation=cv2.INTER_AREA)
    c = (c > 90).astype(np.uint8)
    o = np.zeros((N, N), np.uint8)
    y = (N - c.shape[0]) // 2; x = (N - c.shape[1]) // 2
    o[y:y + c.shape[0], x:x + c.shape[1]] = c
    return o, (h, w)


def variants(m):
    out = []
    for ang in (-8, -4, 0, 4, 8):
        for sx in (0.88, 1.0, 1.12):
            for sy in (0.88, 1.0, 1.12):
                A = cv2.getRotationMatrix2D((N / 2, N / 2), ang, 1.0)
                A[0, :2] *= sx; A[1, :2] *= sy
                A[0, 2] += (1 - sx) * N / 2; A[1, 2] += (1 - sy) * N / 2
                out.append((cv2.warpAffine(m * 255, A, (N, N)) > 127).astype(np.uint8))
    return out


def dt(m):
    return cv2.distanceTransform(1 - m, cv2.DIST_L2, 3)


IDS = list(V1) + V2
MASK, SIZE, DT, VAR = {}, {}, {}, {}
for i in IDS:
    MASK[i], SIZE[i] = norm(ink(i))
    DT[i] = dt(MASK[i])
    VAR[i] = variants(MASK[i])


def chamfer(a, b):
    """symmetric mean chamfer distance, best over affine variants of a and small shifts"""
    best = 1e9
    mb = MASK[b]; db = DT[b]; nb = mb.sum()
    if nb == 0 or MASK[a].sum() == 0:
        return 99.0
    for va in VAR[a]:
        na = va.sum()
        if na == 0:
            continue
        da = dt(va)
        for dy in (-3, 0, 3):
            for dx in (-3, 0, 3):
                sb = np.roll(np.roll(mb, dy, 0), dx, 1)
                sdb = np.roll(np.roll(db, dy, 0), dx, 1)
                d = 0.5 * ((sdb * va).sum() / na + (da * sb).sum() / nb)
                if d < best:
                    best = d
    return best


def dist(a, b):
    c = min(chamfer(a, b), chamfer(b, a))
    (h1, w1), (h2, w2) = SIZE[a], SIZE[b]
    if min(h1, w1, h2, w2) == 0:
        return 99.0
    size = abs(np.log(h1 / h2)) + abs(np.log(w1 / w2))      # real size and aspect differ between signs
    return c + 1.5 * size


D = {}
for a, b in itertools.combinations(IDS, 2):
    D[a, b] = D[b, a] = dist(a, b)
json.dump({f'{a}|{b}': round(v, 3) for (a, b), v in D.items()}, open(OUT + 'match_d.json', 'w'))
v1 = list(V1)
pos = [D[a, b] for a, b in itertools.combinations(v1, 2) if V1[a] == V1[b]]
neg = [D[a, b] for a, b in itertools.combinations(v1, 2) if V1[a] != V1[b]]
pos, neg = np.array(pos), np.array(neg)
auc = (pos[:, None] < neg[None, :]).mean()
print('verse 1 calibration: same-letter pairs %d (median %.2f), different-letter pairs %d (median %.2f), AUC %.3f' % (len(pos), np.median(pos), len(neg), np.median(neg), auc))
for q in (1, 5, 10):
    print('  different-letter %d%% quantile: %.2f ; share of same-letter pairs below it: %.0f%%' % (q, np.percentile(neg, q), 100 * (pos < np.percentile(neg, q)).mean()))
T1 = float(np.percentile(neg, 1)); T5 = float(np.percentile(neg, 5))
# leave-one-out nearest neighbour on verse 1, for letters that occur twice or more
cnt = {}
for a in v1:
    cnt[V1[a]] = cnt.get(V1[a], 0) + 1
ok = tot = 0
for a in v1:
    if cnt[V1[a]] < 2:
        continue
    nn = min((b for b in v1 if b != a), key=lambda b: D[a, b])
    tot += 1; ok += V1[nn] == V1[a]
print('verse 1 leave-one-out nearest neighbour: %d of %d correct' % (ok, tot))
print('thresholds: strong match < %.2f (1%% of different-letter pairs), possible < %.2f (5%%)' % (T1, T5))
print()
rows = []
for s in V2:
    near = sorted(v1, key=lambda b: D[s, b])[:4]
    # best distance per letter
    per = {}
    for b in v1:
        per[V1[b]] = min(per.get(V1[b], 99), D[s, b])
    top = sorted(per.items(), key=lambda t: t[1])[:3]
    d0 = top[0][1]
    verdict = 'MATCH' if d0 < T1 else ('possible' if d0 < T5 else 'no match')
    rows.append((s, LAB.get(s), verdict, top, near))
    print('%-5s %-4s %-9s %s   nearest: %s' % (s, LAB.get(s), verdict, '  '.join('%s %.2f' % t for t in top), ' '.join('%s(%s %.2f)' % (b, V1[b], D[s, b]) for b in near[:3])))
print()
print('verse 2 signs against each other (pairs below the strong threshold):')
for a, b in itertools.combinations(V2, 2):
    if D[a, b] < T1:
        print('  %s ~ %s  %.2f   labels %s %s' % (a, b, D[a, b], LAB.get(a), LAB.get(b)))
# sheet
S = 3
def tile(i, txt):
    x0, y0, x1, y1 = M[i]
    c = img[y0 - 8:y1 + 8, x0 - 8:x1 + 8]
    c = cv2.resize(c, (96, 96), interpolation=cv2.INTER_AREA)
    m = cv2.cvtColor(cv2.resize((1 - MASK[i]) * 255, (96, 96), interpolation=cv2.INTER_NEAREST), cv2.COLOR_GRAY2BGR)
    t = np.vstack([c, m, np.full((22, 96, 3), 255, np.uint8)])
    cv2.putText(t, txt, (2, 208), cv2.FONT_HERSHEY_SIMPLEX, 0.42, (0, 0, 0), 1)
    return t
sheet = []
for s, lab, verdict, top, near in rows:
    col = (0, 140, 0) if verdict == 'MATCH' else ((0, 140, 220) if verdict == 'possible' else (0, 0, 200))
    r = [tile(s, s)]
    bar = np.full((214, 10, 3), 255, np.uint8); bar[:, 2:8] = col
    r.append(bar)
    for b in near:
        r.append(tile(b, '%s %.2f' % (b, D[s, b])))
    sheet.append(np.hstack(r))
h = (len(sheet) + 2) // 3
cols = [np.vstack(sheet[k:k + h] + [np.full((214, sheet[0].shape[1], 3), 255, np.uint8)] * (h - len(sheet[k:k + h]))) for k in range(0, len(sheet), h)]
cv2.imwrite(OUT + 'match_sheet.jpg', np.hstack([np.hstack([c, np.full((c.shape[0], 16, 3), 255, np.uint8)]) for c in cols]), [cv2.IMWRITE_JPEG_QUALITY, 90])
json.dump({'T1': T1, 'T5': T5, 'auc': float(auc), 'rows': [(s, lab, v, top, near) for s, lab, v, top, near in rows]}, open(OUT + 'match_rows.json', 'w', encoding='utf-8'), ensure_ascii=False)
