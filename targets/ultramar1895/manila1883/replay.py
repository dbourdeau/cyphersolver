"""Adapter for docs/_replay.py: key.tsv on transcription.txt against the words between ⟦ ⟧ in reading.md."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
OPEN = {'1271'}   # the key has "enero" (Galende), but the sense is not clear: left open in the reading


def mechanical():
    return [(d, [[(n, None if n in OPEN else v) for n, v, _ in x] for kind, x in items if kind == 'word']) for d, _, items in decode.docs()]


def reading():
    out = {}
    with open(os.path.join(HERE, 'reading.md'), encoding='utf-8') as f:
        for block in f.read().split('\n## ')[1:]:
            out[block.split()[0]] = ' '.join(re.findall(r'⟦(.*?)⟧', block))
    return out
