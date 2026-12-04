#!/usr/bin/env python3
# Miss table for H2 (run once, 4 Dec 2026): the classes and classify() of zab_p1/scripts/miss_table.py, taken from
# that file unchanged at run time, applied read-only to the six H2 scorer A ledgers (headline S+P strict). 'other' =
# A8 marks counted only. Output: MISS_TABLE_H2.tsv. Run: python3 -I -B miss_h2.py (paths fixed below).
import csv, re, collections
V='/home/claude/zab_h2_repo/targets/zablocki1780/verification/'
src=open('/home/claude/zab_p1/scripts/miss_table.py',encoding='utf-8').read()
ns={}; exec(src.split('def classify')[0].split('TESTS = [')[0]+'\n', ns)
code=src[src.index('CLASSES = '):src.index('def classify')]+'def classify'+src.split('def classify')[1].split('\n\n\n')[0]
exec(code, ns)
key=ns['read_key'](V+'key_v8.tsv')
print('no\t'+'\t'.join(ns['CLASSES'])+'\tother\ttotal')
for n in (239,243,246,113,125,196):
    rows=ns['read_ledger'](V+f'scorerA_No{n}/No{n}_ledger.tsv')
    c=collections.Counter(ns['classify'](r,key) for r in rows)
    other=sum(v for k,v in c.items() if k not in ns['CLASSES'])
    print(f'{n}\t'+'\t'.join(str(c.get(k,0)) for k in ns['CLASSES'])+f'\t{other}\t{sum(c.values())}')
