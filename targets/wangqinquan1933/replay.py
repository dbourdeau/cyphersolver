"""Replay adapter for docs/_replay.py: the ten worked examples of Wang Qinquan's 1933 proposal; each example's
cipher (one four-digit group) is deciphered with the written key and compared with the plain code written beside it."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import decode as D  # noqa: E402

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    grid, sub, adds, ex = D.load()
    return [('EX ' + e['n'], [[(e['cipher'], D.encipher(e, grid, sub, adds, inverse=True))]]) for e in ex]


def reading():
    out = {}
    for line in open(os.path.join(H, 'reading.md'), encoding='utf-8'):
        m = re.match(r'EX (\w+): (\S+)', line)
        if m:
            out['EX ' + m.group(1)] = m.group(2)
    return out
