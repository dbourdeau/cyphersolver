"""Adapter for docs/_replay.py: key.tsv applied to transcription.txt, against the words between ⟦ ⟧ in texts/reading.md.
A unit is a two-figure number. The cipher does not divide words. LL is not used in this text."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)  # works under python -I too
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription.txt', 'reading': 'texts/reading.md'}
def mechanical():
    k = decode.key()
    return [('30 April 1879', [[(t, k.get(t))] for t, _ in decode.signs()])]
def reading():
    s = open(os.path.join(HERE, 'texts/reading.md'), encoding='utf-8').read()
    body = '\n'.join(l for l in s.splitlines() if not l.startswith('#'))
    return {'30 April 1879': ' '.join(re.findall(r'⟦([^⟧]*)⟧', body))}
