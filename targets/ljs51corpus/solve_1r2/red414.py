"""Sign 4.14: the red letter above it cut by hand (window in master pixels), alone and with its neighbours, and given to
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
WIN2 = {'4.14 the U': (706, 920, 756, 958), '4.14 the U + the faint smudge above': (700, 900, 756, 958),
        '2.15 (control, y, crescent form)': (B['2.15'][0]-12, B['2.15'][1]-50, B['2.15'][2]+12, B['2.15'][1]+2),
        '4.4 (control, y, S form)': (B['4.4'][0]-12, B['4.4'][1]-55, B['4.4'][2]+12, B['4.4'][1]+2),
        '2.7 (control, y, S form)': (B['2.7'][0]-12, B['2.7'][1]-55, B['2.7'][2]+12, B['2.7'][1]+2),
        '3.3 (control, n)': (B['3.3'][0]-12, B['3.3'][1]-50, B['3.3'][2]+12, B['3.3'][1]+2)}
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
cv2.imwrite('C:/Users/dbour/cypher-signrev/targets/ljs51corpus/solve_1r2/red414_masks.png', np.hstack(tiles))

sub = red[900 - Y0:960 - Y0, 640 - X0:1000 - X0]; print('paper 95th pct %.0f' % np.percentile(sub, 95))
up = red[896 - Y0:924 - Y0, 706 - X0:756 - X0]; print('above the U: max %.0f, pixels over 60: %d' % (up.max(), (up > 60).sum()))
print('the U: max %.0f' % red[924 - Y0:958 - Y0, 706 - X0:756 - X0].max())
