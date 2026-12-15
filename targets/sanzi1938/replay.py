"""Replay adapter for docs/_replay.py: the three worked examples of the 1938 三字密碼.

The cipher side of each example (page, table, 電晶, 電鑰) is turned back into the plain telegraph code by
decode.py (quotient from the 商數表, times the divisor, plus the remainder); each resulting four-digit group is one
unit and one word, valued by the standard telegraph code (targets/sunyatsen/tw.csv). The reading is reading.md,
one character per group.
"""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import decode as D  # noqa: E402

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    key, ex, tw = D.load()
    out = []
    for e in ex:
        groups, _text = D.plain(D.quotient(e, key), key['divisor'], e['remainder'], tw)
        out.append(('EX ' + e['n'], [[(g, tw.get(g))] for g in groups]))
    return out


def reading():
    res = {}
    for line in open(os.path.join(H, 'reading.md'), encoding='utf-8'):
        m = re.match(r'EX (\d+): (\S+)', line)
        if m:
            res['EX ' + m.group(1)] = ' '.join(m.group(2))
    return res
