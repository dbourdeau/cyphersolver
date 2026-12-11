"""Replay selected No. 34 groups with the published Magdeburg alphabet."""
import csv
from pathlib import Path

here=Path(__file__).resolve().parent
with (here.parents[1]/'key.tsv').open() as source:
    key={r['cipher']:r['plain'] for r in csv.DictReader((l for l in source if not l.startswith('#')),delimiter='\t')}
assert len(key)==24
with (here/'examples.tsv').open() as source:
    rows=list(csv.DictReader(source,delimiter='\t'))
for row in rows:
    actual=' '.join(''.join(key[g.lower()] for g in word) for word in row['original'].split())
    assert actual==row['literal'],row
assert len(rows)==9 and {r['folio'] for r in rows}=={'208r','208v'}
print('Nine selected comparisons across both sides of cipher f. 208 replayed.')
