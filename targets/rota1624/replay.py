"""Adapter for docs/_replay.py: decode.py's key applied to transcription.txt, against reading.txt, the letter as one run.

The decode rule is decode.py's: a two-digit group with no mark is a letter (decode.py's table L, which includes the
plausible 20 = n and 70 = o); a group with a tick (') or a bar (^), code 64, and a group after a prefix letter g, c or m
are code numbers with no value; a single sign is a word (q che, t non, p per, p' però, z se, & et) or, when decode.py
has no value for it ({x} {n} {r} {pt} {~}, and the prefixes g c m), an open code. A letter group decode.py does not list
is open too. Clear text is kept only to anchor the alignment. reading.txt runs in paragraphs that do not follow the
leaf's lines, so the letter is one run; its Conventions paragraph is left out. In reading.txt [34] (with or without its
tick, and with its prefix letter: g[34]) and the unread signs {x} etc. are holes. The cipher letters run into clear
letters without word division, so words are counted over the reading.
"""
import os, re, io

HERE = os.path.dirname(os.path.abspath(__file__))
DIVIDED = False
POLYPHONY = {}
SOURCES = {'key': 'decode.py (L, S)', 'transcription': 'transcription.txt', 'reading': 'reading.txt'}


def _tables():
    src = open(os.path.join(HERE, 'decode.py'), encoding='utf8').read()
    ns = {}
    exec(src[src.index('L = {'):src.index('n = dict(')], ns)                    # the letter and sign tables
    exec(re.search(r"^CODES = .*$", src, re.M).group(), ns)                     # CODES and PFX
    return ns['L'], ns['S'], ns['CODES'], ns['PFX']


def mechanical():
    L, S, CODES, PFX = _tables()
    word = []
    for line in io.open(os.path.join(HERE, SOURCES['transcription']), encoding='utf-8'):
        if line.startswith('#'):
            continue
        after_pfx = False
        for tok in line.split():
            m = re.fullmatch(r"(\d\d)(['^]?)", tok)
            s = re.fullmatch(r"\{(.+)\}", tok)
            if m:
                g, mark = m.groups()
                if mark or g in CODES or after_pfx:
                    word.append((tok, None))
                else:
                    word.append((g, L.get(g)))
            elif s:
                word.append(('{%s}' % s.group(1), S.get(s.group(1))))
            else:
                word.append((None, tok))
            after_pfx = bool(s and s.group(1) in PFX)
    return [('f233r', [word])]


def reading():
    t = io.open(os.path.join(HERE, SOURCES['reading']), encoding='utf-8').read().split('Conventions:')[0]
    t = re.sub(r"\b[gcm]?\[\d+['’]?\]", ' # ', t)
    t = re.sub(r"\{[^}]*\}", ' # ', t)
    return {'f233r': ' '.join(t.split())}
