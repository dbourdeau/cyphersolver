"""Replay the printed rows and word divisions, and identify reserve-only signs."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent
key = json.loads((root/'key.json').read_text())
assert len(set(key.values())) == len(key) == 20
printed = [line.split('\t') for line in (root/'transcription.tsv').read_text().splitlines() if line.startswith('P')]
with (root/'decryption.tsv').open() as f:
    literal_rows = list(csv.DictReader(f, delimiter='\t'))
for (line, numbers), r in zip(printed, literal_rows, strict=True):
    assert (line, numbers) == (r['line'], r['numbers'])
    assert r['literal'] == ''.join(key[k] for k in numbers.split())
with (root/'words.tsv').open() as f:
    words = list(csv.DictReader(f, delimiter='\t'))
figures = [k for _,s in printed for k in s.split()]
assert figures == [k for r in words for k in r['numbers'].split()]
assert all(''.join(key[k] for k in r['numbers'].split()) == r['literal'] for r in words)
n = sum(len(s.split()) for _,s in printed[:4])
assert len(figures) == 135 and n == 89 and set(figures[n:]) - set(figures[:n]) == {'41'}
assert figures[n:].count('41') == 2 and len(words) == 22
assert [r['literal'] for r in words if '[' in r['normalized']] == ['acceptaltaltaltatot']
print('135 matching positions; split 89/46; 44 reserve positions use a training sign; one marked lexical repair.')
