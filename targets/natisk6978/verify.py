"""Rebuild the NATISK table from the annotations and read the unglossed tape."""
import csv
import json
import random
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent


def rows(name):
    with (HERE / name).open() as f:
        return list(csv.DictReader(f, delimiter='\t'))


def assignments(glosses):
    seen = defaultdict(set)
    for row in glosses:
        for code, letter in zip(row['pairs'].split(), row['reading'].replace(' ', ''), strict=True):
            seen[code].add(letter)
    return {c: next(iter(v)) for c, v in seen.items() if len(v) == 1}


opening, closing = rows('anchors.tsv'), rows('holdout.tsv')
initial = assignments(opening)
combined = assignments(opening + closing)
key = combined | initial
stored = json.loads((HERE / 'key.json').read_text())
assert initial == stored['training'] and key == stored['after_holdout']
predictions = [(initial.get(c), p) for row in closing for c, p in
               zip(row['pairs'].split(), row['reading'].replace(' ', ''), strict=True)]
assert (len(predictions), sum(c == p for c, p in predictions)) == (45, 36)

lines = {(r['page'], r['line']): r['transcribed_visible_groups'].split() for r in rows('transcription.tsv')}
first = lines['73', '2']
first = first[first.index('...') + 1:]
last = lines['74', '1'][:2]
middle = [c for line in range(3, 11) for c in lines['73', str(line)] if c != '...']
blind = (HERE / 'second_transcription.txt').read_text().split()
assert first + middle + last == blind and len(blind) == 98

# Only the two explicit replacements are collapsed. The standalone 4 is retained.
parts = ' '.join(first[-2:] + middle + last)
parts = parts.replace('90964 :: 90965', '90965').replace('580919 2 :: 58091', '58091')
digits = ''.join(c for c in parts.split() if c.isdigit())
assert digits.startswith('62')  # Final already-glossed и in положении.
codes = [digits[i:i + 2] for i in range(2, len(digits), 2)]
literal = ''.join(key.get(c, '?') for c in codes)
record = rows('decoded_pairs.tsv')
assert len(codes) == len(record) == 214
for i, (c, row) in enumerate(zip(codes, record, strict=True)):
    assert (int(row['index']), row['pair'], row['train-only'], row['train-plus-holdout']) == (
        i, c, initial.get(c, '?'), key.get(c, '?'))
spans = rows('word_spans.tsv')
last_end = 0
for word in spans:
    start, end = int(word['start']), int(word['end'])
    assert last_end <= start < end and literal[start:end] == word['literal']
    last_end = end
assert len(spans) == 17
# Keep the code frequencies and lengths of the annotated closing lines fixed.
rng = random.Random(6978)
maximum = 0
for _ in range(1000):
    score = 0
    for row in closing:
        shuffled = row['pairs'].split()
        rng.shuffle(shuffled)
        score += sum(initial.get(c) == p for c, p in zip(shuffled, row['reading'].replace(' ', ''), strict=True))
    maximum = max(maximum, score)
assert maximum < 36
print(f'{len(blind)} tape tokens agree, {len(codes)} slots, {len(spans)} exact words; closing gloss 36/45, shuffle maximum {maximum}/45')
