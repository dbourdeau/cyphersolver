"""Replay adapter for docs/_replay.py: key.tsv applied to the five transcriptions, compared with the readings. Clear words { } are left out."""
import re
from pathlib import Path
HERE = Path(__file__).resolve().parent
DOCS = ['168f246', '169f52', '169f97', '169f142', '170f228']
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': [f'transcription_{d}.txt' for d in DOCS], 'reading': [f'reading_{d}.md' for d in DOCS]}


def key():
    rows = [r.split('\t') for r in (HERE / 'key.tsv').read_text(encoding='utf-8').splitlines()[1:]]
    return {r[0]: r[1] for r in rows if len(r) > 1}


def lines(docs=DOCS):
    """(letter and leaf, line label, signs) with the clear words removed."""
    for d in docs:
        for ln in (HERE / f'transcription_{d}.txt').read_text(encoding='utf-8').splitlines():
            if re.match(r'f\d', ln):
                k, r = ln.split(' ', 1)
                yield d + ' ' + k.split('.')[0], k, re.sub(r'\{[^}]*\}', ' ', r).split()


def value(sign, k):
    v = k.get(sign)
    return None if v is None else '' if v == '-' else v


def mechanical():
    k = key(); out = {}
    for sec, _, s in lines():
        out.setdefault(sec, []).extend([(x, value(x, k))] for x in s)
    return list(out.items())


def reading():
    out = {}; have = {sec for sec, _, _ in lines()}
    for d in DOCS:
        for part in (HERE / f'reading_{d}.md').read_text(encoding='utf-8').split('## f. ')[1:]:
            lab, body = part.split('\n', 1); sec = d + ' f' + lab.strip()
            if sec in have: out[sec] = re.sub(r'\[<[^\]]*>\]', '[...]', re.sub(r'\{[^}]*\}', ' ', body))
    return out
