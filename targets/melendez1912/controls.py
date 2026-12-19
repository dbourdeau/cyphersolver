"""Conditional key permutations. Preserve run boundaries and paired numbers."""
import gzip
import json
from pathlib import Path
import random

SEED, DRAWS = 20261214, 10_000


def scores(text, lex):
    # Two independent optimal segmentations, skipping unmatched positions.
    sq, covered = [0], [0]
    for end in range(1, len(text) + 1):
        a, b = sq[-1], covered[-1]
        for length in range(3, min(16, end) + 1):
            start = end - length
            if text[start:end] in lex:
                a = max(a, sq[start] + length**2)
                if length >= 4:
                    b = max(b, covered[start] + length)
        sq.append(a)
        covered.append(b)
    return sq[-1], covered[-1]


def compare(runs, key, partitions, lexicon):
    with gzip.open(lexicon, 'rt', encoding='utf-8') as f:
        lex = {w.lower() for w in json.load(f) if len(w) >= 2 and w.isalpha()}

    def score(mapping):
        pairs = [scores(''.join(mapping.get(t, '?') for t in run), lex) for run in runs]
        return tuple(map(sum, zip(*pairs)))

    real = score(key)
    rng = random.Random(SEED)
    maxima, ge = [0, 0], [0, 0]
    for _ in range(DRAWS):
        trial = dict(key)
        for partition in partitions:
            values = [value for value, group in partition]
            rng.shuffle(values)
            for value, (_, group) in zip(values, partition):
                for code in group:
                    trial[code] = value
        for i, val in enumerate(score(trial)):
            maxima[i] = max(maxima[i], val)
            ge[i] += val >= real[i]
    print(f'lexicon={len(lex)} seed={SEED} shuffles={DRAWS}')
    for i, label in enumerate(('squared lengths (3–16)', 'covered letters (4–16)')):
        print(f'{label}: observed {real[i]}, max shuffle {maxima[i]}, ties or better {ge[i]}')
    return real, maxima, ge


if __name__ == '__main__':
    from replay import rows, runs, KEY
    lexicon = Path(__file__).resolve().parents[2] / 'lang/lexicons/es.json.gz'
    pairs = [(v, [a.rstrip('?'), b.rstrip('?')]) for v, a, b in rows if v.isalpha()]
    assert len(pairs) == 30
    for masked in (False, True):
        print('68 and 84 masked' if masked else 'Combined alphabets')
        trial_runs = [[('?' if masked and t in ('68', '84') else t) for t in r] for r in runs]
        compare(trial_runs, KEY, [pairs], lexicon)
