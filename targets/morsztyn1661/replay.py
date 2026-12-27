"""Adapter for docs/_replay.py: key/key.tsv applied to transcription/R7518.txt, against reading/reading_lines.txt.
One two-digit group (with its mark) is one unit. The runs carry no word division, so words are counted over the reading."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key/key.tsv', 'transcription': 'transcription/R7518.txt', 'reading': 'reading/reading_lines.txt'}


def _key():
    k = {}
    for l in list(open(os.path.join(HERE, 'key', 'key.tsv'), encoding='utf8'))[1:]:
        n, v, b = l.rstrip('\n').split('\t'); k[n] = v
    return k


def mechanical():
    k = _key(); out = []
    for l in open(os.path.join(HERE, 'transcription', 'R7518.txt'), encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        run, groups, _ = l.rstrip('\n').split('|')
        units = [(t.rstrip('?'), k.get(t.rstrip('?'))) for t in groups.split()]
        out.append((run, [units]))
    return out


def reading():
    out = {}
    for l in open(os.path.join(HERE, 'reading', 'reading_lines.txt'), encoding='utf8'):
        if l.startswith('#') or ':' not in l: continue
        lab, txt = l.split(':', 1); out[lab.strip()] = txt
    return out
