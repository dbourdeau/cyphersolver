"""Fixed log-count sensitivity check. See SCORING.md for scope and limits."""
import csv
import math
import random

import numpy as np

from sweep import HERE, N, PRINTED, canon


def main():
    with (HERE / 'slater_index.tsv').open(encoding='utf-8') as f:
        book = {int(n): w for n, w in csv.reader(f, delimiter='\t') if n.isdigit()} | PRINTED
    with (HERE / 'count_1w_top20000.tsv').open(encoding='utf-8') as f:
        counts = {w: int(c) for w, c in csv.reader(f, delimiter='\t')}
    floor = min(counts.values())
    with (HERE / 'key.tsv').open(encoding='utf-8') as f:
        rows = csv.DictReader((s for s in f if not s.startswith('#')), delimiter='\t')
        codes = [int(r['code_number']) for r in rows if r['read'] != 'doubtful']
    assert codes == [23283, 13803, 20782, 2473, 21333, 20384, 640]
    weights = np.zeros(N, dtype=np.int64)
    for n, word in book.items():
        weights[n-1] = round(1e6 * math.log(counts.get(canon(word), floor) / floor))
    offsets = np.arange(N)

    def score(numbers):
        return weights[(np.array(numbers)[:, None] - offsets - 1) % N].sum(axis=0)

    scores = score(codes)
    for k in [-970, 970, *map(int, np.flatnonzero(scores == scores.max()))]:
        words = [book.get((c-k-1) % N + 1, '?') for c in codes]
        print(f'K={k} (mod {N}) score={scores[k]/1e6:.6f} '
              f'rank={1 + np.sum(scores > scores[k])} tied={np.sum(scores == scores[k])}',
              *words)
    rng = random.Random(1891)
    hits = sum(int(score(rng.sample(range(1, N+1), len(codes))).max() >= scores[-970])
               for _ in range(499))
    print(f'Control maxima at or above -970: {hits}/499')


if __name__ == '__main__':
    main()
