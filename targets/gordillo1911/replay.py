"""Adapter for docs/_replay.py: key.tsv on transcriptions/t1 to t4 against the cipher words of texts/*_reading.md.
The numbers run on, so words are counted over the words of the reading; {word} there is a word restored by sense."""
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': ['transcriptions/t%d.txt' % n for n in (1, 2, 3, 4)],
           'reading': ['texts/t%d_reading.md' % n for n in (1, 2, 3, 4)]}


def lines(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [l for l in f.read().splitlines() if l.strip() and l[0] != '#']


def mechanical():
    key = dict(l.split('\t')[:2] for l in lines('key.tsv')[1:])
    return [('t%d' % n, [[(g, key.get(g)) for g in l.split()] for l in lines('transcriptions/t%d.txt' % n) if l[0] != '['])
            for n in (1, 2, 3, 4)]


def reading():
    out = {}
    for n in (1, 2, 3, 4):
        text = ' '.join(l for l in lines('texts/t%d_reading.md' % n) if not l.startswith('⟦ ⟧'))
        out['t%d' % n] = ' '.join(a or '[%s]' % b for a, b in re.findall(r'⟦([^⟧]*)⟧|[{⟨]([^}⟩]*)[}⟩]', text))
    return out
