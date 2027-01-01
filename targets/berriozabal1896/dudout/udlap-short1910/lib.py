"""Shared functions. Sheets: groups at one per clear letter (ch = one cell); position i of the sheet is compared with letter i of the clear."""
import os,re
F=('2445','2822','1838')
def rows(p): return [l.rstrip('\n').split('\t') for l in open(p,encoding='utf-8') if l.strip() and l[0]!='#']
def table(p):
    t={}
    for r in rows(p):
        if r[0].isdigit() and len(r)>1 and r[1] not in('','-'): t[int(r[0])]=r[1]
    return t
def sheet(p):
    s=' '.join(l for l in open(p,encoding='utf-8') if l[0]!='#')
    return [int(g.rstrip('?')) for g in re.sub(r'\[[^\]]*\]',' ',s).split()]
def places(p):
    """line:rank of each group, first cipher line numbered as in decisions.tsv"""
    first=3 if '2822' in p else 2; out=[]
    for i,l in enumerate(x for x in open(p,encoding='utf-8') if x[0]!='#'):
        out+=[f'{first+i}:{k+1}' for k in range(len(re.sub(r'\[[^\]]*\]',' ',l).split()))]
    return out
def clear(p): return open(p,encoding='utf-8').read().split()
def alternatives(p,folio):
    return {r[1]:[int(x) for x in r[5].split(',')] for r in rows(p) if r[0]==folio and r[5] not in('','-')}
def load(d):
    """tables: each key of main on its own; '1896+1910' = the 1896 key plus the values of PR 5656, 5666, 5667"""
    T={f[:-4]:table(f'{d}/{f}') for f in sorted(os.listdir(d)) if f.endswith('.tsv')}
    X=dict(T['berriozabal1896']); bad=[]
    for n in('pr5656','pr5666','pr5667'):
        for k,v in T.pop(n).items():
            if X.setdefault(k,v)!=v: bad.append((n,k,v,X[k]))
    T['1896+1910']=X
    return T,bad
