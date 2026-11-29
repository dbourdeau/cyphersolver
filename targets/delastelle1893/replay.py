"""Adapter for docs/_replay.py: key.tsv (alphabet and the two groupings) applied to frozen/transcription.txt, against
the two sentences of reading.md. A trifid has no sign-to-letter units: each decoded plaintext position is a unit
(labelled S1.n / S2.n) and its value is the letter the two rounds give. The cipher marks word division with "+",
so words are counted over cipher words."""
import os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, 'scripts'))
import delastelle as D

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'frozen/transcription.txt (= transcription.txt)', 'reading': 'reading.md'}


def mechanical():
    T = D.load(); A, G1, G2 = D.load_key(); out = []
    for tag, name in (('S1', 'DEFI_S1'), ('S2', 'DEFI_S2')):
        p = D.dec(D.dec(T[name], A, G2), A, G1); words, cur = [], []
        for i, ch in enumerate(p):
            if ch == '+':
                if cur: words.append(cur); cur = []
            else:
                cur.append(('%s.%d' % (tag, i + 1), ch.lower()))
        if cur: words.append(cur)
        out.append((tag, words))
    return out


def reading():
    s = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read().split('\n')
    sent = [l for l in s if l and not l.startswith(('#', 'Count', 'Decoded', 'cipher', 'sentences', 'There', 'The text'))]
    first = next(l for l in sent if l.startswith('Edgard'))
    second = next(l for l in sent if l.startswith('La cryptographie'))
    return {'S1': first.replace("'", ' ').replace('*', ''), 'S2': second.replace("'", ' ').replace('*', '')}
