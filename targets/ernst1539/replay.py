"""Adapter for docs/_replay.py: the settled signs (decode.py) under key.tsv, against the cipher words of reading.md.

The writer leaves gaps between the words. A word in [ ] is known only from the note of the time and is passed as a hole.
A doubtful word, [?word], is compared with the shape used for it, that of copy 1."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import count as _c, decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key.tsv'], 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def mechanical():
    out = {}
    for r, (_, c) in zip(_d.table('copies.tsv'), _c.words()):
        s = r['copy 1'].split()
        out.setdefault(r['place'].split('.')[0], []).append([('-'.join(s), None)] if c == 'open' else [(x, _d.value(x)) for x in s])
    return list(out.items())


def reading():
    out = {}
    for r, (w, c) in zip(_d.table('copies.tsv'), _c.words()):
        out.setdefault(r['place'].split('.')[0], []).append({'image': w, 'context': '[%s]' % w, 'open': '[...]'}[c])
    return {k: ' '.join(v) for k, v in out.items()}
