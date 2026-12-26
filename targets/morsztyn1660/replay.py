"""Adapter for docs/_replay.py: key/key.tsv applied to transcription/R7517.txt, against reading/reading_lines.txt.
One two-digit group (with its mark) is one unit. Nulls (00-21) give no letters and are left out. Person numbers
have no key value (open codes). The runs carry no word division, so words are counted over the reading."""
import os
HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'key/key.tsv', 'transcription': 'transcription/R7517.txt', 'reading': 'reading/reading_lines.txt'}


def _key():
    k = {}
    for l in list(open(os.path.join(HERE, 'key', 'key.tsv'), encoding='utf8'))[1:]:
        n, v, b = l.rstrip('\n').split('\t'); k[n] = v
    return k


def mechanical():
    k = _key(); out = []
    for l in open(os.path.join(HERE, 'transcription', 'R7517.txt'), encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        run, _, groups = l.rstrip('\n').split('|')
        units = [(t, k[t] or None) for t in groups.split() if k.get(t) != '(null)']
        out.append((run, [units]))
    return out


def reading():
    out = {}
    for l in open(os.path.join(HERE, 'reading', 'reading_lines.txt'), encoding='utf8'):
        if l.startswith('#') or ':' not in l: continue
        lab, txt = l.split(':', 1); out[lab.strip()] = txt
    return out
