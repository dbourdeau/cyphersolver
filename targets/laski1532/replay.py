"""Adapter for docs/_replay.py: transcription.txt under key.tsv, against reading.md.

The writer leaves gaps between the words, so words are counted over cipher words. Letters in ( ) in the reading write out an abbreviation and are not
compared; a word in ⟨ ⟩ was left out by the writer. Figures in clear are left out on both sides."""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode as _d
sys.path.remove(HERE)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': ['key.tsv'], 'transcription': ['transcription.txt'], 'reading': ['reading.md']}


def mechanical():
    k, line = _d.key(), []
    for _, signs in _d.items():
        w = []
        for t in _d.tokens(signs):
            if t == '<x>':
                continue
            for s in _d.shapes(t)[0].split():
                w.append((s, k.get(s)))
        line.append(w)
    return [('letter', line)]


def reading():
    with open(os.path.join(HERE, 'reading.md'), encoding='utf-8') as f:
        t = ''.join(l for l in f if l[0] != '#')
    return {'letter': re.sub(r'⟨[^⟩]*⟩|\([^)]*\)|\d+\.?', '', t).replace('[?', '[').replace('ex Transilv[', 'exTransilv[')}
