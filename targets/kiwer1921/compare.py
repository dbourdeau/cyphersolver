"""Fixed-key transfer only. Use the repository sample, or pass the original Wikipedia extract."""
import gzip
import hashlib
from pathlib import Path
import sys
import numpy as np
from replay import ABC, D, decode, tapes


def model(data):
    # Same interpolated Russian letter probabilities as for the p.55 fit.
    text = data.decode('utf-8').lower().translate(str.maketrans('ёйъ', 'еиь'))
    x = np.fromiter((ABC.index(c) for c in text if c in ABC), dtype=np.int32)
    q = x
    counts = []
    for n in range(1, 5):
        counts.append(np.bincount(q, minlength=30**n).reshape((30,)*n))
        q = q[:-1]*30 + x[n:]
    a, b, c, d = counts
    p1 = (a + 1)/(len(x) + 30)
    p2 = (b + 0.5)/(a[:, None] + 15)
    p3 = (c + 0.2)/(b[..., None] + 6)
    p4 = np.where(c[..., None], (d + 3*p3)/(c[..., None] + 3), 0.6*p3 + 0.3*p2 + 0.1*p1)
    return np.log(p4).astype(np.float32)


def test(label, pages, lm, end=58):
    # No four-letter window crosses a break, masked pair or unmapped pair.
    text = '?'.join(decode(run)[-1] for page in range(56, end+1) for run in pages[page])
    x = np.array([ABC.find(c) for c in text])
    valid = np.flatnonzero(x >= 0)
    starts = np.flatnonzero(np.convolve(x < 0, np.ones(4), 'valid') == 0)
    windows = starts[:, None] + np.arange(4)
    rng = np.random.default_rng(20261214)

    def score(y):
        return lm[tuple(y[windows].T)].mean(dtype=np.float64)

    observed = score(x)
    shuffled = x.copy()
    hits = 0
    for _ in range(10000):
        shuffled[valid] = rng.permutation(x[valid])
        hits += int(score(shuffled) >= observed)
    # Unknown positions are outside windows. One common permutation per trial.
    random = sum(int(score(rng.permutation(len(ABC))[x]) >= observed) for _ in range(10000))
    print(f'{label} 56–{end}: {len(valid)} mapped, {len(starts)} windows, {observed:.4f}, '
          f'letters {hits}/10000, alphabets {random}/10000')


if __name__ == '__main__':
    if len(sys.argv) == 1:
        data = gzip.decompress((D.parent/'stomoniakov1921/ru_wiki_corpus.txt.gz').read_bytes())
    else:
        data = Path(sys.argv[1]).read_bytes()
        assert hashlib.sha256(data).hexdigest() == '0b108580d520074f46e0f5b9d39c203495ed75f3eef000e79be25f4e95c4d666'
    print('Russian Wikipedia sample', hashlib.sha256(data).hexdigest())
    lm = model(data)
    test('Locked', tapes(locked=True), lm)
    test('Locked', tapes(locked=True), lm, end=57)
    test('Reconciled', tapes(), lm)
    test('Reconciled, printed breaks only', tapes(simple=True), lm)
