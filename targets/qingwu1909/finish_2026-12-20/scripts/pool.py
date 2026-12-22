"""Pool of Wu code values with their sources; writes ../work/pool.tsv"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from common import *
from common import _rows
inv, fwd = ctc(); RS = rs()
pool = {}
def add(code, ch, src):
    pool.setdefault(code, {}).setdefault(ch, []).append(src)
for c,(ch,g) in k1_frozen().items():
    if g in 'AB': add(c, ch, 'K1'+g)
# K3 and K2 from their own files (key.tsv now also carries K5)
for r in _rows(os.path.join(T,'data','K3_wu_key.tsv')): add(r['code'], r['char'], 'K3-'+r['support'])
for r in _rows(os.path.join(T,'data','K2_wu_key.tsv')):
    if r['grade']=='I': add(r['code'], r['char'], 'K2-I')
# K5 (the hand collation of 7142) replaces K4, ten of whose values were alignment errors (independent check, 20 Dec 2026)
for r in _rows(os.path.join(BASE,'collation_7142','K5_7142_collation.tsv')): add(r['code'], r['char'], 'K4')
for c,r in yao().items():
    b = {'frozen_key':'Yfk','item8_parallel':'Y8','item10_parallel':'Y10','code_order_and_sense':'Yord'}[r['basis']]
    add(c, r['char'], b)

with open(os.path.join(BASE,'structure','pool.tsv'),'w',encoding='utf8') as f:
    f.write('code\tchar\tsources\tctc\trad\tstr\n')
    for c in sorted(pool):
        for ch,srcs in pool[c].items():
            r = RS.get(ch, (0,0))
            f.write(f"{c}\t{ch}\t{','.join(srcs)}\t{inv.get(ch,'-')}\t{r[0]}\t{r[1]}\n")
print(len(pool))
