"""Adapter for docs/_replay.py: the transcriptions under key.tsv (decode.py) against the cipher parts (between the brackets ⟦ ⟧) of the
*_reading.md files. The code does not mark word division; the words are those of the *_words.tsv files, so the figures can be compared
with count.py. A number that stands for a phrase is one word.
C_reading.md prints *gecanonneert* as the book gives it, with [= ende] after it; count.py counts that word as not read, so its total is one lower."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': [x + '_transcription.txt' for x in 'ABCD'], 'reading': [x + '_reading.md' for x in 'ABCD']}


def mechanical():
    return [(x, [part for part, _ in _c.words(x)]) for x in 'ABCD']


def reading():
    out = {}
    for x in 'ABCD':
        with open(os.path.join(HERE, x + '_reading.md'), encoding='utf-8') as f:
            s = f.read()
        body = '\n'.join(l for l in s.splitlines() if not l.startswith('#'))
        out[x] = ' '.join(re.findall('⟦(.*?)⟧', body, re.S))
    return out
