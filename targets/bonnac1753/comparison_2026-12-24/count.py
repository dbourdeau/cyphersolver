#!/usr/bin/env python3
# usage: python3 -I -B count.py READINGDIR CLEARDIR verdicts.tsv     (counts of RULE.md, sections 5-9)
import sys,os,math
from collections import Counter
sys.dont_write_bytecode=True
src=open(os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),'align.py'),encoding='utf-8').read()
ns={'__name__':'align'}; exec(src,ns); rows=ns['rows']
V={}
for l in open(sys.argv[3],encoding='utf-8'):
    if l[0]=='#' or l.startswith('piece'): continue
    p=l.rstrip('\n').split('\t'); V[(p[0],p[1])]=p
def wilson(k,n,z=1.959964):
    p=k/n; d=1+z*z/n; c=p+z*z/2/n; h=z*math.sqrt(p*(1-p)/n+z*z/4/n/n); return max(0,(c-h)/d),(c+h)/d
def fmt(k,n):
    a,b=wilson(k,n); return f'{k}/{n} = {100*k/n:.1f} % [{100*a:.1f}-{100*b:.1f}]'
N=Counter();B=Counter();L=Counter();VD=Counter();CA=Counter();H=Counter();CW={};OM=Counter();seen=set()
for n in ('43','45','65'):
    R,C,o=rows(n,sys.argv[1],sys.argv[2]); p='n'+n; CW[p]=len(C)
    for it,g,r,c,s in o:
        if s=='OMISSION': OM[p]+=len(c.split()); continue
        N[p,g]+=1
        if s=='HOLE':
            if c=='^': H[p,'shared']+=1
            elif c: H[p,'full']+=1; H[p,'words']+=len(c.split())
            else: H[p,'empty']+=1
            continue
        if s=='EQUAL': assert (p,str(it)) not in V; continue
        v=V[(p,str(it))]; seen.add((p,str(it))); assert v[2:5]==[g,r,c],(v,g,r,c); assert (s=='ADDED')==(v[5]=='ADDED')
        VD[g,v[5]]+=1
        if v[5]!='SPELLING':
            B[p,g]+=1; CA[g,v[6].split(' / ')[0]]+=1
            if v[5]!='INFLECTION': L[p,g]+=1
assert seen==set(V)
P=('n43','n45','n65')
print('items:',{(p,g):N[p,g] for p in P for g in ('sure','probable','unread')})
for g in ('sure','probable'):
    print(f'\n{g}: strict error, 95 % Wilson (independent words assumed, which is wrong)')
    for p in P: print(f'  {p}: {fmt(B[p,g],N[p,g])}   lenient {L[p,g]}/{N[p,g]}')
    k=sum(B[p,g] for p in P); m=sum(N[p,g] for p in P); q=sum(L[p,g] for p in P)
    print(f'  all: {fmt(k,m)}   lenient {fmt(q,m)}')
    print('  verdicts:',{v:c for (x,v),c in VD.items() if x==g},' causes:',{v:c for (x,v),c in CA.items() if x==g})
print('\nunread:')
for p in P: print(f"  {p}: {N[p,'unread']} holes: {H[p,'full']} with {H[p,'words']} clear words behind, {H[p,'shared']} second hole of the same gap, {H[p,'empty']} with nothing behind")
w=sum(CW.values()); print('\nclear words:',CW,w,' omissions outside holes:',dict(OM),sum(OM.values()))
for g in (('sure',),('sure','probable')):
    ok={p:sum(N[p,x]-B[p,x] for x in g) for p in P}
    print('rightly read,','+'.join(g)+':',{p:f'{ok[p]}/{CW[p]} = {100*ok[p]/CW[p]:.1f} %' for p in P},f'all {sum(ok.values())}/{w} = {100*sum(ok.values())/w:.1f} %')
