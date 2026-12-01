"""Fine-tune the sign network with the review by eye as supervision across ciphers.

python targets/ljs51corpus/shapes/train_review.py [--epochs 12] [--holdout 0.2] [--name cnnr]

Starts from cnn.pt (train.py) and keeps its loss (SupCon with negatives only inside one cipher), adding a pair loss
across ciphers taken from review_*.json and the build that was reviewed (cluster.py --no-review ->
clusters_cnn_prereview.json):
  positives: signs left together in a shape (the kept signs of a reviewed shape, each new group, and every shape of the
             reviewed build that was not marked at all: the reviewer saw it and let it stand);
  negatives: a sign taken out of a shape against the signs kept in it; for a split, the two parts against each other.
Dissolved shapes and divider pieces give no pairs. A share of the reviewed shapes (--holdout, by shape) gives no pairs
and is used to measure: how well the fit to the kept signs separates the marked signs from the kept ones (AUC), for the
old network and the new one. Writes feat_<name>.npy and <name>.pt.
"""
import json, os, sys, random, time
from pathlib import Path
import numpy as np
import torch, torch.nn.functional as Fn

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from features import load, within, gold, OUT, sign_key
from train import Net, augment, supcon, embed, arg

torch.set_num_threads(min(16, os.cpu_count() or 4))


def review_pairs(hold, seed=11):
    pre = json.loads((OUT / 'clusters_cnn_prereview.json').read_text(encoding='utf-8'))
    shapes = [[tuple(s) for s in g['signs']] for g in pre['groups'] if g['ciphers'] >= 2]
    reviews = [json.loads(p.read_text(encoding='utf-8')) for p in sorted(HERE.glob('review_*.json'))]
    decided = {}
    for rv in reviews:
        for s in rv['shapes']:
            decided[frozenset(map(tuple, s['members']))] = s
    rng = random.Random(seed)
    rev_keys = sorted(decided, key=lambda k: sorted(k))
    test = set(rng.sample(range(len(rev_keys)), int(len(rev_keys) * hold)))
    test_sets = {rev_keys[i] for i in test}
    pos, neg, evals = [], [], []
    for members in shapes:
        fs = frozenset(members)
        s = decided.get(fs)
        if s is None:                               # seen and left standing
            parts, outs = [members], []
        else:
            keep = [tuple(m) for m in s['keep']]
            news = [[tuple(m) for m in n] for n in s['new']]
            parts = [p for p in [keep] + news if len(p) > 1]
            if s['how'] in ('dissolve', 'divider'):
                parts, outs = [], []
            else:
                inside = set(keep) | {m for n in news for m in n}
                outs = [m for m in members if m not in inside]
            if fs in test_sets:
                if keep and outs and s['how'] not in ('dissolve', 'divider'):
                    evals.append((keep, outs))
                continue
        for p in parts:
            pos += [(a, b) for i, a in enumerate(p) for b in p[i + 1:]]
        if s is not None:
            keep = [tuple(m) for m in s['keep']]
            for o in outs:
                neg += [(o, k) for k in keep]
            if len(parts) > 1:
                neg += [(a, b) for a in parts[0] for b in parts[1]]
    return pos, neg, evals


def auc(evals, occ, F):
    rows = {}
    for i, o in enumerate(occ):
        rows.setdefault(sign_key(o), []).append(i)
    P = {k: F[v].mean(0) / np.linalg.norm(F[v].mean(0)) for k, v in rows.items()}
    sc_in, sc_out = [], []
    for keep, outs in evals:
        for k in keep:
            rest = np.mean([P[x] for x in keep if x != k], axis=0)
            if len(keep) > 1:
                sc_in.append(float(P[k] @ rest / np.linalg.norm(rest)))
        c = np.mean([P[x] for x in keep], axis=0)
        sc_out += [float(P[o] @ c / np.linalg.norm(c)) for o in outs]
    a, b = np.array(sc_in), np.array(sc_out)
    return float((a[:, None] > b[None, :]).mean() + 0.5 * (a[:, None] == b[None, :]).mean()), len(a), len(b)


def main():
    epochs = arg('--epochs', 12, int)
    hold = arg('--holdout', 0.2)
    name = arg('--name', 'cnnr', str)
    occ, X = load()
    pos, neg, evals = review_pairs(hold)
    print(f'pairs: {len(pos)} positive, {len(neg)} negative; held-out shapes {len(evals)}')
    old = np.load(OUT / 'feat_cnn.npy')
    print('old network: held-out AUC %.3f (%d kept, %d marked)' % auc(evals, occ, old), ' within %.3f gold %.3f' % (within(occ, old), gold(occ, old)))
    rows = {}
    for i, o in enumerate(occ):
        rows.setdefault(sign_key(o), []).append(i)
    keyid = {}
    lab = torch.tensor([keyid.setdefault((o['cipher'], o['label']), len(keyid)) for o in occ])
    cid = {}
    cip = torch.tensor([cid.setdefault(o['cipher'], len(cid)) for o in occ])
    by = {}
    for i, o in enumerate(occ):
        by.setdefault(o['cipher'], {}).setdefault(o['label'], []).append(i)
    ciphers = list(by)
    Xt = torch.from_numpy(X).unsqueeze(1)
    net = Net()
    net.load_state_dict(torch.load(OUT / 'cnn.pt'))
    opt = torch.optim.AdamW(net.parameters(), lr=5e-4, weight_decay=1e-4)
    rng = random.Random(5)
    steps, t0 = 80, time.time()
    for ep in range(epochs):
        net.train(); tl = tp = 0
        for _ in range(steps):
            idx = []
            for c in rng.sample(ciphers, 8):
                labs = list(by[c])
                for l in rng.sample(labs, min(12, len(labs))):
                    idx += [rng.choice(by[c][l]), rng.choice(by[c][l])]
            idx = torch.tensor(idx)
            z = net(augment(Xt[idx]))
            loss = supcon(z, lab[idx], cip[idx])
            # review pairs: one random occurrence of each sign
            pp = rng.sample(pos, 48) + rng.sample(neg, 48)
            a = torch.tensor([rng.choice(rows[x]) for x, _ in pp])
            b = torch.tensor([rng.choice(rows[y]) for _, y in pp])
            za, zb = net(augment(Xt[a])), net(augment(Xt[b]))
            cos = (za * zb).sum(1)
            y = torch.tensor([1.0] * 48 + [0.0] * 48)
            lp = (y * (1 - cos) + (1 - y) * Fn.relu(cos - 0.4)).mean()
            total = loss + 1.0 * lp
            opt.zero_grad(); total.backward(); opt.step()
            tl += loss.item(); tp += lp.item()
        F = embed(net, Xt)
        print(f'ep {ep + 1} supcon {tl / steps:.3f} pairs {tp / steps:.3f}  held-out AUC %.3f' % auc(evals, occ, F)[0] +
              f'  within {within(occ, F):.3f}  gold {gold(occ, F):.3f}  {time.time() - t0:.0f}s', flush=True)
    np.save(OUT / f'feat_{name}.npy', F)
    torch.save(net.state_dict(), OUT / f'{name}.pt')


if __name__ == '__main__':
    main()
