"""Replay of the working key on the 399 groups of c. 592r (issue #2171), and the adapter for docs/_replay.py:
key.tsv applied to ciphertext.txt, compared with the lines of reading_it.md.
Run from the repository root: python targets/mediceo457_592r/replay.py  (grade counts)
                              python docs/_replay.py mediceo457_592r    (comparison with the reading)"""
import pathlib
import re
from collections import Counter

HERE = pathlib.Path(__file__).resolve().parent
DIVIDED = False          # the cipher marks no word division
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'ciphertext.txt', 'reading': 'reading_it.md'}


def _key():
    key = {}
    for l in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines():
        if l and not l.startswith('#') and not l.startswith('sign'):
            s, v, g = l.split('\t')
            key[s] = (v, g)
    return key


def _lines():
    for l in (HERE / 'ciphertext.txt').read_text(encoding='utf-8').splitlines():
        if l.strip() and not l.startswith('#'):
            label, *groups = l.split()
            yield label, groups


def mechanical():
    key = _key()
    value = {'∅': '', '?': None}
    return [(label, [[(g, value.get(key[g][0], key[g][0]))] for g in groups]) for label, groups in _lines()]


def reading():
    out = {}
    for l in (HERE / 'reading_it.md').read_text(encoding='utf-8').splitlines():
        m = re.match(r'(\d\.\d)\s+(.*)$', l)
        if m:
            out[m.group(1)] = m.group(2)
    return out


if __name__ == '__main__':
    key = _key()
    groups = [g for _, gs in _lines() for g in gs]
    missing = [g for g in groups if g not in key]
    c = Counter(key[g][1] for g in groups if g in key)
    nulls = sum(1 for g in groups if key.get(g, ('',))[0] == '∅')
    opn = sum(1 for g in groups if key.get(g, ('',))[0] == '?')
    print(len(groups), 'groups;', len(missing), 'without a value;', 'grades', dict(c), '; proposed nulls', nulls,
          '; open', opn)
