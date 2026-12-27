"""Adapter for docs/_replay.py: the square and key word of decode.py on transcription.txt against the cipher part of
reading.md. The groups run on, so words are counted over the words of the reading; the struck group is left out."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def lines(name):
    with open(os.path.join(HERE, name), encoding='utf-8') as f:
        return [l for l in f.read().splitlines() if l.strip() and l[0] != '#']


def mechanical():
    groups = [g for l in lines('transcription.txt') for g in l.split() if g[0] != '[']
    return [('telegram', [[(c, p.lower()) for c, p in zip(g, decode.decipher(g))] for g in groups])]


def reading():
    return {'telegram': ' '.join(re.findall(r'⟦([^⟧]*)⟧', ' '.join(lines('reading.md'))))}
