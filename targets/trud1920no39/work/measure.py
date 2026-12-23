"""The single test of 22 Dec 2026, paths adapted to the repository. python3 targets/trud1920no39/work/measure.py

Digits after "tretij" are paired; a run ends at a group closing in two or more zeros (decoupe.txt). The published TRUD
table is tried at every shift, and against 2,000 tables with their values shuffled, each at its own best shift."""
import importlib.util
import random
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('trud_replay', HERE.parent.parent / 'trud1920' / 'replay.py')
r = importlib.util.module_from_spec(spec)
spec.loader.exec_module(r)
groups = [g for line in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines()
          if not line.startswith('#') for g in line.split()]
runs, cur = [], ''
for g in groups:
    m = re.fullmatch(r'(\d*?)(0{2,})', g)
    if m:
        cur += m[1]
        runs.append(cur + '0' * (len(cur) % 2))
        cur = ''
    else:
        cur += g
if cur:
    runs.append(cur)
pairs = [r.split_pairs(x) for x in runs]
score = r.language_score()


def by_shift(table):
    return sorted(((sum(score(''.join(r.value(p, k, table) for p in q)) for q in pairs), k) for k in range(100)),
                  reverse=True)


real = by_shift(r.TABLE)
rng = random.Random(39)
best = []
for _ in range(2000):
    v = list(r.TABLE.values())
    rng.shuffle(v)
    best.append(by_shift(dict(zip(r.TABLE, v)))[0][0])
print('best shifts:', [(round(a, 1), k) for a, k in real[:3]])
print('shuffled tables at least as good:', sum(b >= real[0][0] for b in best), 'of 2000; best', round(max(best), 1))
