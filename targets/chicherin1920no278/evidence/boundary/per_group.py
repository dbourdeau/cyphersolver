"""Descriptive sensitivity for groups searched one-by-one."""
from collections import Counter
import random
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from placements import load_fit, load_anchors, profile, WIDTH

baseline, to_plain, lo, hi, default, groups = load_fit()
expected, _ = load_anchors({to_plain[i] for i in range(default[0], hi)})
rng = random.Random(6216278)
obs = [max(x[0] for x in profile(g, to_plain, lo, hi, expected)) for g in groups]
counts = [Counter() for _ in groups]
for i in range(499):
    for g, c in zip(groups, counts):
        shuffle = ''.join(rng.sample(list(g), len(g)))
        c[max(x[0] for x in profile(shuffle, to_plain, lo, hi, expected))] += 1
for i, (o, c) in enumerate(zip(obs, counts), 74):
    print(f'Group {i}: observed {o}; shuffled maxima {dict(sorted(c.items()))}; p_empirical = {(1+sum(n for val,n in c.items() if val>=o))/500:.3f}')
for pos in (396,397,413,437):
    cells = {}
    for j, char in enumerate(groups[1]):
        k = to_plain[pos - 1 + j]
        p, col = divmod(k, WIDTH)
        vals = list(baseline[p * WIDTH:(p+1)*WIDTH])
        vals[col] = char
        cells[p + 1] = ''.join(vals)
    print(pos, cells)
