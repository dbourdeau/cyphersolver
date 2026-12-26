"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against the words between ⟦ ⟧ in texts/reading.md.
The cipher does not divide words. The two numbers cut by the binding have no value here (None): the reading has them in [ ]."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # works under python -I too
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'texts/reading.md'}
def mechanical():
    k = decode.key()
    return [('18 June 1742', [[(t, k.get(t))] for L in decode.lines() for t in L])]
def reading():
    s = open(os.path.join(HERE, 'texts/reading.md'), encoding='utf-8').read()
    return {'18 June 1742': ' '.join(re.findall(r'⟦([^⟧]*)⟧', '\n'.join(l for l in s.splitlines() if not l.startswith('#'))))}
