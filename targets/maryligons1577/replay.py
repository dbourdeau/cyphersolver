"""Adapter for docs/_replay.py: the frozen key (key.tsv) applied to the 129-sign stretch of cipher.txt (cipher line 24
sign 12 to line 25 sign 59, as decode.py counts signs), against the marked text in reading.md (between the
<!-- replay --> comments). Each cipher sign is a unit. The "//" strokes are not word division, so words are counted over
the words of the reading. Word signs xo and mm have only their first letter in the frozen key (t, o); the reading marks
the rest ("t[hat]", "o[f]"). Line 24 signs 57 (XO) and 44 (name sign) have no value in the frozen key.
Known artefact (24 Dec 2026): the replay reports "but" (g8 tt) as one silent word. The cipher gives b u t (g8 tt 8) and
then t for "that" (xo); the edit-distance aligner breaks a tie by giving sign 8 to "that", so the t of "but" counts as
an unmarked insertion. Every unit is exact or marked (unmarked units 0); the word row is a tie in the aligner, not an
unmarked emendation."""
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


def mechanical():
    k = _key()
    return [('sp531085 lines 24-25', [[(t, k.get(t) or None)] for t in _stretch()])]


def reading():
    s = open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read()
    t = s.split('<!-- replay -->')[1].split('<!-- /replay -->')[0]
    return {'sp531085 lines 24-25': ' '.join(t.split())}
# AI-checked; no person has checked this by hand.
