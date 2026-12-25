"""Adapter for docs/_replay.py: the transcriptions under key.tsv (decode.py) against the cipher parts (between the brackets ⟦ ⟧) of the
*_reading.md files. The code does not mark word division; the words are those of the *_words.tsv files, so the figures can be compared
with count.py. A number that stands for a phrase is one word."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['A_transcription.txt', 'B_transcription.txt'], 'reading': ['A_reading.md', 'B_reading.md']}


def mechanical():
    return [(x, [part for part, _ in _c.words(x)]) for x in 'AB']


def reading():
    out = {}
    for x in 'AB':
        with open(os.path.join(HERE, x + '_reading.md'), encoding='utf-8') as f:
            s = f.read()
        body = '\n'.join(l for l in s.splitlines() if not l.startswith('#'))
        out[x] = ' '.join(re.findall('⟦(.*?)⟧', body, re.S))
    return out
