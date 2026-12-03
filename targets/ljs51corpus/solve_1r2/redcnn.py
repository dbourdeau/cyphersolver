"""Route 2: classifier of the red reader's letters, trained on the crisp glossed pages (redref.npz), with fading
augmentation; control on the 40 known red letters of 1r.2 verse 1; then verse 2. Run from the main checkout."""
import numpy as np, torch, torch.nn as nn, torch.nn.functional as Fn, collections, sys, cv2, random
O = 'C:/Users/dbour/cypher/output/ljs51/'
d = np.load(O + 'red_1r/redref.npz', allow_pickle=True); X, meta = d['X'], d['meta']
NM = {'أ': 'ا', 'إ': 'ا', 'آ': 'ا', 'ى': 'ي', 'ة': 'ه', 'ئ': 'ي', 'ؤ': 'و', 'ء': 'ا'}
import os, json
RM = set() if os.environ.get('REDREF_RAW') else set(sum(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'redref_removed.json'), encoding='utf8'))['removed'].values(), []))
ok = [i for i, m in enumerate(meta) if m[4] and i not in RM]   # cleaned 2 Dec 2026; REDREF_RAW=1 gives the uncleaned set
y_l = [NM.get(meta[i][4], meta[i][4]) for i in ok]; cls = sorted(set(y_l)); ci = {c: k for k, c in enumerate(cls)}
X = X[ok]; y = np.array([ci[c] for c in y_l]); pages = np.array([meta[i][0] for i in ok])
def aug(x, hard=True):
    x = x.copy(); S = x.shape[0]
    M = cv2.getRotationMatrix2D((S / 2, S / 2), random.uniform(-12, 12), random.uniform(0.8, 1.1))
    M[:, 2] += np.random.uniform(-4, 4, 2); x = cv2.warpAffine(x, M, (S, S))
    if hard and random.random() < 0.8:   # fading: blotchy loss of ink, blur, specks
        n = cv2.GaussianBlur(np.random.rand(S, S).astype(np.float32), (0, 0), random.uniform(2, 5))
        n = (n - n.min()) / (n.max() - n.min() + 1e-6)
        x = x * (n > random.uniform(0.25, 0.6))
        x = cv2.GaussianBlur(x, (0, 0), random.uniform(0.5, 1.6))
        sp = (np.random.rand(S, S) > 0.995).astype(np.float32); x = np.maximum(x, cv2.GaussianBlur(sp, (0, 0), 1) * random.uniform(0, 2))
    return np.clip(x / max(x.max(), 1e-6), 0, 1)
class Net(nn.Module):
    def __init__(s, n):
        super().__init__()
        s.c = nn.Sequential(nn.Conv2d(1, 32, 3, padding=1), nn.BatchNorm2d(32), nn.ReLU(), nn.MaxPool2d(2),
                            nn.Conv2d(32, 64, 3, padding=1), nn.BatchNorm2d(64), nn.ReLU(), nn.MaxPool2d(2),
                            nn.Conv2d(64, 128, 3, padding=1), nn.BatchNorm2d(128), nn.ReLU(), nn.MaxPool2d(2),
                            nn.Conv2d(128, 128, 3, padding=1), nn.BatchNorm2d(128), nn.ReLU(), nn.AdaptiveAvgPool2d(1))
        s.f = nn.Sequential(nn.Dropout(0.3), nn.Linear(128, n))
    def forward(s, x): return s.f(s.c(x).flatten(1))
def train(Xt, yt, ep=60, seed=0):
    torch.manual_seed(seed); random.seed(seed); np.random.seed(seed)
    net = Net(len(cls)); opt = torch.optim.AdamW(net.parameters(), 2e-3, weight_decay=1e-3)
    w = torch.tensor(1.0 / np.sqrt(np.bincount(yt, minlength=len(cls)) + 1), dtype=torch.float32)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, 4e-3, total_steps=ep * (len(Xt) // 64 + 1))
    for e in range(ep):
        net.train(); p = np.random.permutation(len(Xt))
        for b in range(0, len(p), 64):
            ii = p[b:b + 64]; xb = torch.from_numpy(np.stack([aug(Xt[i]) for i in ii])).unsqueeze(1)
            loss = Fn.cross_entropy(net(xb), torch.from_numpy(yt[ii]), weight=w, label_smoothing=0.05)
            opt.zero_grad(); loss.backward(); opt.step(); sched.step()
    return net.eval()
def prob(nets, Xs):
    with torch.no_grad():
        return np.mean([Fn.softmax(n(torch.from_numpy(Xs).unsqueeze(1)), 1).numpy() for n in nets], 0)
if __name__ == '__main__':
    # control A: hold out whole pages of the crisp set (clean and artificially faded)
    pg = sorted(set(pages)); ho = set(pg[::4]); te = np.array([p in ho for p in pages])
    n0 = train(X[~te], y[~te], 40)
    for name, Xs in [('clean', X[te]), ('faded', np.stack([aug(x) for x in X[te]]))]:
        P = prob([n0], Xs); r = np.argsort(-P, 1)
        print('held-out pages', name, 'n=%d top1 %.2f top3 %.2f' % (te.sum(), (r[:, 0] == y[te]).mean(), (r[:, :3] == y[te][:, None]).any(1).mean()))
    nets = [train(X, y, 60, s) for s in range(3)]
    d1 = np.load(O + 'red_1r/red1r.npz', allow_pickle=True); X1, m1 = d1['X'], d1['meta']
    P = prob(nets, X1); t1 = t3 = n = 0
    for k, (i, L) in enumerate(m1):
        if X1[k].sum() < 8: print(i, L or '?', 'empty'); continue
        r = np.argsort(-P[k])[:4]; s = ' '.join('%s %.2f' % (cls[j], P[k][j]) for j in r)
        if L:
            n += 1; t1 += cls[r[0]] == L; t3 += L in [cls[j] for j in r[:3]]
        print(i, L or '?', '|', s)
    print('control on verse 1 of 1r.2: n=%d top1 %d top3 %d' % (n, t1, t3))
