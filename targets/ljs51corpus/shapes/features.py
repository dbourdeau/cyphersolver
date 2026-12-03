"""Shape features for the LJS 51 sign occurrences, and the two measures used to choose between them.

python targets/ljs51corpus/shapes/features.py [hog topo hogtopo cnn ...]

Reads output/ljs51/shapes/occ.json + occ/*.png (crop.py). For each method writes output/ljs51/shapes/feat_<method>.npy
(one L2-normalised row per occurrence, occ.json order) and prints:
  within  - leave-one-out 1-NN label accuracy inside each cipher (can the features tell a cipher's signs apart?)
  gold    - for the hand-checked shape groups of gold.json (the same shape in different ciphers), the mean precision of
            the nearest sign prototypes (one per cipher and label, the mean of its occurrences) at the group's size
"""
import json, os, sys
from pathlib import Path
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
OUT = Path(os.environ.get('LJS51_SHAPES', r'C:/Users/dbour/cypher/output/ljs51/shapes'))


def load():
    occ = json.loads((OUT / 'occ.json').read_text(encoding='utf-8'))
    X = np.stack([np.asarray(Image.open(OUT / 'occ' / o['file']), np.float32) / 255 for o in occ])
    return occ, X


def f_hog(X):
    from skimage.feature import hog
    return np.stack([hog(x, orientations=9, pixels_per_cell=(8, 8), cells_per_block=(2, 2)) for x in X])


def topo_one(x):
    """loops, stroke ends, junctions, dots, aspect, ink spread: the counts that separate 8 / H / triangle / X"""
    from skimage.morphology import skeletonize, remove_small_holes
    from skimage.measure import label, regionprops
    from scipy import ndimage
    m = x > 0.35
    m = ndimage.binary_closing(m, iterations=1)
    lab_, ncomp = ndimage.label(m)
    sizes = ndimage.sum(m, lab_, range(1, ncomp + 1)) if ncomp else np.array([0])
    big = sizes.max() if ncomp else 1
    dots = int(((sizes < 0.12 * big) & (sizes >= 4)).sum())
    parts = int((sizes >= 0.12 * big).sum())
    holes_lab, nh = ndimage.label(~m)
    hs = ndimage.sum(~m, holes_lab, range(1, nh + 1)) if nh else np.array([])
    border = set(np.unique(np.concatenate([holes_lab[0], holes_lab[-1], holes_lab[:, 0], holes_lab[:, -1]])))
    loops = int(sum(1 for i, s in enumerate(hs, 1) if i not in border and s >= 6))
    sk = skeletonize(m)
    nb = ndimage.convolve(sk.astype(int), np.ones((3, 3), int), mode='constant') - 1
    ends = int(((nb == 1) & sk).sum())
    junc = int(((nb >= 3) & sk).sum())
    ys, xs = np.nonzero(m)
    h = np.ptp(ys) + 1 if len(ys) else 1
    w = np.ptp(xs) + 1 if len(xs) else 1
    asp = np.log(h / w)
    fill = m.sum() / (h * w)
    v = [min(loops, 4), min(ends, 8) / 2, min(junc, 12) / 3, min(dots, 4), min(parts, 4), asp, fill * 2]
    # coarse ink distribution: 4 x 4 grid of the skeleton
    g = sk.reshape(4, 16, 4, 16).sum(axis=(1, 3)).ravel()
    g = g / (g.sum() + 1e-9) * 4
    return np.concatenate([v, g])


def f_topo(X):
    return np.stack([topo_one(x) for x in X])


def l2(F):
    F = F - F.mean(0)
    F = F / (F.std(0) + 1e-6) if F.shape[1] < 64 else F
    return F / (np.linalg.norm(F, axis=1, keepdims=True) + 1e-9)


def within(occ, F):
    by = {}
    for i, o in enumerate(occ):
        by.setdefault(o['cipher'], []).append(i)
    ok = n = 0
    for c, idx in by.items():
        if len(idx) < 3:
            continue
        idx = np.array(idx)
        labs = np.array([occ[i]['label'] for i in idx])
        S = F[idx] @ F[idx].T
        np.fill_diagonal(S, -9)
        nn = S.argmax(1)
        has = np.array([(labs == l).sum() > 1 for l in labs])   # only signs with another occurrence can be matched
        ok += (labs[nn] == labs)[has].sum(); n += has.sum()
    return ok / n


# One cipher kept as two catalogue entries: 20r.8 and 47r.1 are the halves of a single cipher separated by a misbound
# quire (NOTES.md). Their signs are one sign per label, so they are pooled here and counted as one cipher.
CIPHER_ALIAS = {'47r.1': '20r.8+47r.1'}
LABEL_ALIAS = {('47r.1', 'B'): 'Bh'}


def sign_key(o):
    return (CIPHER_ALIAS.get(o['cipher'], o['cipher']), LABEL_ALIAS.get((o['cipher'], o['label']), o['label']))


def prototypes(occ, F):
    keys, rows = [], {}
    for i, o in enumerate(occ):
        rows.setdefault(sign_key(o), []).append(i)
    keys = list(rows)
    P = np.stack([F[rows[k]].mean(0) for k in keys])
    P /= np.linalg.norm(P, axis=1, keepdims=True) + 1e-9
    return keys, P, rows


def gold(occ, F):
    G = json.loads((HERE / 'gold.json').read_text(encoding='utf-8'))['groups']
    keys, P, _ = prototypes(occ, F)
    pos = {k: i for i, k in enumerate(keys)}
    S = P @ P.T
    np.fill_diagonal(S, -9)
    prec = []
    for name, members in G.items():
        ids = [pos[tuple(m)] for m in members if tuple(m) in pos]
        for i in ids:
            top = np.argsort(-S[i])[:len(ids) - 1]
            prec.append(len(set(top) & set(ids)) / (len(ids) - 1))
    return float(np.mean(prec))


METHODS = {'hog': lambda X: f_hog(X), 'topo': lambda X: f_topo(X)}


def get(name, X):
    p = OUT / f'feat_{name}.npy'
    if p.exists():
        return np.load(p)
    if name == 'hogtopo':
        F = np.hstack([get('hog', X) * 1.0, get('topo', X) * 0.6])
    else:
        F = l2(METHODS[name](X))
    F = F / (np.linalg.norm(F, axis=1, keepdims=True) + 1e-9)
    np.save(p, F)
    return F


if __name__ == '__main__':
    occ, X = load()
    for name in sys.argv[1:] or ['hog', 'topo', 'hogtopo']:
        F = get(name, X)
        print(f'{name:10s} within {within(occ, F):.3f}  gold {gold(occ, F):.3f}  dim {F.shape[1]}')
