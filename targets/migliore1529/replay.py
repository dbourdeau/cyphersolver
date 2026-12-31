"""Key replay for migliore1529: key.tsv over transcription.txt (word division of words.tsv), compared with reading.md (docs/_replay.py)."""
import re
from decode import docs, rows, text, value

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    R = rows('words.tsv')
    return [(d, [[(u, value(u)) for u in r['cipher'].split() if value(u) != ''] for r in R if r['document'] == d and r['status'] != 'null'])
            for d in docs()]


def reading():
    parts = re.split(r'^## .*$', text('reading.md'), flags=re.M)[1:]
    return {d: ' '.join(re.findall(r'[*][*](.*?)[*][*]', p, re.S)).replace('[?]', '[..]') for d, p in zip(docs(), parts)}
