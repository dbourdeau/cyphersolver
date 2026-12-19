"""Adapter for docs/_replay.py: the DIX PAUL table (key.tsv, 17 signs) applied to the seven cipher groups of Jean X. Z.

Each group between spaces is one cipher word. The clear heading (Jean X. Z. ... par a.) is outside the replay.
A sign with an empty value in key.tsv (5 and o, '?' in Müller's table) or absent from it (s) has no key value: the
reading's letters there are conjecture and are bracketed. `python3 targets/figaro1876jean/replay.py` also checks
notices/5615/decryption.tsv against the key.
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'notices/5615/transcription.txt', 'reading': 'notices/5615/reading.txt'}
LABEL = '5615'
SPAN = re.compile('⟦([^⟦⟧]+)⟧')


def key():
    with (HERE / 'key.tsv').open(encoding='utf-8', newline='') as f:
        return {r['sign']: (r['value'] or None) for r in csv.DictReader(f, delimiter='\t')}


def groups():
    text = (HERE / SOURCES['transcription']).read_text(encoding='utf-8')
    return [(n, g) for n, line in enumerate(text.splitlines(), 1) for g in SPAN.findall(line)]


def mechanical():
    k = key()
    words = [[(s, k.get(s)) for s in g.lower()] for _, g in groups()]
    return [(LABEL, words)]


def reading():
    return {LABEL: (HERE / SOURCES['reading']).read_text(encoding='utf-8')}


def verify():
    k = key()
    rows = []
    for n, g in groups():
        rows.append((n, g, ''.join(k.get(s) or '?' for s in g.lower())))
    got = [l.split('\t')[:3] for l in (HERE / 'notices/5615/decryption.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    assert [[str(a), b, c] for a, b, c in rows] == got, 'decryption.tsv'
    open_signs = sum(1 for _, g in groups() for s in g.lower() if not k.get(s))
    total = sum(len(g) for _, g in groups())
    print(f'{total} signs, {total - open_signs} with a key value, {open_signs} without')


if __name__ == '__main__':
    verify()
