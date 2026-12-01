"""How well the automatic grouping (no review applied) agrees with the review by eye, on the reviewed shapes held out of
train_review.py.

python targets/ljs51corpus/shapes/review_eval.py cnn cnnr [--thr 0.6,0.65,0.7] [--prune 0.70,0.75,0.8]

For each feature set and setting: 'kept' = share of pairs of signs the reviewer kept together that the grouping puts
together; 'split' = share of (marked sign, kept sign) pairs that it puts apart. A perfect grouping scores 1 and 1.
"""
import json, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from features import OUT, prototypes
from cluster import agglomerate, prune
from train_review import review_pairs


def main():
    feats = [a for a in sys.argv[1:] if not a.startswith('--') and not a[0].isdigit()]
    thrs = [float(x) for x in (sys.argv[sys.argv.index('--thr') + 1].split(',') if '--thr' in sys.argv else ['0.6'])]
    prs = [float(x) for x in (sys.argv[sys.argv.index('--prune') + 1].split(',') if '--prune' in sys.argv else ['0.7'])]
    _, _, evals = review_pairs(0.2)
    occ = json.loads((OUT / 'occ.json').read_text(encoding='utf-8'))
    for f in feats:
        F = np.load(OUT / f'feat_{f}.npy')
        keys, P, rows = prototypes(occ, F)
        cid = {c: i for i, c in enumerate(sorted({k[0] for k in keys}))}
        cip = np.array([cid[k[0]] for k in keys])
        for thr in thrs:
            base = agglomerate(P, cip, thr)
            for pr in prs:
                groups, _, _ = prune([list(g) for g in base], P, cip, pr, 0.75, max(pr, 0.76))
                where = {keys[i]: gi for gi, g in enumerate(groups) for i in g}
                kt = kn = st = sn = 0
                for keep, outs in evals:
                    for i, a in enumerate(keep):
                        for b in keep[i + 1:]:
                            kn += 1; kt += where[a] == where[b]
                    for o in outs:
                        for k in keep:
                            sn += 1; st += where[o] != where[k]
                big = sum(1 for g in groups if len({keys[i][0] for i in g}) >= 3)
                print(f'{f:5s} thr {thr:.2f} prune {pr:.2f}: kept {kt / kn:.3f}  split {st / sn:.3f}  shapes in 3+ ciphers {big}')


if __name__ == '__main__':
    main()
