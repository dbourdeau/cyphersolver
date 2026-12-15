"""Enumerate both signs of every four-digit Gronsfeld key on the published blocks."""
from itertools import product
import sys
import numpy as np
from replay import ALPHABET, HERE, rows, shift

sys.path.insert(0, str(HERE.parents[1]))
from lang import lm


def best(cipher, model, keys):
    encoded = np.array([ALPHABET.index(c) for c in cipher])
    # Ñ stays a distinct letter in the cipher. The shared Spanish model folds it to n.
    scoring_ids = np.array([model.index['n' if c == 'Ñ' else c.lower()] for c in ALPHABET])
    best_score = -float('inf')
    best_key = None
    for batch in np.array_split(keys, 80):
        decoded = scoring_ids[(encoded + batch[:, np.arange(len(cipher)) % 4]) % 27]
        width = len(cipher) - model.order + 1
        indices = np.zeros((len(batch), width), dtype=np.int64)
        for i in range(model.order):
            indices = indices * model.A + decoded[:, i:i+width]
        scores = model.lp[indices].mean(axis=1)
        i = np.argmax(scores)
        if scores[i] > best_score:
            best_key, best_score = batch[i], scores[i]
    return best_key.tolist(), float(best_score)


if __name__ == '__main__':
    keys = np.array(list(product(range(10), repeat=4)))
    keys = np.concatenate((keys, -keys[1:]))
    model = lm.load('es-modern', order=4, spaces=False)
    block = {r['id']: r['groups'].replace(' ', '') for r in rows('groups.tsv')}
    # Modern Spanish written for the check, cut to the 105-letter comparison block.
    clear = ('CUANDOLLEGUENLOSPRIMEROSTRENESALACIUDADQUEREMOSSABERSITODOS'
             'LOSVIAJEROSRECIBIERONSUSMALETASYLOSBOLETOSDELVIAJEDEVUELTA')[:len(block['4438b'])]
    planted = [7, 2, 8, 4]
    encrypted = shift(clear, planted, -1)
    recovered, score = best(encrypted, model, keys)
    assert recovered == planted and shift(encrypted, recovered) == clear
    print(f'control {len(clear)} letters, recovered {recovered}, score {score:.3f}')
    for name, cipher in block.items():
        key, score = best(cipher, model, keys)
        print(name, key, round(score, 3), shift(cipher, key))
    rng = np.random.default_rng(1910)
    for i in range(5):
        scrambled = ''.join(rng.permutation(list(block['4438b'])))
        key, score = best(scrambled, model, keys)
        print('shuffled', i+1, key, round(score, 3))
