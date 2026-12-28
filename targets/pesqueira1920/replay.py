"""Adapter for docs/_replay.py: the MASTUERZO transposition (decode.py) on transcription.txt against reading.md.
A transposition has no letter values, so each unit is a letter of the key's output and its value is itself;
'?' and '.' (a letter of an irregular block, a lost group) have no value. Padding (runs of X) is left out."""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import decode
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'decode.py', 'transcription': 'transcription.txt', 'reading': 'reading.md'}


def mechanical():
    out = []
    for k, G in decode.messages().items():
        t = re.sub(r'X{3,}', '', ''.join(decode.decode(k, G))).rstrip('X?.')
        out.append((k, [[(c, None if c in '?.' else c.lower()) for c in t]]))
    return out


def reading():
    R, k = {}, None
    for l in open(os.path.join(HERE, 'reading.md'), encoding='utf-8').read().splitlines():
        if l.startswith('## '): k = l[3:].split()[0]; R[k] = ''
        elif k and l.strip(): R[k] += ' ' + l
    return R
