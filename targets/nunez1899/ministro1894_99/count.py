"""Counts the bases in words.tsv, one line per telegram: T, N, W (tables), E (other ending), P (plain text), D (value not checked, counted as open; none left), O (open), all."""
import collections, pathlib, sys
f = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).with_name('words.tsv')
c = collections.OrderedDict()
for line in f.read_text(encoding='utf-8').splitlines():
    if line.startswith('#') or line.startswith('catalogue'): continue
    p = line.split('\t'); c.setdefault(p[0], collections.Counter())[p[4]] += 1
for k, v in c.items():
    n = sum(v.values()); print(k, *(f'{b} {v[b]}' for b in 'TNWEPDO'), f'known {n - v["O"] - v["D"]} of {n}')
