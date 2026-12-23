"""Replay adapter for docs/_replay.py: key.tsv applied to the five transcriptions, compared with the readings. Clear words { } are left out.
A name code has one value in key.tsv and the endings it takes in the sentences in the column `forms`; the reading's form is turned back into
the value before the comparison, so an ending is not a difference. A torn code counts as a sign without a value."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DOCS = ['307', '316', '350', '351', '352']
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': [f'transcription_{d}.txt' for d in DOCS], 'reading': [f'reading_{d}.md' for d in DOCS]}


def rows():
    return [r.split('\t') for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]


def key():
    return {r[0]: r[1] for r in rows()}


def forms():
    """{form in the text: key value}, longest first."""
    f = {x: r[1] for r in rows() if r[2] for x in r[2].split('|') if x != r[1]}
    return sorted(f.items(), key=lambda x: -len(x[0]))


def bare(t):
    return re.sub(r'\^.*', '', t).rstrip('?')


def lines(docs=DOCS):
    """(letter and view, line label, signs) with the clear words and the word strokes removed."""
    for d in docs:
        for ln in (HERE / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
            k, r = ln.split(' ', 1)
            yield d + ' ' + k.split('.')[0], k, [t for t in re.sub(r'\{[^}]*\}', ' ', r).split() if t != '|']


def value(sign, k):
    if len(bare(sign)) == 3 and sign.endswith('?'): return None
    v = k.get(bare(sign))
    return None if v is None else '' if v == '-' else v.replace(' ', '')


def mechanical():
    """One section a letter, since words run over from page to page. The signature of no. 352 (814 920 460) is left out, as in the count."""
    k = key(); out = {}
    for sec, lab, s in lines():
        if lab != 'v863.24': out.setdefault(sec.split()[0], []).extend([(bare(x), value(x, k))] for x in s)
    return list(out.items())


def reading():
    out = {}; val = {}
    for f, v in forms(): val[f] = v.replace(' ', '')
    for r in rows():
        if ' ' in r[1]: val[r[1]] = r[1].replace(' ', '')
    pat = re.compile(r'\b(' + '|'.join(sorted(map(re.escape, val), key=len, reverse=True)) + r')\b')
    for d in DOCS:
        t = (HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('## View ', 1)[1]
        t = re.sub(r'(?m)^(## View )?\d+$', ' ', t); t = re.sub(r'\{[^}]*\}', ' ', t)
        t = t.replace('[Principe]', '[...]').replace('[814] Haga', ' ')
        out[d] = pat.sub(lambda m: val[m[1]], t)
    return out
