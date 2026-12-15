"""Sign 4.12: the red letter above it cut by hand (window in master pixels), alone and with its neighbours, and given to
the red-hand classifier (5 seeds, 5 thresholds). Run from the main checkout."""
import sys, json, numpy as np, cv2
sys.path.insert(0, 'C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2')
import redcnn as C, redref as R
img = cv2.imread(C.O + 'master/0084_0006.tif')
B = json.load(open(C.O + 'red_1r/review/master_boxes.json'))
def dstretch(c, scale=40.0):
    x = cv2.cvtColor(c, cv2.COLOR_BGR2LAB).astype(np.float64)
    for k in range(3): x[..., k] -= cv2.GaussianBlur(x[..., k], (0, 0), 25)
    f = x.reshape(-1, 3); mu = f.mean(0); w, v = np.linalg.eigh(np.cov((f - mu).T))
    y = ((f - mu) @ (v @ np.diag(scale / np.sqrt(w + 1e-6)) @ v.T).T).reshape(x.shape)
    y[..., 0] = np.clip(y[..., 0] + 150, 0, 255); y[..., 1:] = np.clip(y[..., 1:] + 128, 0, 255)
    return cv2.cvtColor(y.astype(np.uint8), cv2.COLOR_LAB2BGR)
X0, Y0, X1, Y1 = 600, 700, 2100, 1400
d = dstretch(img[Y0:Y1, X0:X1]).astype(np.float32)
red = cv2.GaussianBlur(d[..., 2] - np.maximum(d[..., 0], d[..., 1]), (0, 0), 0.8)
WIN2 = {'4.12 diagonal alone': (833, 924, 874, 964), '4.12 diagonal + tick at its left': (815, 924, 874, 964),
        '4.13 left blob + marks above': (775, 908, 812, 966), '4.13 left blob + marks + tick': (775, 908, 829, 966),
        '4.12 and 4.13 together': (775, 908, 874, 966),
        '4.5 (control, k)': (B['4.5'][0]-10, B['4.5'][1]-70, B['4.5'][2]+10, B['4.5'][1]+5),
        '2.13 (control, m)': (B['2.13'][0]-10, B['2.13'][1]-70, B['2.13'][2]+10, B['2.13'][1]+5),
        '4.1 (control, t)': (B['4.1'][0]-10, B['4.1'][1]-70, B['4.1'][2]+10, B['4.1'][1]+5),
        '3.10 (control, f)': (B['3.10'][0]-10, B['3.10'][1]-70, B['3.10'][2]+10, B['3.10'][1]+5)}
WIN = WIN2
nets = [C.train(C.X, C.y, 60, s) for s in range(5)]
tiles = []
for name, (a, b, c, e) in WIN.items():
    Ps = []
    for TH in (50, 60, 70, 80, 95):
        m = np.clip((red[b - Y0:e - Y0, a - X0:c - X0] - TH) / 60.0, 0, 1)
        if m.sum() < 4: continue
        r = R.norm(m)
        if r is None: continue
        Ps.append(C.prob(nets, r[None])[0])
        if TH == 70: tiles.append(cv2.resize(255 - (r * 255).astype(np.uint8), (144, 144), interpolation=cv2.INTER_NEAREST))
    if not Ps: print(name, 'no red'); continue
    P = np.mean(Ps, 0); o = np.argsort(-P)[:6]
    print('%-36s' % name, ' '.join('%s %.2f' % (C.cls[j], P[j]) for j in o))
cv2.imwrite('C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2/red412_masks.png', np.hstack(tiles))
