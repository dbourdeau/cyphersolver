"""Adapter for docs/_replay.py: Müller's POYA table (key.tsv, 13 signs) applied to the nine cipher groups of PO, 23 Oct 1889.

Each group between spaces is one cipher word. The heading Po. and the signature B. are outside the replay. Every sign of
the notice has a value in the table. `python3 targets/figaro1889po/replay.py` also checks notices/5884/decryption.tsv.
"""
import csv
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'notices/5884/transcription.txt', 'reading': 'notices/5884/reading.txt'}
LABEL = '5884'
SPAN = re.compile('⟦([^⟦⟧]+)⟧')


def key():
    with (HERE / 'key.tsv').open(encoding='utf-8', newline='') as f:
        return {r['sign']: (r['value'] or None) for r in csv.DictReader(f, delimiter='\t')}


def groups():
    text = (HERE / SOURCES['transcription']).read_text(encoding='utf-8')
    return [(n, g) for n, line in enumerate(text.splitlines(), 1) for g in SPAN.findall(line)]


def mechanical():
    k = key()
    return [(LABEL, [[(s, k.get(s)) for s in g] for _, g in groups()])]


def reading():
    return {LABEL: (HERE / SOURCES['reading']).read_text(encoding='utf-8')}


def verify():
    k = key()
    out = ['line\tcipher\tkey_output']
    for n, g in groups():
        out.append(f'{n}\t{g}\t' + ''.join(k.get(s) or '?' for s in g))
    p = HERE / 'notices/5884/decryption.tsv'
    if '--write' in __import__('sys').argv:
        p.write_text('\n'.join(out) + '\n', encoding='utf-8', newline='\n')
    assert p.read_text(encoding='utf-8').splitlines() == out, 'decryption.tsv'
    total = sum(len(g) for _, g in groups())
    print(f'{total} signs, all with a key value; output', ' '.join(o.split('\t')[2] for o in out[1:]))


if __name__ == '__main__':
    verify()
