"""Recover the four-row key of each telegram from its cipher groups alone.

The table behind both telegrams is four rows of 26 groups, 01-26, 27-52, 53-78 and 79-104 (100-104 written 00-04).
Each row holds the alphabet a-z once, cyclically, from its own starting group. A key is therefore four starting
points: 26**4 = 456,976 keys. Every key is scored with the repository's es-modern four-letter model (no spaces)
on the cipher groups only, never across a stretch of clear text. Nothing from the clear text enters the fit.
"""
from pathlib import Path
import sys
import numpy as np

from replay import DOCS, runs, table

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lang import lm

ALPHABET = 'abcdefghijklmnopqrstuvwxyz'
scores = lm.load('es-modern', order=4, spaces=False).lp.reshape((26,) * 4)
axes = np.ogrid[:26, :26, :26, :26]


def row_pos(group):
    n = int(group)
    if n == 0:
        n = 100
    row = min((n - 1) // 26, 3)
    return row, (n - 1) - 26 * row


def search(spans):
    fit = np.zeros((26,) * 4)
    nwin = 0
    for span in spans:
        for w in zip(span, span[1:], span[2:], span[3:]):
            ix = []
            for g in w:
                row, pos = row_pos(g)
                ix.append((pos - axes[row]) % 26)
            fit += scores[tuple(ix)]
            nwin += 1
    return fit, nwin


rng = np.random.default_rng(1913)
for doc in DOCS:
    spans = runs(doc)
    fit, nwin = search(spans)
    best = np.unravel_index(fit.argmax(), fit.shape)
    order = np.sort(fit.ravel())[::-1]
    starts = [int(b) for b in best]
    found = {g: ALPHABET[(row_pos(g)[1] - starts[row_pos(g)[0]]) % 26] for span in spans for g in span}
    assert np.count_nonzero(fit == fit.max()) == 1
    key = table(doc)
    claimed = [None] * 4
    for g, v in key.items():
        r, p = row_pos(g)
        claimed[r] = (p - ALPHABET.index(v)) % 26
    rank = int((fit > fit[tuple(claimed)]).sum()) + 1
    used = {row_pos(g)[0] for span in spans for g in span}
    weak = [r for r in sorted(used) if sum(row_pos(g)[0] == r for span in spans for g in span) < 3]
    for r in sorted(used):
        if r not in weak:
            assert starts[r] == claimed[r], (doc, r)
    first = ', '.join(f'row {r+1}: a = {s + 1 + 26 * r:02d}'.replace('a = 100', 'a = 00') for r, s in enumerate(starts))
    print(f'{doc}: {fit.size} keys, {nwin} four-group windows, one maximum ({first});'
          f' margin over the second key {order[0] - order[1]:.2f} (log10), mean per window {order[0] / nwin:.3f}')
    print('   ', ''.join(found[g] for span in spans for g in span))
    print(f'    the table in {doc}-key.tsv ranks {rank} of {fit.size};',
          'rows fixed by the fit:', [r + 1 for r in sorted(used) if r not in weak],
          '| rows with fewer than three groups, set by the sense:', [r + 1 for r in weak] or 'none')
    if weak:
        print('   ', ''.join(key[g] for span in spans for g in span))

    # Control: the same groups shuffled (stretch lengths kept), searched the same way, 20 times.
    flat = [g for span in spans for g in span]
    nulls = []
    for _ in range(20):
        perm = list(rng.permutation(flat))
        cut, k = [], 0
        for span in spans:
            cut.append(perm[k:k + len(span)])
            k += len(span)
        nulls.append(search(cut)[0].max() / nwin)
    nulls = np.array(nulls)
    print(f'    shuffled control (20 runs): best key per window mean {nulls.mean():.3f}, sd {nulls.std():.3f},'
          f' max {nulls.max():.3f}; real {order[0] / nwin:.3f}, z = {(order[0] / nwin - nulls.mean()) / nulls.std():.1f}')
