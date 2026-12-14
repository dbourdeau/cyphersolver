#!/usr/bin/env python3
"""Mesure unique PREREG-W1699 : table TABLE-C06 inchangee, portion B (v077 L2-L4), 200 temoins.
usage: run_measure.py TABLE LEX PORTION OUT"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wmetric import load_table, load_lex, parse_groups, measure, decode

table = load_table(sys.argv[1]); lex = load_lex(sys.argv[2])
groups = parse_groups(open(sys.argv[3], encoding='utf-8').read())
s, c = measure(groups, table, lex, n=200, seed=20261201)
mx = max(c); mean = sum(c) / len(c)
verdict = 'PASS' if (s >= 0.85 and s >= mx + 0.30) else 'FAIL'
dec = ' | '.join(x if x else '#' for x in decode(groups, table))
out = (f'groups={len(groups)}\nS={s:.4f}\ncontrols n=200 seed=20261201 max={mx:.4f} mean={mean:.4f}\n'
       f'criterion: S>=0.85 and S>=max+0.30\nverdict={verdict}\ndecoded: {dec}\n')
open(sys.argv[4], 'w', encoding='utf-8').write(out)
print(out)
