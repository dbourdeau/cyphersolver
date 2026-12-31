"""Key replay: key.tsv over transcription.txt (cut into units by words.tsv), compared with the cipher words of reading.md (docs/_replay.py).
In reading.md the cipher words are bold; [ ] marks what the key does not give, [..] a hole."""
import re
from decode import docs, rows, text, KEY

DIVIDED = True
POLYPHONY = {'20': ['z']}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    R = rows('words.tsv')
    return [(d, [[(u, KEY.get(u)) for u in r['cipher'].split()] for r in R if r['document'] == d]) for d in docs()]


def reading():
    parts = re.split(r'^## .*$', text('reading.md'), flags=re.M)[1:]
    return {d: ' '.join(re.findall(r'[*][*](.*?)[*][*]', p, re.S)) for d, p in zip(docs(), parts)}
