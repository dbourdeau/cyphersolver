"""Adapter for docs/_replay.py: key.tsv applied to transcription_1673-02-01.txt, against reading_1673-02-01.md.

The decode rule is decode.py's: indicators 6 and 3 switch the 10-32 range between Alphabets A and B; the ranges
33-55 (Alphabet C, indicator 5) and 56-77 (Alphabet D, indicator 9) are disjoint and decode wherever they occur;
the 20 three-digit codes take the glosses of the original letter (scans 0021R-0027L). Indicators carry no letter
and are left out. The transcription carries only the cipher runs (each with a short clear-text cue), so the
reading is compared over its cipher words only: the *italic* spans, nomenclator codes in *{braces}*. One label per
section of the reading. The cipher runs on without word division, so words are counted over the reading.
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
SOURCES = {'key': 'key.tsv', 'transcription': 'transcription_1673-02-01.txt', 'reading': 'reading_1673-02-01.md'}
POLYPHONY = {}
SECTIONS = [('0027R-0028L', ('27R', '28L')), ('0028R-0029L', ('28R', '29L')),
            ('0029R-0030L', ('29R', '30L')), ('0030R-0031R', ('30R', '31L', '31R'))]


def load_key():
    alph, nom = {}, {}
    for line in open(os.path.join(HERE, 'key.tsv'), encoding='utf8'):
        line = line.rstrip('\n')
        if not line or line.startswith('#') or line.startswith('alphabet\t'):
            continue
        a, code, value, kind = line.split('\t')[:4]
        if kind == 'nomenclator':
            nom[code.strip()] = value.strip()
        elif kind == 'letter':
            alph.setdefault(a.strip(), {})[code.strip()] = value.strip()
    return alph, nom


def mechanical():
    alph, nom = load_key()
    out = {label: [] for label, _ in SECTIONS}
    sec_of = {p: label for label, pages in SECTIONS for p in pages}
    state = '6'
    for raw in open(os.path.join(HERE, 'transcription_1673-02-01.txt'), encoding='utf8'):
        if not raw.strip() or raw.startswith('#'):
            continue
        rid, _cue, nums = [x.strip() for x in raw.split('|', 2)]
        word = []
        for t in [x for x in nums.replace(',', ' ').split() if x]:
            if t in ('6', '3'):
                state = t
                continue
            if t in ('5', '9'):
                continue
            v = nom.get(t) or alph['5'].get(t) or alph['9'].get(t) or alph[state].get(t)
            word.append((t, v))
        out[sec_of[rid[:3]]].append(word)
    return [(label, out[label]) for label, _ in SECTIONS]


def reading():
    txt = open(os.path.join(HERE, 'reading_1673-02-01.md'), encoding='utf8').read()
    parts = re.split(r'^## .*$', txt, flags=re.M)[1:]          # four sections, in the order of SECTIONS
    assert len(parts) == len(SECTIONS), len(parts)
    res = {}
    for (label, _), body in zip(SECTIONS, parts):
        spans = re.findall(r'\*([^*]+)\*', body)
        res[label] = ' '.join(s.replace('{', ' ').replace('}', ' ') for s in spans)
    return res
