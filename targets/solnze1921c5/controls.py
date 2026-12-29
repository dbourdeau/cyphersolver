"""C5 ciphertext-only recovery and diagnostic replay.
Run from repository root with the directory holding DVP II.txt, III.txt and V.txt:
  python targets/solnze1921c5/controls.py DIRECTORY

Reproduces the 28-letter row starts (пшибосутов) from unmodified Blind Pass 1 of 9219 alone
using fixed seed 19210308, compares the 28-letter no-ь alphabet against the 29-letter C1-C4
alphabet, and evaluates the blind holdout 663-2-p15 (never used in fitting).
"""
from itertools import groupby
from pathlib import Path
import json, re, sys
import numpy as np
from replay import D, key, tape, body, read
from scores import model

abc28 = key['alphabet']
abc29 = 'абвгдежзиклмнопрстуфхцчшщьыюя'
cfg = json.loads(read(D / 'windows.json'))
V = np.array([27000, 900, 30, 1])

# Differences between finalized 9219 edition and unmodified Blind Pass 1
# (11 confirmed post-key suffix fixes + 16 review prefix/ink fixes; post-key #49 6703->6753 undone on review)
BLIND_PASS1_9219 = [
    (20,  '5162', '5762'),
    (28,  '4206', '4286'),
    (47,  '4131', '1131'),
    (48,  '5208', '5209'),
    (53,  '4930', '4920'),
    (56,  '7853', '7653'),
    (58,  '7008', '7009'),
    (77,  '3948', '9948'),
    (101, '5?32', '5?92'),
    (123, '8022', '8012'),
    (124, '3745', '8745'),
    (127, '8932', '8032'),
    (135, '3012', '9012'),
    (164, '6654', '6454'),
    (166, '9333', '9393'),
    (187, '3909', '9909'),
    (194, '2900', '2000'),
    (206, '5935', '5035'),
    (211, '1532', '1592'),
    (225, '8979', '8999'),
    (232, '8325', '8925'),
    (270, '3370', '9370'),
    (272, '2926', '2026'),
    (289, '3195', '9135'),
    (315, '3906', '9906'),
    (324, '9331', '9391'),
    (327, '3932', '3832'),
]

# Differences between finalized 663-2-p15 edition and unmodified Blind Pass 1
BLIND_PASS1_U1 = [
    (5,  '2227', '2217'),
    (30, '8630', '8690'),
    (47, '1567', '1517'),
]


def units(names, locked=True):
    x, w = [], []
    for name in names:
        g = body(tape(name))
        if locked and name == '9219':
            for n, ed, bl in BLIND_PASS1_9219:
                assert g[n - 1] == ed, (n, g[n - 1], ed)
                g[n - 1] = bl
        if locked and name == '663-2-p15':
            for n, ed, bl in BLIND_PASS1_U1:
                assert g[n - 1] == ed, (n, g[n - 1], ed)
                g[n - 1] = bl
        seq = [a[2:] if len(a) == len(b) == 4 and (a + b).isdigit() else '' for a, b in zip(g, g[1:])]
        for valid, run in groupby(seq, key=bool):
            if valid:
                cells = list(map(int, run))
                w.extend(range(len(x), len(x) + len(cells) - 3))
                x.extend(cells)
    return np.array(x), np.array(w)[:, None] + np.arange(4)


