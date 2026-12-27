"""Adapter for docs/_replay.py: key.tsv on transcription.txt against reading.md. The cipher groups run words
together (QUEDIA, PORAQUI), so words are counted over the words of the reading. D has two values by a fixed rule:
Q before P, S elsewhere (decode.py)."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    out = []
    for n, g in decode.rows('transcription.txt'):
        for group in g.split():
            out.append([(c, p.lower()) for c, p in zip(group, decode.decipher(group))])
    return [('telegram', out)]


def reading():
    s = '\n'.join(l for l in open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read().splitlines()
                  if l[:1] not in '#>(' and l.strip())
    return {'telegram': re.sub(r'[{][^}]*[}]', ' ', s)}
