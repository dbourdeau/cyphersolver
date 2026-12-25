"""Adapter for docs/_replay.py: the frozen key (key.tsv) applied to the 129-sign stretch of cipher.txt (cipher line 24
sign 12 to line 25 sign 59, as decode.py counts signs), against the marked text in reading.md (between the
<!-- replay --> comments). Each cipher sign is a unit. The "//" strokes are not word division, so words are counted over
the words of the reading. Word signs xo and mm have only their first letter in the frozen key (t, o); the reading marks
the rest ("t[hat]", "o[f]"). Line 24 signs 57 (XO) and 44 (name sign) have no value in the frozen key.
The stretch is replayed in two pieces, cut after its third sign: g8 tt 8 = "but", then xo = "t[hat]" and the rest. Without
the cut the edit-distance aligner breaks a tie by giving sign 8 (t) to "that", and "but" looks like an unmarked insertion
(24 Dec 2026). For the same reason the word sign xo, t[hat] in the reading, is given to the replay as [that], marked
whole: the aligner would else match its t to the last letter. No sign, value or word is changed."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'cipher.txt', 'reading': 'reading.md'}
POLYPHONY = {}
START, END = (24, 12), (25, 59)


def _key():
    k = {}
    for row in open(os.path.join(HERE, 'key.tsv'), encoding='utf-8').read().splitlines()[1:]:
        f = row.split('\t')
        if len(f) < 8:
            continue
        if f[1] != '-':
            k[f[0]] = '' if f[1] == 'null' else f[1]
    return k


def _stretch():
    signs = []
    for line in open(os.path.join(HERE, 'cipher.txt'), encoding='utf-8').read().splitlines():
        m = re.match(r'(\d+): (.*)', line)
        if not m:
            continue
        n = 0
        for t in m[2].replace('{', '').replace('}', '').split():
            if t in ('//', '(', ')'):
                continue
            n += 1
            signs.append((int(m[1]), n, t.replace('[?]', '') or '?'))
    i0 = next(i for i, s in enumerate(signs) if s[:2] == START)
    i1 = next(i for i, s in enumerate(signs) if s[:2] == END)
    return [t for _, _, t in signs[i0:i1 + 1]]


A, B = 'sp531085 line 24, first word', 'sp531085 lines 24-25, the rest'


def mechanical():
    k = _key()
    u = [(t, k.get(t) or None) for t in _stretch()]
    return [(A, [u[:3]]), (B, [u[3:]])]


def reading():
    s = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    w = s.split('<!-- replay -->')[1].split('<!-- /replay -->')[0].split()
    return {A: w[0], B: ' '.join(['[that]'] + w[2:])}
# AI-checked; no person has checked this by hand.
