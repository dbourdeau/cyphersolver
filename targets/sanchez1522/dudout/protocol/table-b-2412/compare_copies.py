"""compare_copies.py KEY SIGNS1 SIGNS2 EXCLUDED : two enciphered copies of one text, decoded with table B and with table A, aligned on letters.
Rule written before R9617 is opened. Signs only (codes and clear words are kept as anchors but not counted)."""
import sys,re,difflib,os
from collections import Counter
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../scripts'); sys.path.insert(0,H+'/scripts')
B=dict(re.findall(r'`([^`]+)` ([a-z])(?=[,\n]|$)',open(sys.argv[5],encoding='utf-8').read().split('## Table B')[1]))
ex=set(open(sys.argv[4]).read().split())
code={}
for l in open(sys.argv[1],encoding='utf-8'):
    f=l.rstrip('\n').split('\t')
    if len(f)>1: code[f[0]]=f[1]
def flux(p):
    o=[]
    for l in open(p,encoding='utf-8'):
        if l[0]=='#': continue
        f=l.split()
        if f[0] in ex: continue
        for t in f[1:]:
            s=t.rstrip('?')
            if t in('{','}','^[','^]') or t.startswith('{') or s in('ll','dt','#o'): continue
            if s in B: o.append((B[s],s,t!=s,f[0]))
            elif t.startswith('='): o+=[(c,'=',True,f[0]) for c in t[1:]]
            else: o.append(('<'+s+'>','code',True,f[0]))
    return o
a,b=flux(sys.argv[2]),flux(sys.argv[3])
m=difflib.SequenceMatcher(None,[x[0] for x in a],[x[0] for x in b],False)
same=Counter();diff=Counter();lieux=[];nd=0
for op,i,j,k,l in m.get_opcodes():
    if op=='equal':
        for x,y in zip(a[i:j],b[k:l]):
            if x[1]=='code' or x[1]=='=' or x[2] or y[2]: continue
            same[tuple(sorted((x[1],y[1])))]+=1
    elif op=='replace' and j-i==l-k:
        for x,y in zip(a[i:j],b[k:l]):
            if x[1] in('code','=') or y[1] in('code','=') or x[2] or y[2]: nd+=1; continue
            diff[tuple(sorted((x[1],y[1])))]+=1; lieux.append((x[3],x[1],x[0],y[3],y[1],y[0]))
    else: nd+=max(j-i,l-k)
S,D=sum(same.values()),sum(diff.values()); h=sum(v for (p,q),v in same.items() if p!=q)
print('signs facing each other: same letter',S,'(of which written with two different signs',h,'); different letter',D,'; agreement %.2f %%'%(100*S/(S+D)))
print('tokens left unaligned, code, clear or doubtful:',nd)
print('pairs of different signs with one letter:',', '.join('%s/%s %d'%(*k,v) for k,v in same.most_common() if k[0]!=k[1]))
print('pairs with two letters:',', '.join('%s/%s %d'%(*k,v) for k,v in diff.most_common()))
for g in sorted(B):
    s=sum(v for k,v in same.items() if g in k and k[0]!=k[1]); d=sum(v for k,v in diff.items() if g in k)
    if s+d: print('  %-3s %s  other sign, same letter %d ; other letter %d'%(g,B[g],s,d))
for x in lieux: print('   ',*x)
