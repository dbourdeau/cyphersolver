import os,sys,collections,json
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)
from lib import *
import measure3 as m
t=m.table(True); G=[(a,x) for a,l in cipher(D+'/f174_chiffre.txt') for x in l if x]
# clair original avec index vers lettres normalisees
import re
raw=margin(D+'/f176_descifrado.txt'); ref=norm(raw).replace('#','')
n=len(G);L=len(ref);INF=1e9
best=[[INF]*(L+1) for _ in range(n+1)];bk=[[0]*(L+1) for _ in range(n+1)];best[0][0]=0
def ed(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        c=[i]
        for j,y in enumerate(b,1): c.append(min(p[j]+1,c[-1]+1,p[j-1]+(x!=y)))
        p=c
    return p[-1]
for i in range(n):
    v=t.get(bare(G[i][1])); v=None if v is None else norm(v)
    lo=max(0,int(i*L/n)-90);hi=min(L,int(i*L/n)+90)
    for j in range(lo,hi+1):
        b=best[i][j]
        if b>=INF: continue
        for k in range(0,13 if v is None else len(v)+2):
            if j+k>L: break
            c=(ed(v,ref[j:j+k])*1.0 if v is not None else (0.9 if k==0 else 0.35+0.12*max(0,k-2)))
            if b+c<best[i+1][j+k]: best[i+1][j+k]=b+c;bk[i+1][j+k]=k
j=L;out=[]
for i in range(n,0,-1): k=bk[i][j]; out.append((G[i-1],ref[j-k:j])); j-=k
out.reverse(); print('cout',best[n][L],'reste',j)
T=collections.defaultdict(collections.Counter)
cur=None;line=[]
with open(D+'/alignement_f174_auto.tsv','w') as f:
    for (a,s),r in out:
        if a!=cur:
            if line: f.write(cur+'\t'+' '.join(line)+'\n')
            cur=a;line=[]
        line.append(f'{s}={r}'); T[bare(s)][r]+=1
    f.write(cur+'\t'+' '.join(line)+'\n')
print(open(D+'/alignement_f174_auto.tsv').read())
print('INCONNUS'); 
for s in sorted(T): 
    if s not in t: print(s,dict(T[s]))
print('DESACCORDS')
for s in sorted(T):
    if s in t:
        bad={r:c for r,c in T[s].items() if r!=norm(t[s])}
        if bad: print(s,t[s],'ok',T[s][norm(t[s])],bad)
