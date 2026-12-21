"""Adapter for docs/_replay.py: key.tsv + key-hand.tsv + key-11296.tsv applied to aligned.txt, against reading.md.

The cipher runs on without word division; the words of aligned.txt are the transcriber's. One unit per page side,
because reading.md is continuous prose. Clear passages (italics in reading.md) are left out on both sides.
"""
import os, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import decode as D

DIVIDED = True
SOURCES = {'key': '../acciaiuoli1513/key.tsv + key-hand.tsv + key-11296.tsv', 'transcription': 'aligned.txt',
           'reading': 'reading.md'}
POLYPHONY = {}
CODE = {'#2': 'Papa', '#4': 'Cristianissimo', '#6': 'Inghilterra', '#20': 'Svizzeri'}


def _key():
    key = D.keys()
    for kind, d in D.load(HERE / 'key-11296.tsv').items():
        key.setdefault(kind, {}).update(d)
    return key


def mechanical():
    key, pages, cont = _key(), {}, False
    for line in (HERE / 'aligned.txt').read_text(encoding='utf-8').splitlines():
        if not line.strip() or line.startswith('#'):
            continue
        label, rest = line.split(' ', 1)
        words = pages.setdefault(label[:2], [])
        for p in (x.strip() for x in rest.split(' / ')):
            runs_on = p.endswith('+')
            toks = []
            for t in p.rstrip('+ ').split():
                if t.startswith('='):
                    break
                toks.append(t)
            units = [(t, '' if t == 'Λ°' else CODE.get(t) or D.value(t, key) or None) for t in toks]   # Λ° is a null in Gabbrielli's key
            if cont and words:
                words[-1] += units
            else:
                words.append(units)
            cont = runs_on
    return list(pages.items())


def reading():
    out, page = {}, None
    for line in (HERE / 'reading.md').read_text(encoding='utf-8').splitlines():
        m = re.match(r'## c\. (1v|2r|2v)', line)
        if m:
            page = m.group(1); out[page] = ''
        elif page:
            out[page] += ' ' + line
    for p, t in out.items():
        t = re.sub(r'\*[^*]*\*', ' ', t)                      # clear passages
        t = re.sub(r'\[\.\.\.[^\]]*\]', ' [...] ', t)         # sized or described holes
        out[p] = t.replace('{', '').replace('}', '').replace('[?', '[')
    return out
