"""Replay each message line and count the two explicitly unresolved tokens."""
import csv
import json
from pathlib import Path

root = Path(__file__).resolve().parent
key = json.loads((root / 'key.json').read_text())
assert len(key) == len(set(key.values())) == 10
with (root / 'transcription.tsv').open() as f:
    rows = list(csv.reader(f, delimiter='\t'))
with (root / 'decryption.tsv').open() as f:
    decryption = list(csv.DictReader(f, delimiter='\t'))
excluded = {'J', 'O?6ll6'}
total = reserved = read = reserved_read = 0
for (part, line), row in zip(rows, decryption, strict=True):
    assert (part, line) == (row['section'], row['as_transcribed'])
    words = line.split()
    literal = ' '.join(''.join(key.get(c, c.lower()) for c in w) for w in words)
    assert literal == row['literal']
    n = sum(w not in excluded for w in words)
    total += len(words)
    read += n
    if part != 'fit':
        reserved += len(words)
        reserved_read += n
assert (read, total, reserved_read, reserved) == (66, 68, 43, 45)
saved = json.loads((root / 'reserve_result.json').read_text())
winner = saved['top10'][0][0]
assert saved['distinct_optima'] == 1 and saved['restarts'] == 200
assert dict(zip('012345689R', winner, strict=True)) == key
print(f'{read}/{total} tokens; {reserved_read}/{reserved} reserved. Reserve search agrees on all ten signs.')
