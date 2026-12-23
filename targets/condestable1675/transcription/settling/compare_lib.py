"""Compare two blind readers page by page under SETTLE_RULE_bare.md rule 2. Usage: compare.py A.tsv B.tsv OUT.tsv"""
import re, sys, difflib
EQ = {'j': 'f', 'to': '10', 'b': '6', '#paren': 'l', '2d': 'id'}
def norm(t):
    inter = t.startswith('\\') and t.endswith('/')
    if inter: t = t[1:-1]
    t = t.replace('?', '').replace('^', '')
    t = EQ.get(t, t)
    return ('\\' + t + '/') if inter else t
def load(p):
    d = {}
    for l in open(p, encoding='utf-8'):
        f = l.rstrip('\n').split('\t')
        if len(f) < 4 or not f[2].strip().isdigit(): continue
        s = re.sub(r'\{[^}]*\}', ' ', f[3])
        toks = [x for x in s.split() if x.replace('?', '') not in ('', ',', '.', ':', ';')]
        for i, t in enumerate(toks):
            d.setdefault(f[0].lstrip('0') + f[1], []).append((int(f[2]), i + 1, t, norm(t)))
    return d
