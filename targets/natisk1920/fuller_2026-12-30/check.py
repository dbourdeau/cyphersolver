"""Check the fuller readings: every word of readings.md without a bracket must stand, in order, in the key output.

    python targets/natisk1920/fuller_2026-12-30/check.py

The key is frozen/key.json with the two values of table_additions.tsv. The figures come from ../replay.py (sources).
They are cut into pairs by a fixed score: a pair with a value +1, a pair without one -0.3, a single figure -2.5."""
import csv
import importlib.util
import pathlib
import re

D = pathlib.Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('natisk_replay', D.parent / 'replay.py')
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
KEY = dict(R.KEY)
with (D / 'table_additions.tsv').open(encoding='utf-8') as f:
    KEY.update({r['pair']: r['value'] for r in csv.DictReader(f, delimiter='\t')})


def value(pair, doc):
    return KEY.get(f'{(int(pair) + R.SHIFT.get(doc, 0)) % 100:02d}') if pair.isdigit() and len(pair) == 2 else None


def cut(digits, doc):
    best, width = [0.0], [0]
    for e in range(1, len(digits) + 1):
        single = best[-1] - 2.5
        pair = best[-2] + (1.0 if value(digits[e - 2:e], doc) else -0.3) if e >= 2 else -1e9
        best.append(max(single, pair))
        width.append(2 if pair >= single else 1)
    e, out = len(digits), []
    while e:
        out.append(digits[e - width[e]:e])
        e -= width[e]
    return out[::-1]


def output(doc):
    runs = R.sources(doc)
    if doc == 6999:  # the rows after the 1920 pencil gloss
        runs = {k: runs[k] for k in ('2', '3')}
    return ''.join(value(p, doc) or '·' for s in runs.values() for p in cut(s, doc) if len(p) == 2)


texts, doc = {}, None
for line in (D / 'readings.md').read_text(encoding='utf-8').splitlines():
    if line.startswith('### '):
        doc = int(line[4:8])
    elif doc and line.startswith('> '):
        texts[doc] = texts.get(doc, '') + ' ' + line[2:]
for doc, text in texts.items():
    raw, at, good, total = output(doc), 0, 0, 0
    for word in re.sub(r'\[… \d+\]', '[…]', text).split():
        letters = re.sub('[^а-яё]', '', word.lower()).replace('й', 'и').replace('ё', 'е')
        if not letters and '…' not in word:
            continue
        total += 1
        if '[' in word or ']' in word:
            continue
        found = raw.find(letters, at)
        assert found >= 0, (doc, word)
        at, good = found + len(letters), good + 1
    print(f'{doc}: {good} of {total} words stand in the key output as printed')
