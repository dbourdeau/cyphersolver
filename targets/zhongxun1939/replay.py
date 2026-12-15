"""Replay adapter for docs/_replay.py: the two printed received telegrams of the 1939 training text
(EX 1B, method M1, and EX 2B, method M2); one four-digit group = one character."""
import os, re, sys
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
import decode as D  # noqa: E402

DIVIDED = True
POLYPHONY = {}
SOURCES = {'key': 'key.json', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    k, ex, plain, tw = D.load()
    out = []
    for e, got, _text, _s, _t in D.run(k, ex, plain, tw):
        if e['dir'] == 'decrypt':
            out.append(('EX ' + e['n'], [[(c, tw.get(g))] for c, g in zip(e['groups'], got)]))
    return out


def reading():
    out = {}
    for line in open(os.path.join(H, 'reading.md'), encoding='utf-8'):
        m = re.match(r'EX (\w+): (\S+)', line)
        if m:
            out['EX ' + m.group(1)] = ' '.join(m.group(2))
    return out
