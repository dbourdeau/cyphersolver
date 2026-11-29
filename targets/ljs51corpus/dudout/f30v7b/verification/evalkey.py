#!/usr/bin/env python3
"""evalkey.py <ct.txt> <solver_out> [CLE.tsv] — decode each restart; with CLE (30r.4 calibration only) print sign accuracy."""
import sys
L28='ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
ct=open(sys.argv[1],encoding='utf-8').read().splitlines()
names=[x.split('=')[1] for x in ct[0][len('# classes: '):].split()]
groups=[[int(t) for t in g.split()] for g in ct[1].split('|')]
true={}
if len(sys.argv)>3:
    for l in open(sys.argv[3],encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        f=l.rstrip('\n').split('\t'); true[f[0]]=f[1]
for l in open(sys.argv[2]):
    if not l.startswith('R '): continue
    head,k=l.split('key:'); key=[int(x) for x in k.split()]
    txt=' '.join(''.join(L28[key[c]] for c in g) for g in groups)
    acc=''
    if true:
        ok=sum(1 for g in groups for c in g if true.get(names[c])==L28[key[c]]); n=sum(map(len,groups))
        acc=f' acc={ok}/{n}={ok/n:.2f}'
    print(head.strip()+acc); print('   ',txt)
