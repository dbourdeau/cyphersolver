"""Adapter for docs/_replay.py: the three-grid pigpen key applied to cipher.txt, against texts/f39v_reading.md.

The decode rule is decode.py's: a shape is its grid letter (plain a-i, '.' k-s, ':' t-z, u = v), '|' a word gap,
'?' a sign with no value (an open code). The reading gives the cipher in italics (*...*) inside a paraphrase of the
clear letter, in the order of the letter, not of cipher.txt: run A ("want of intelligence"), the glossed words
("advise", "enemyes campe nor the towne", the three glossed lines at the end of cipher.txt), run CD (lines C and D,
"whe|ther" split over the line) and run FGH (line F, written last in cipher.txt, then G and H). Only the italic text
is compared; [...] in it is an unread hole. The cipher marks word gaps, so words are counted over cipher words.
"""
import os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from decode import KEY  # noqa: E402
sys.path.pop(0)

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'decode.py (three-grid pigpen, texts/key.md)', 'transcription': 'cipher.txt',
           'reading': 'texts/f39v_reading.md'}
RUNS = [('A', ['A']), ('gloss', ['advise', 'enemyes', 'campe nor the towne']), ('CD', ['C', 'D']),
        ('FGH', ['F', 'G', 'H'])]


def _lines():
    out = {}
    for line in open(os.path.join(HERE, SOURCES['transcription']), encoding='utf8'):
        if line.startswith('#') or not line.strip():
            continue
        head, _, rest = line.rstrip('\r\n').partition('  ')
        out[head.strip()] = rest.split()
    return out


def mechanical():
    L, out = _lines(), []
    for label, heads in RUNS:
        words = []
        for h in heads:
            w = []
            for t in L[h] + ['|']:
                if t == '|':
                    if w:
                        words.append(w)
                    w = []
                else:
                    w.append((t, KEY.get(t)))
        out.append((label, words))
    return out


def reading():
    text = open(os.path.join(HERE, SOURCES['reading']), encoding='utf8').read()
    text = text.split('\n## Reading of f. 39v', 1)[1].split('\nThe rest of f. 39v', 1)[0]
    it = [re.sub(r'\s+', ' ', s) for s in re.findall(r'\*([^*]+)\*', text.replace('**', ''))]
    # A; advise; enemyes campe nor the towne; C-D; F-G-H
    return {'A': it[0], 'gloss': it[1] + ' ' + it[2], 'CD': it[3], 'FGH': it[4]}
