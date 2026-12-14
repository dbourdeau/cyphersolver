"""Whole-ciphertext controls for a position permutation, using the ROSSIA evaluation model."""
from itertools import combinations
from importlib.util import module_from_spec, spec_from_file_location

import numpy as np

from replay import DOCS, HERE, decrypt, load_key, stream

spec = spec_from_file_location('rossia_replay', HERE.parent / 'rossia1920' / 'replay.py')
rossia = module_from_spec(spec)
spec.loader.exec_module(rossia)

def main():
    corpus = rossia.load_frozen_wikipedia()
    held_out = rossia.translit_1921(corpus[int(0.6 * len(corpus)):], seed=1900, with_punct=True)
    _, probabilities = rossia.build_kn_probs(held_out, 4)
    log_prob = np.log(probabilities[4].ravel())
    for doc in DOCS:
        key = load_key(doc)
        check(stream(key), key, log_prob)

def check(ciphertext, key, log_prob):
    order = key['order']
    actual = rossia.lp4(decrypt(ciphertext, order), log_prob)
    mean, sigma, maximum = rossia.random_baseline(ciphertext, order, int(key['indicator']), 2000, log_prob)
    assert actual > maximum
    scores = []
    for i, j in combinations(range(len(order)), 2):
        swapped = order.copy()
        swapped[i], swapped[j] = swapped[j], swapped[i]
        scores.append(rossia.lp4(decrypt(ciphertext, swapped), log_prob))
    assert actual > max(scores)
    print(f"{key['indicator']}: all {len(ciphertext)} cells, key score {actual:.4f}, "
          f"z {(actual-mean)/sigma:.2f} against 2,000 random orders, "
          f"best random {maximum:.4f}, best of {len(scores)} swaps {max(scores):.4f}")

if __name__ == '__main__':
    main()
