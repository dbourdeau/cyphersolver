"""Sign 5.5: the red letter above it cut by hand (window in master pixels), alone and with its neighbours, and given to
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
WIN2 = {'5.5 letter, tight': (1488, 1056, 1527, 1110), '5.5 letter + speck at its right': (1488, 1056, 1542, 1110),
        '5.5 letter, wider (above too)': (1480, 1040, 1542, 1112),
        '5.6 stroke (control, alif)': (1420, 1050, 1445, 1100), '5.7 (d)': (1340, 1040, 1400, 1100),
        '4.2 (control, ayn)': (B['4.2'][0]-10, B['4.2'][1]-70, B['4.2'][2]+10, B['4.2'][1]+5)}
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
cv2.imwrite('C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2/red55_masks.png', np.hstack(tiles))

# how red is the speck at the right of the letter, against the letter and against the paper of the line
sub = red[1040 - Y0:1115 - Y0, 1150 - X0:1700 - X0]
print('red channel: paper median %.0f, 95th pct %.0f, 99th pct %.0f' % (np.median(sub), np.percentile(sub, 95), np.percentile(sub, 99)))
print('letter body max %.0f' % red[1056 - Y0:1110 - Y0, 1488 - X0:1527 - X0].max())
w = red[1070 - Y0:1096 - Y0, 1527 - X0:1542 - X0]; yy, xx = np.unravel_index(w.argmax(), w.shape)
print('speck max %.0f at master (%d, %d); pixels over 60: %d' % (w.max(), 1527 + xx, 1070 + yy, (w > 60).sum()))
up = red[1040 - Y0:1058 - Y0, 1488 - X0:1535 - X0]; print('above the letter max %.0f, pixels over 60: %d' % (up.max(), (up > 60).sum()))
