"""Adapter for docs/_replay.py: the key of each letter (decode.py: the published sheet, with the values that other letters
give) applied to the transcription, against the coded words of the *_reading.md files. The code does not mark word
division; the words are the ones of the *_words.txt files, so the figures can be compared with count.py. Marks are applied
as in count.py (x plural, h last letter dropped). 115 is United States.

The reading takes the words the key does not spell from the clerk's clear copy, in [ ]. Where such a word holds a group
with no value in the key, the key does not read it, so there is nothing to compare: its groups are passed as one open unit
and the word as a hole. Where every group has a value but the spelling is off, the word is passed as it stands, marked."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c, decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['../armstrong/key972.js', 'values_972.tsv'], 'transcription': [x + '_transcription.txt' for x in _d.LETTERS],
           'reading': [x + '_reading.md' for x in _d.LETTERS]}


def key(x):
    return {n: _c.value(n, v) for n, (v, _) in _d.key(x).items()}


def has_open(g, k):
    return any(n not in k for n, _, _ in g)


def mechanical():
    out = []
    for x in _d.LETTERS:
        k = key(x)
        out.append((x, [[('-'.join(n + m for n, m, _ in g), None)] if has_open(g, k) else
                        [(n + m, _c.spelled(k[n], m)) for n, m, _ in g] for _, g in _c.words(x)]))
    return out


def reading():
    out = {}
    for x in _d.LETTERS:
        k = key(x)
        txt = open(os.path.join(HERE, x + '_reading.md'), encoding='utf-8').read()
        body = '\n'.join(l for l in txt.splitlines() if not l.startswith('#'))
        holes = iter([has_open(g, k) for w, g in _c.words(x) if not _c.read(w, g, k)])   # one per bracket, count.py --check
        out[x] = re.sub(r'\[[^\]]*\]', lambda m: '[...]' if next(holes) else m[0], ' '.join(re.findall(r'⟦(.*?)⟧', body, re.S)))
    return out
