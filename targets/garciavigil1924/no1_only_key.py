"""A stricter held-out test: the key implied by the solver's output on no. 1 alone, applied unaided to no. 79.

    python no1_only_key.py            print the result and the shuffle baseline
    python no1_only_key.py --check    exit 1 unless the figures are those given in NOTES.md

The idea is from Brice Dudout's review of this folder (27 Dec 2026). keyvote.py's held-out test votes each key from the
aligned words, and the alignment was made with all three messages in view. Here the key comes from the ciphertext-only
solver's raw output on no. 1 (solver/no1_LAM1.out, one letter per number of solver/runs/no1_vals.txt), with no hand
finishing: each number gets the letter the solver gave it most often (no number ties). That key is applied to no. 79,
which the solver never saw, and its letters are compared with the aligned letters of no. 79 (aligned.txt), counting
only numbers that also occur in no. 1 and carry a letter in the intended word (extra numbers and the lost number are
left out). Baseline: the same key with its letters shuffled among its numbers, 2,000 times (seed 1). Standard library.
"""
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

import keyvote

HERE = Path(__file__).parent
EXPECT = (180, 222)
SHUFFLES, SEED = 2000, 1


def solver_key():
    vals = (HERE / 'solver/runs/no1_vals.txt').read_text().split()
    plain = (HERE / 'solver/no1_LAM1.out').read_text().split('\n')[1].strip()
    assert len(vals) == len(plain), (len(vals), len(plain))
    votes = defaultdict(Counter)
    for v, ch in zip(vals, plain):
        votes[v][ch] += 1
    key = {}
    for v, c in votes.items():
        top = c.most_common(2)
        assert len(top) == 1 or top[0][1] > top[1][1], ('tie', v, dict(c))
        key[v] = top[0][0]
    return key


def score(key, pairs):
    return sum(key[v] == ch for v, ch in pairs)


def main():
    key = solver_key()
    pairs = [(v, ch) for m, v, ch, d in keyvote.letters() if m == 'no79' and ch != '_' and v != '??' and v in key]
    ok = score(key, pairs)
    rng = random.Random(SEED)
    nums, lets = list(key), list(key.values())
    base = []
    for _ in range(SHUFFLES):
        rng.shuffle(lets)
        base.append(score(dict(zip(nums, lets)), pairs))
    print(f'key from the solver output on no. 1 alone: {len(key)} numbers')
    print(f'applied to no. 79: {ok} of {len(pairs)} aligned letters ({100 * ok / len(pairs):.1f}%)')
    print(f'{SHUFFLES} shuffles of its letters (seed {SEED}): mean {sum(base) / len(base):.1f}, '
          f'max {max(base)}, none reaching {ok}: {max(base) < ok}')
    return (ok, len(pairs))


if __name__ == '__main__':
    got = main()
    if '--check' in sys.argv:
        print('as in NOTES.md:', got == EXPECT)
        sys.exit(0 if got == EXPECT else 1)
