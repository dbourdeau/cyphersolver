"""Adapter for docs/_replay.py: key.tsv on transcription.txt against the words between ⟦ ⟧ in reading.md."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    k = decode.load_key()
    return [(d, [[(x, k.get(x)) for x in ps] for _, ps in ws]) for d, _, ws, _ in decode.docs()]


def reading():
    return {b.split()[0]: ' '.join(re.findall(r'⟦(.*?)⟧', b)) for b in decode.text('reading.md').split('\n## ')[1:]}