def free_rows(x, w, p, abc, seed=19210308, restarts=120):
    """Ciphertext-only coordinate ascent over all 10 cyclic row starts (no keyword input)."""
    L = len(abc)
    enc = np.array([cfg['tokens'].index(ch) for ch in abc])
    rng = np.random.default_rng(seed)
    a = x // 10
    b = (x - 1) % 10
    k = rng.integers(L, size=(restarts, 10))

    def codes():
        return enc[(k[:, a] + b) % L]

    for _ in range(10):
        for r in rng.permutation(10):
            ix = w[(a[w] == r).any(axis=1)]
            if not len(ix):
                continue
            base = np.where(a[ix] == r, 0, codes()[:, ix]) @ V
            change = np.where(a[ix] == r, enc[(np.arange(L)[:, None, None] + b[ix]) % L], 0) @ V
            k[:, r] = p[base[:, None, :] + change].sum(2).argmax(1)
    scores = p[codes()[:, w] @ V].mean(1)
    best_i = int(scores.argmax())
    best = k[best_i]
    kw = ''.join(abc[best[r]] if r in a else '?' for r in [1, 2, 3, 4, 5, 6, 7, 8, 9, 0])
    fixed = enc[(best[np.arange(100) // 10] + (np.arange(100) - 1) % 10) % L]
    return kw, round(float(scores[best_i]), 4), fixed


def run(directory):
    p = model(directory, cfg)
    dvp = ''.join(read(directory / (s + '.txt')) for s in ('II', 'III', 'V'))
    norm = re.sub('[^а-я]', '', dvp.lower().replace('ё', 'е').replace('й', 'и').replace('ъ', 'ь'))
    enc28 = np.array([cfg['tokens'].index(ch) for ch in abc28])
    freq28 = np.array([norm.count(c) for c in abc28], dtype=float)

    x_tr_bl, w_tr_bl = units(['9219'], locked=True)
    x_tr_ed, w_tr_ed = units(['9219'], locked=False)
    x_ho_bl, w_ho_bl = units(['663-2-p15'], locked=True)
    x_ho_ed, w_ho_ed = units(['663-2-p15'], locked=False)

    kw28, ll28_bl, fixed28 = free_rows(x_tr_bl, w_tr_bl, p, abc28, seed=19210308, restarts=120)
    kw29, ll29_bl, fixed29 = free_rows(x_tr_bl, w_tr_bl, p, abc29, seed=19210308, restarts=120)
    assert kw28 == key['keyword'], (kw28, key['keyword'])
    assert ''.join(cfg['tokens'][v] for v in fixed28) == ''.join(key['rows'])

    rows_d = list(key['rows'])
    j_d = abc28.index('д')
    run_d = (abc28 * 2)[j_d : j_d + 10]
    rows_d[8] = run_d[-1] + run_d[:-1]
    fixed_d = np.array([cfg['tokens'].index(ch) for ch in ''.join(rows_d)])

    counts_bl = np.bincount(x_tr_bl, minlength=100)
    rng = np.random.default_rng(19210308)

    def unseen_test(x_ho, w_ho):
        sel = w_ho[(counts_bl[x_ho[w_ho]] == 0).any(1)]
        obs = float(p[fixed28[x_ho[sel]] @ V].mean()) if len(sel) else None
        res = {'unseen_units': int((counts_bl[x_ho] == 0).sum()), 'windows': int(len(sel))}
        if len(sel):
            n_zero = int((counts_bl == 0).sum())
            for name, pr in [('uniform', None), ('dvp_weighted', freq28 / freq28.sum())]:
                draw = np.tile(fixed28, (1999, 1))
                draw[:, counts_bl == 0] = rng.choice(enc28, size=(1999, n_zero), p=pr)
                res[name] = int((p[draw[:, x_ho[sel]] @ V].mean(1) >= obs - 1e-10).sum())
        return res

    return {
        '9219_blind_pass1': {
            'units': int(len(x_tr_bl)),
            'abc28_free_rows': kw28,
            'abc28_ll': ll28_bl,
            'abc29_free_rows': kw29,
            'abc29_ll': ll29_bl,
            'row8_d_ll': round(float(p[fixed_d[x_tr_bl[w_tr_bl]] @ V].mean()), 4),
        },
        '9219_edition': {
            'units': int(len(x_tr_ed)),
            'abc28_ll': round(float(p[fixed28[x_tr_ed[w_tr_ed]] @ V].mean()), 4),
            'row8_d_ll': round(float(p[fixed_d[x_tr_ed[w_tr_ed]] @ V].mean()), 4),
        },
        '663-2-p15_blind_pass1': {
            'units': int(len(x_ho_bl)),
            'abc28_ll': round(float(p[fixed28[x_ho_bl[w_ho_bl]] @ V].mean()), 4),
            'abc29_ll': round(float(p[fixed29[x_ho_bl[w_ho_bl]] @ V].mean()), 4),
            'row8_d_ll': round(float(p[fixed_d[x_ho_bl[w_ho_bl]] @ V].mean()), 4),
            **unseen_test(x_ho_bl, w_ho_bl),
        },
        '663-2-p15_edition': {
            'units': int(len(x_ho_ed)),
            'abc28_ll': round(float(p[fixed28[x_ho_ed[w_ho_ed]] @ V].mean()), 4),
            'row8_d_ll': round(float(p[fixed_d[x_ho_ed[w_ho_ed]] @ V].mean()), 4),
            **unseen_test(x_ho_ed, w_ho_ed),
        },
    }


if __name__ == '__main__':
    results = run(Path(sys.argv[1]))
    if (D / 'controls.json').is_file():
        assert results == json.loads(read(D / 'controls.json'))
    print(json.dumps(results, ensure_ascii=False, indent=2))
