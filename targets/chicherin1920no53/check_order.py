"""Test the complete order on each block against alternatives at the same width."""
from itertools import combinations
from pathlib import Path
import random
import sys

import numpy as np

from replay import continuation, decrypt, json_file, radio184, stream

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'stomoniakov1921'))
from verify_stomoniakov import build_kn_probs, load_frozen_wikipedia, translit_1921

def main():
    key = json_file('key.json')
    order = key['order']
    corpus = load_frozen_wikipedia()
    text = translit_1921(corpus[int(len(corpus) * 0.6):], 2026, False)
    _, probabilities = build_kn_probs(text, 4)
    log_prob = np.log(np.maximum(probabilities[4], 1e-12)).ravel()

    def score(plain):
        # The model has a 26-letter alphabet. Windows with unknown cells are skipped.
        total = 0.0
        count = 0
        for i in range(len(plain) - 3):
            letters = plain[i:i + 4]
            if '?' in letters:
                continue
            index = 0
            for letter in letters:
                index = index * 26 + ord(letter) - ord('a')
            total += log_prob[index]
            count += 1
        return total / count

    rng = random.Random(6242)
    blocks = [stream(block) for block in key['blocks']] + [continuation('page121.txt'), radio184()]
    trials = list(zip(blocks, [*key['indicators'], '75810 K1', '93945'], strict=True))
    trials.append((blocks[-1], '93945 A+B'))
    for ciphertext, indicator in trials:
        # Always reconstruct the whole rectangle, then exclude the printed speech in the last trial.
        def evaluate(permutation):
            plain = decrypt(ciphertext, permutation)
            return score(plain[:465] if indicator == '93945 A+B' else plain)

        fitted = evaluate(order)
        best_random = max(evaluate(rng.sample(order, len(order))) for _ in range(2000))
        swaps = []
        for i, j in combinations(range(len(order)), 2):
            alternative = order[:]
            alternative[i], alternative[j] = alternative[j], alternative[i]
            swaps.append(evaluate(alternative))
        assert fitted > max(best_random, max(swaps))
        print(f'{indicator}: {len(ciphertext)} input cells, fitted {fitted:.5f}, best of 2000 random '
              f'{best_random:.5f}, best of {len(swaps)} single swaps {max(swaps):.5f}')

if __name__ == '__main__':
    main()
