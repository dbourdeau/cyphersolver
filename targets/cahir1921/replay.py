"""Adapter for docs/_replay.py: the Playfair square in key.txt applied digraph by digraph to the message in transcription.txt,
against the marked text in reading.md. A unit is a cipher digraph and its value the two plaintext letters; the pair that holds the
letter lost in the copy (?) and the odd last letter have no value (open units).
The groups of five do not mark word division."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works under python -I too
import playfair
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.txt', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
POLYPHONY = {}
def mechanical():
    return [(lab, [[u] for u in playfair.digraphs(ct)]) for lab, ct in playfair.messages()]
def reading():
    s = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    return {lab: ' '.join(s.split('<!-- replay %s -->' % lab)[1].split('<!-- /replay -->')[0].split()) for lab in ('O4',)}
