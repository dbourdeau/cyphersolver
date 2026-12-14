"""Compare the opening layouts without the last five plaintext rows."""
from functools import lru_cache
from itertools import combinations
import json
from math import log10

import numpy as np

from check_layout import LETTERS, model
from check_order import training
from replay import decrypt, groups, pack, streams, text


def main():
    order = json.loads(text('key.json'))['order']
    data = groups('transcription.txt')
    left = data['initialM']
    assert len(left) == 70
    _, copies = streams()['opening']
    tail = ''.join(k if f == '?' else f for f, k in zip(copies['F'], copies['K'], strict=True))[540:]
    probs = model(''.join(training()))

    @lru_cache(maxsize=None)
    def score_row(row):
        # Marginalize absent letters. Each observed symbol is scored against a uniform alphabet.
        weights = np.array(1.)
        for j, ch in enumerate(row):
            ctx = row[max(0, j-3):j+1]
            p = probs[len(ctx)-1][tuple(LETTERS[c] for c in ctx)]
            weights = weights[..., None] * p
            if j >= 3:
                weights = weights.sum(axis=0)
        return log10(weights.sum()) + (len(row)-row.count('?')) * log10(26)

    def test(omit):
        kept = [g for i, g in enumerate(left, 1) if i not in omit]
        ct = pack(kept + ['?']*(135-len(kept)))
        grid = decrypt(ct[:540] + tail, order)
        return sum(score_row(grid[i:i+27]) for i in range(0, 540, 27))

    base = test(())
    for n in (1, 2):
        ranked = sorted((test(drop)-base, drop) for drop in combinations(range(1,71), n))
        print(len(ranked), 'layouts, largest gains in log10 units', [(d, round(s, 2)) for s, d in ranked[:-6:-1]])
        if n == 1:
            best_single = ranked[-1][0]
    assert ranked[-1][0] > best_single and all(34 <= i <= 38 for i in ranked[-1][1])
    opened = decrypt(streams()['opening'][0], order)
    assert opened[637:640] == 'msk' and opened[662:667] == 'tolko'
    print('Cells 638–640 and 663–667:', opened[637:640], opened[662:667])


if __name__ == '__main__':
    main()
