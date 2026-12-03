"""A small CNN that embeds LJS 51 signs, trained only to tell apart the signs of one cipher.

python targets/ljs51corpus/shapes/train.py [--epochs 40] [--holdout 0.2] [--name cnn]

Supervised contrastive loss (SupCon) where an anchor's negatives are only the other signs of the same cipher:
two occurrences of a label (or two augmented views of one) are positives, a different label of the same cipher is a
negative, and a sign of another cipher is neither. Same-looking signs of different ciphers (the 8s, Ts, Hs) are never
pushed apart, so the embedding can place them together. Augmentation: small rotation, scale, shear, shift, stroke
thickening/thinning, blur. Writes output/ljs51/shapes/feat_<name>.npy (all occurrences) and <name>.pt.
--holdout keeps that share of ciphers out of training and reports the within-cipher score on them.
"""
import json, os, sys, random, time
from pathlib import Path
import numpy as np
import torch, torch.nn as nn, torch.nn.functional as Fn

sys.path.insert(0, str(Path(__file__).resolve().parent))
from features import load, within, gold, OUT

torch.set_num_threads(min(16, os.cpu_count() or 4))


def arg(name, default, cast=float):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default


class Net(nn.Module):
    def __init__(self, d=128):
        super().__init__()
        def blk(i, o):
            return nn.Sequential(nn.Conv2d(i, o, 3, padding=1), nn.BatchNorm2d(o), nn.ReLU(),
                                 nn.Conv2d(o, o, 3, padding=1), nn.BatchNorm2d(o), nn.ReLU(), nn.MaxPool2d(2))
        self.f = nn.Sequential(blk(1, 16), blk(16, 32), blk(32, 64), blk(64, 96))
        self.h = nn.Sequential(nn.Flatten(), nn.Linear(96 * 16, 256), nn.ReLU(), nn.Linear(256, d))

    def forward(self, x):
        return Fn.normalize(self.h(self.f(x)), dim=1)


def augment(x):
    """x: (B,1,64,64) in 0..1"""
    B = x.shape[0]
    ang = (torch.rand(B) - .5) * 2 * np.radians(10)
    sc = 0.85 + torch.rand(B) * 0.25
    sh = (torch.rand(B) - .5) * 2 * 0.18
    tx, ty = [(torch.rand(B) - .5) * 2 * 0.08 for _ in range(2)]
    c, s = torch.cos(ang) / sc, torch.sin(ang) / sc
    th = torch.stack([torch.stack([c, -s + sh, tx], 1), torch.stack([s, c, ty], 1)], 1)
    g = Fn.affine_grid(th, x.shape, align_corners=False)
    x = Fn.grid_sample(x, g, align_corners=False)
    r = torch.rand(B)
    thick = Fn.max_pool2d(x, 3, 1, 1)
    thin = -Fn.max_pool2d(-x, 3, 1, 1)
    x = torch.where((r < .3).view(B, 1, 1, 1), thick, torch.where((r > .8).view(B, 1, 1, 1), thin, x))
    if random.random() < .5:
        x = Fn.avg_pool2d(x, 3, 1, 1)
    return x.clamp(0, 1)


def supcon(z, lab, cip, t=0.1):
    S = z @ z.T / t
    n = len(z)
    eye = torch.eye(n, dtype=torch.bool)
    same_c = cip[:, None] == cip[None, :]
    pos = (lab[:, None] == lab[None, :]) & ~eye
    valid = same_c & ~eye                                   # the denominator: only signs of the same cipher
    S = S.masked_fill(~valid, -1e9)
    logp = S - torch.logsumexp(S, dim=1, keepdim=True)
    has = pos.any(1) & ((valid & ~pos).any(1))
    loss = -(logp * pos).sum(1)[has] / pos.sum(1)[has]
    return loss.mean()


def main():
    epochs = arg('--epochs', 40, int)
    hold = arg('--holdout', 0.2)
    name = arg('--name', 'cnn', str)
    occ, X = load()
    ciphers = sorted({o['cipher'] for o in occ})
    rng = random.Random(7)
    test = set(rng.sample(ciphers, int(len(ciphers) * hold))) if hold > 0 else set()
    G = json.loads((Path(__file__).parent / 'gold.json').read_text(encoding='utf-8'))['groups']
    test -= {m[0] for v in G.values() for m in v}             # gold ciphers stay in training (the gold test is cross-cipher)
    keyid = {}
    lab = np.array([keyid.setdefault((o['cipher'], o['label']), len(keyid)) for o in occ])
    cid = {c: i for i, c in enumerate(ciphers)}
    cip = np.array([cid[o['cipher']] for o in occ])
    train_c = [c for c in ciphers if c not in test]
    by = {}
    for i, o in enumerate(occ):
        if o['cipher'] not in test:
            by.setdefault(o['cipher'], {}).setdefault(o['label'], []).append(i)
    Xt = torch.from_numpy(X).unsqueeze(1)
    net = Net()
    opt = torch.optim.AdamW(net.parameters(), lr=2e-3, weight_decay=1e-4)
    steps = 80
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=2e-3, total_steps=epochs * steps)
    print(f'train ciphers {len(train_c)}, held out {len(test)}')
    t0 = time.time()
    for ep in range(epochs):
        net.train(); tot = 0
        for _ in range(steps):
            idx = []
            for c in rng.sample(train_c, 10):
                labs = list(by[c])
                for l in rng.sample(labs, min(14, len(labs))):
                    occs = by[c][l]
                    idx += [rng.choice(occs), rng.choice(occs)]
            idx = torch.tensor(idx)
            z = net(augment(Xt[idx]))
            loss = supcon(z, torch.from_numpy(lab)[idx], torch.from_numpy(cip)[idx])
            opt.zero_grad(); loss.backward(); opt.step(); sched.step(); tot += loss.item()
        if ep % 5 == 4 or ep == epochs - 1:
            F = embed(net, Xt)
            tw = within([occ[i] for i in range(len(occ)) if occ[i]['cipher'] in test], F[[i for i in range(len(occ)) if occ[i]['cipher'] in test]]) if test else float('nan')
            print(f'ep {ep + 1} loss {tot / steps:.3f}  within(all) {within(occ, F):.3f}  within(held-out) {tw:.3f}  gold {gold(occ, F):.3f}  {time.time() - t0:.0f}s', flush=True)
        else:
            print(f'ep {ep + 1} loss {tot / steps:.3f}  {time.time() - t0:.0f}s', flush=True)
    F = embed(net, Xt)
    np.save(OUT / f'feat_{name}.npy', F)
    torch.save(net.state_dict(), OUT / f'{name}.pt')


@torch.no_grad()
def embed(net, Xt):
    net.eval()
    return torch.cat([net(Xt[i:i + 1024]) for i in range(0, len(Xt), 1024)]).numpy()


if __name__ == '__main__':
    main()
