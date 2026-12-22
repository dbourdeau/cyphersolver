"""Adapter for docs/_replay.py: the Playfair squares in key.txt, key_O4.txt and key_W2.txt applied digraph by digraph to the four
messages of transcription.txt (O1, O2, O4, W2), against the marked texts in reading.md (each message with its own square, playfair.KEYS). A unit is a cipher digraph and its value the two plaintext
letters; the odd last letter of O2 has no value (an open unit). The groups of five do not mark word division."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # works under python -I too
import playfair
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.txt, key_O4.txt, key_W2.txt', 'transcription': 'transcription.txt', 'reading': 'reading.md'}
POLYPHONY = {}
def mechanical():
    return [(lab, [[u] for u in playfair.digraphs(ct, lab)]) for lab, ct in playfair.messages()]
def reading():
    s = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read(); out = {}
    for lab in ('O1', 'O2', 'O4', 'W2'):
        t = s.split('<!-- replay %s -->' % lab)[1].split('<!-- /replay -->')[0]; out[lab] = ' '.join(t.split())
    return out
