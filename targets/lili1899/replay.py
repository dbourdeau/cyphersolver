"""Adapter for docs/_replay.py: the shift of the month applied to notices.txt, against reading.txt.

The key gives two values for each printed letter: s places back (the usual direction) and s places on, because in some
notices the writer moves a letter either way. Here a letter gets the forward value only where the reading has exactly
that letter; in every other case it gets the backward value. So the test is: is every letter of the reading one of the
two values of the key, or marked with [ ]? scripts/check.py tests the key itself, without the readings."""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'scripts'))
sys.dont_write_bytecode = True
from decode import A, load, mv, plain

DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key.tsv', 'transcription': 'notices.txt', 'reading': 'reading.txt'}


def values(cipher, text, s):
    c = [x for x in cipher.lower() if x in A]
    t = plain(text)
    same = len(t) == len(c)
    return [(f'{x}{s}', mv(x, s) if same and t[i] == mv(x, s) else mv(x, -s)) for i, x in enumerate(c)]


def mechanical():
    out = []
    for n in load():
        words = []
        for w in n['W']:
            if '=' in w and w[0] != '#':
                words.append(values(*w.split('='), int(n['s'])))
            elif any(c.isalnum() for c in w):
                words.append([(None, w.lstrip('#').replace('_', ' '))])   # printed in clear
        out.append((n['id'], words))
    return out


def reading():
    return dict(l.split('\t') for l in (HERE / 'reading.txt').read_text(encoding='utf-8').replace('œ', 'oe').splitlines() if l.strip())
