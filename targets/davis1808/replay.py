"""Replay adapter for docs/_replay.py: key.tsv applied to the four transcriptions, compared with the readings. Clear words { } are left out."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DOCS = ['1806-07', '1808', '1809', '1810']
DIVIDED = True
SOURCES = {'key': 'key.tsv', 'transcription': [f'transcription_{d}.txt' for d in DOCS], 'reading': [f'reading_{d}.md' for d in DOCS]}


def rows():
    return [r.split('\t') for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]


def key(every=False):
    """Values from a decipherment of the time (G) and one shown by a letter enclosed in clear (E); with every=True also the placed values (P, O), which the readings put in [ ]."""
    return {r[0]: r[1] for r in rows() if every or r[2] in 'GE'}


def split(word):
    """1445-1492-831's -> (['1445', '1492', '831'], mark after the word)"""
    m = re.match(r"^([\d-]+?)-?(//|'s|s|x|ip)?$", word)
    return m[1].split('-'), m[2] or ''


def ending(mark, stem):
    stem = stem.rstrip(']')
    return {'': '', '//': 's', 's': 's', "'s": 's', 'ip': 'ip', 'x': 'd' if stem.endswith('e') else 'ed'}[mark]


def lines(docs=DOCS):
    """(text and frame, line label, code words) with the clear words removed."""
    for d in docs:
        for ln in (HERE / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
            if re.match(r'f\d', ln):
                k, r = ln.split(' ', 1)
                yield d + ' ' + k.split('.')[0], k, re.sub(r'\{[^}]*\}', ' ', r).split()


def units(word, k):
    g, mark = split(word)
    u = [(x, k.get(x)) for x in g]
    return u + ([(mark, ending(mark, u[-1][1] or ''))] if mark else [])


def mechanical():
    k = key(every=True); out = {}
    for sec, _, s in lines():
        out.setdefault(sec, []).extend(units(w, k) for w in s)
    return list(out.items())


def reading():
    out = {}
    for d in DOCS:
        for part in (HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('## f. ')[1:]:
            lab, body = part.split('\n', 1); out[d + ' f' + lab.strip()] = re.sub(r'\{[^}]*\}', ' ', body)
    return out
