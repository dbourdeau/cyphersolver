"""Replay adapter for docs/_replay.py: key.tsv applied to transcription.txt, compared with the reading files. Clear words { } are left out.
Names have several forms in key.tsv (with or without the article); the form is the one alignment.tsv uses, and only a form listed in key.tsv is allowed.
Values of class U (worked out from use) and P (from the print of 1865) are given as "no value": the reading marks those words as holes."""
import re
import unicodedata
from pathlib import Path
HERE = Path(__file__).resolve().parent
DIVIDED = False
POLYPHONY = {}
LETTERS = ('0211', '0212', '0220')
SOURCES = {'key': 'key.tsv', 'transcription': ['transcription.txt'], 'reading': ['reading_%s.md' % d for d in LETTERS]}
START = {'205r': '0211', '209r': '0212', '356r': '0220'}


def fold(s):
    return re.sub(r'[^a-z]', '', unicodedata.normalize('NFKD', s.lower())).replace('v', 'u').replace('j', 'i')


def table(name):
    rows = [r.split('\t') for r in (HERE / name).read_text(encoding='utf-8').splitlines()]
    return [dict(zip(rows[0], r + [''] * (len(rows[0]) - len(r)))) for r in rows[1:]]


def key(classes='TG'):
    return {r['sign']: r['value'] for r in table('key.tsv') if r['source'] in classes}


def lines():
    """(line label, signs) with the clear words removed."""
    for ln in (HERE / 'transcription.txt').read_text(encoding='utf-8').splitlines():
        if ln[:1].isdigit():
            k, r = ln.split(' ', 1)
            yield k, re.sub(r'\{[^}]*\}', ' ', r).split()


def values(signs, k, want=''):
    """The values of the signs; for a name the listed form that spells the word of the reading."""
    outs = [('', [])]
    for s in signs:
        v = k.get(s)
        outs = [(a + fold('' if x in (None, '-') else x), b + [x]) for a, b in outs for x in (v.split('|') if v else [None])]
    hit = [b for a, b in outs if a == want]
    return hit[0] if hit else outs[0][1]


def _rows():
    n = {}
    for r in table('alignment.tsv'):
        if r['signs']:
            n[r['line']] = n.get(r['line'], 0) + 1
            yield 'f. %s word %d' % (r['line'], n[r['line']]), r


def mechanical():
    """Word by word: alignment.tsv says which signs belong to which word (count_words.py checks that its signs are those of
    transcription.txt and its words those of the reading files, both in order)."""
    k = key(); out = []
    for lab, r in _rows():
        sg = r['signs'].split()
        out.append((lab, [[(s, '' if x == '-' else x) for s, x in zip(sg, values(sg, k, fold(r['reading'])))]]))
    return out


def reading():
    return {lab: re.sub(r'\[\d+\]', '[...]', r['reading']) for lab, r in _rows()}
