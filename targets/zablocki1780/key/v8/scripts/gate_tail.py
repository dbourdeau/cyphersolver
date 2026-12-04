#!/usr/bin/env python3
"""gate_tail.py: miss classes of the H1 ledgers split into 'after the last hit' (tail: no clear text left to match) and the rest. Read-only."""
import collections
V='/home/claude/zab_p1/h1/results/verification/'
src=open('/home/claude/zab_p1/scripts/miss_table.py',encoding='utf-8').read()
ns={}; exec(src.split('TESTS = [')[0], ns)
exec(src[src.index('CLASSES = '):src.index('def classify')]+'def classify'+src.split('def classify')[1].split('\n\n\n')[0], ns)
key=ns['read_key'](V+'key_v7.tsv')
for n in (240,241,312,123,178,183):
    rows=ns['read_ledger'](V+f'scorerA_No{n}/No{n}_ledger.tsv')
    last=max(i for i,r in enumerate(rows) if r['outcome_SP']=='S')
    t=collections.Counter(ns['classify'](r,key) for r in rows[last+1:])
    print(n,'tail',sum(v for k,v in t.items() if k in ns['CLASSES']),{k:v for k,v in t.items()})
