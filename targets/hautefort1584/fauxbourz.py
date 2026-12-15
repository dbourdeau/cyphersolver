"""Reproduce the two occurrences across the turn of folio 161."""
import csv
import gzip
import json
from collections import Counter
from pathlib import Path
import sys

base = Path.cwd()
sys.path.insert(0, str(base))
from hooks import HOOKS, VALUES

key = json.loads(Path('key_hand1_v3.json').read_text())
streams = {}
for path in sorted(base.glob('f1*/lines.tsv')):
    stream = []
    for row in csv.DictReader(path.open(), delimiter='\t'):
        for j, sign in enumerate(row['signs'].split(), 1):
            loc = path.parent.name, row['line'], j
            literal = key.get(sign, '?')
            proposed = VALUES[HOOKS[loc]['form']] if sign == 'v' else literal
            stream.append((loc, sign, literal, proposed))
    streams[path.parent.name] = stream

hits = []
for name, stream in streams.items():
    for i in range(len(stream)-8):
        segment = stream[i:i+9]
        if ''.join(t[2] for t in segment[:8]) == 'fauxbour':
            hits.append(segment)
            print(segment[0][0], segment[-1][0], ' '.join(t[1] for t in segment),
                  ''.join(t[2] for t in segment), ''.join(t[3] for t in segment))
assert len(hits) == 2
assert [i for i,(a,b) in enumerate(zip(*hits),1) if a[1] != b[1]] == [7]
assert all(''.join(t[3] for t in h)=='fauxbourz' for h in hits)
excluded = {t[0] for h in hits for t in h}
counts = Counter(t[1] for stream in streams.values() for t in stream if t[0] not in excluded)
print('Outside both occurrences', [(s,counts[s]) for s in 'b 4 X 7 1 P r O'.split()])
for name, stream in streams.items():
    for i,(loc, sign, _, _) in enumerate(stream):
        if loc not in excluded and sign=='v' and HOOKS[loc]['form']=='steep':
            print(loc, ''.join(t[3] for t in stream[max(0,i-8):i+1]))
with gzip.open('../../lang/lexicons/fr.json.gz') as f:
    print('Lexicon', sorted(w for w in json.load(f) if w.startswith('fauxb')))
