"""Tokenise transcribed cipher groups into signs. A sign is: a run of digits (one number sign), or one letter.
Doubt marks: [X|Y] -> first reading; {X^Y?} -> top reading X. '/' (line break), spaces, hyphens, '+' are separators."""
import re, csv, sys
def clean(g):
    g = re.sub(r'\[([^|\]]*)\|[^\]]*\]', r'\1', g)
    g = re.sub(r'\{([^\^}]*)\^[^}]*\}', r'\1', g)
    return g
def signs(g):
    return re.findall(r'\d+|[A-ZÑ?]', clean(g).upper())
def load(path):
    rows = []
    with open(path, encoding='utf-8') as f:
        for r in csv.reader(f, delimiter='\t'):
            if not r or r[0] == 'id' or r[0].startswith('#'): continue
            rows.append(r)
    return rows

import unicodedata
def norm_plain(t):
    """Slip text -> upper-case letters only. [x|y] -> x; [word] (faint) -> word; bracketed notes with 'struck' dropped;
    accents removed except that Ñ stays Ñ."""
    t = re.sub(r'\[[^\]]*struck[^\]]*\]', '', t)
    t = re.sub(r'\[([^|\]]*)\|[^\]]*\]', r'\1', t)
    t = t.replace('[', '').replace(']', '')
    out = []
    for ch in t.upper():
        if ch == 'Ñ': out.append('Ñ'); continue
        d = unicodedata.normalize('NFD', ch)[0]
        if 'A' <= d <= 'Z': out.append(d)
    return ''.join(out)
def load_slips(path):
    d = {}
    for r in load(path):
        if r[0] == 'image': continue
        d[(r[0], r[1])] = r[2]
    return d
