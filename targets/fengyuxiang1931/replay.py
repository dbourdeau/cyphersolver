"""Replay adapter for docs/_replay.py: the six worked examples of 馮玉祥密電譯法 (one code = one character)."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import decode as D  # noqa: E402

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    grids, ex = D.load()
    return [('EX ' + e['n'], [[(e['code'], D.decode(e['code'], grids[e['grid']], e['grid'], e['marks']))]]) for e in ex]


def reading():
    out = {}
    for line in open(os.path.join(H, 'reading.md'), encoding='utf-8'):
        m = re.match(r'EX (\d+): (\S+)', line)
        if m:
            out['EX ' + m.group(1)] = m.group(2)
    return out
