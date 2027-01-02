"""Adapter for docs/_replay.py: key A on transcription.txt against the words between ⟦ ⟧ in reading.md."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    return [(d, [[(n, v) for n, v, _ in x] for k, x in items if k == 'word']) for d, _, items in decode.docs()]


def reading():
    with open(os.path.join(HERE, 'reading.md'), encoding='utf-8') as f:
        return {b.split()[0]: ' '.join(re.findall(r'⟦(.*?)⟧', b)) for b in f.read().split('\n## ')[1:]}
