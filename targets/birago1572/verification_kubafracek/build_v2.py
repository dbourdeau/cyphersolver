#!/usr/bin/env python3
"""Write signs_v2/<doc>_signs.txt and signs_v2/<doc>_decryption.txt from the files of ../texts, unchanged themselves:
(1) every '#?' whose form was read becomes H (one bar) or # (two bars); (2) corrections.tsv is applied;
(3) decoding with ../decode.py and ../key.tsv plus key_additions.tsv.
Usage: python build_v2.py          write the files
       python build_v2.py --check  compare with the files on disk, exit 1 if different"""
import os, sys
import compare as C
sys.path.insert(0, os.path.join(C.HERE, '..'))
from decode import load_key, decode_line
from test_double_cross import forms, name, signs
OUT = os.path.join(C.HERE, 'signs_v2')
# Blind form found wrong on a second look at higher zoom: the first sign of the added line on f. 185r has two bars.
RECHECK = {('90', 'f185r.s6:B1', 1): '2'}
def rows(fn):
    for ln in open(os.path.join(C.HERE, fn), encoding='utf-8'):
        if ln.strip() and not ln.startswith('#') and not ln.startswith('code\t'): yield ln.rstrip('\n').split('\t')
def build():
    key = load_key(); key.update({r[0]: (r[1], r[2]) for r in rows('key_additions.tsv')})
    blind, late = forms(); corr = {}; res = {}
    for d, l, p, op, old, new, why in rows('corrections.tsv'): corr.setdefault((d, l), []).append((int(p), op, old, new))
    for no in ('71', '77', '82', '85', '86', '87', '90', '166'):
        d = name(no); f = dict(blind.get(no, {})); f.update(late.get(no, {})); L = {}; order = []
        for k, (l, i, c) in enumerate(signs(no)):
            if l not in L: L[l] = []; order.append(l)
            v = RECHECK.get((no, l, i), f.get(k)); L[l].append([{'1': 'H', '2': '#'}[v] if c == '#?' and v else c])
        for l in order:
            for p, op, old, new in corr.pop((d, l), []):
                cell = L[l][p - 1]
                if op == 'ins': cell += new.split(); continue
                o = [x[2] for x in signs(no) if x[0] == l][p - 1]; assert o == old, (d, l, p, o, old)
                cell[0:1] = new.split() if op == 'sub' else []
        lines = [(l, ' '.join(x for c in L[l] for x in c)) for l in order]
        res[d + '_signs.txt'] = ''.join('%s\t%s\n' % x for x in lines)
        res[d + '_decryption.txt'] = ''.join('%s\t%s\n' % (l, decode_line(c, key)) for l, c in lines)
    assert not corr, corr
    return res
if __name__ == '__main__':
    r = build(); bad = 0
    if '--check' in sys.argv:
        for f, t in r.items(): bad += open(os.path.join(OUT, f), encoding='utf-8').read() != t
        print('build_v2: %d files, %d different' % (len(r), bad)); sys.exit(bool(bad))
    os.makedirs(OUT, exist_ok=True)
    for f, t in r.items(): open(os.path.join(OUT, f), 'w', encoding='utf-8', newline='\n').write(t)
    left = {f: t.split().count('#?') for f, t in r.items() if '#?' in t.split()}
    print('written %d files; double crosses still without a form: %s' % (len(r), left))
