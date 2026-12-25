"""Complete the number table on all segments of Nr 1, 4, 5 and 11: one value per number, chosen among 26 letters and null so that the whole agrees best.
Score of a segment: +1 per letter agreeing in order, -1 per letter of the clear left without a number, -1 per lettered number without a counterpart, 0 per null.
Starts from the earlier key (unknown numbers = null); one number is changed at a time while the total rises.
usage: complete_key.py segments_No1.tsv segments2.tsv earlier_key.tsv out.tsv"""
import sys,re,unicodedata
from collections import defaultdict
nm=lambda s:re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower())).replace('j','i').replace('y','i')
S=[];old={}
for f,pre in ((sys.argv[1],'1.'),(sys.argv[2],'')):
    for l in open(f,encoding='utf8'):
        if l[0]!='#' and l.strip(): i,p,c,t=l.rstrip('\n').split('\t'); S.append((pre+i,c.split(),nm(t)))
for l in open(sys.argv[3],encoding='utf8').read().splitlines()[1:]:
    c,kd,v=l.split('\t')[:3]
    if c.isdigit(): old[c]=v
def sc(c,t,k,tr=False):
    c=[(x,k.get(x,'')) for x in c]; n,m=len(c),len(t); T=[[-j for j in range(m+1)]]
    for i in range(1,n+1):
        x,v=c[i-1]; w=0 if v=='' else -1; r=[T[-1][0]+w]
        for j in range(1,m+1): r.append(max(T[-1][j]+w,r[j-1]-1,T[-1][j-1]+1 if v==t[j-1] else -999))
        T.append(r)
    if not tr: return T[n][m]
    i,j=n,m;o=[]
    while i:
        x,v=c[i-1]; w=0 if v=='' else -1
        if j and v==t[j-1] and T[i][j]==T[i-1][j-1]+1: o.append((x,True)); i-=1;j-=1
        elif T[i][j]==T[i-1][j]+w: o.append((x,v=='')); i-=1
        else: j-=1
    return o[::-1]
by=defaultdict(list)
for s in S:
    for x in set(s[1]): by[x].append(s)
k={x:old.get(x,'') for x in by}
while True:
    ch=0
    for x in sorted(by,key=int):
        best=max([k[x]]+['']+list('abcdefghiklmnopqrstuvwxz'),key=lambda v:sum(sc(s[1],s[2],{**k,x:v}) for s in by[x]))
        if sum(sc(s[1],s[2],{**k,x:best}) for s in by[x])>sum(sc(s[1],s[2],k) for s in by[x]): k[x]=best; ch+=1
    if not ch: break
ok=defaultdict(list)
for s in S:
    for x,b in sc(s[1],s[2],k,True): ok[x].append((b,s[0]))
from collections import Counter
g=Counter();o=open(sys.argv[4],'w');o.write('code\tkind\tvalue\tgrade\tattested\n')
for x in sorted(k,key=int):
    a=sum(b for b,_ in ok[x]);T=len(ok[x]); G='single' if T==1 and a else 'sure' if a>=2 and a/T>=.8 else 'open'
    g['null' if k[x]=='' else 'letter',G]+=1; o.write(f"{x}\t{'null' if k[x]=='' else 'letter'}\t{k[x]}\t{G}\t{a} of {T}\n")
    if x in old and old[x]!=k[x]: print('CHANGED',x,repr(old[x]),'->',repr(k[x]),a,T)
    if G=='open': print('open',x,repr(k[x]),a,T,[n for b,n in ok[x] if not b])
print(dict(g),len(k)); print('NEW',{x:(k[x] or '-') for x in sorted(k,key=int) if x not in old})
print('letters covered',sum(sum(1 for (x,b) in sc(s[1],s[2],k,True) if b and k[x]) for s in S),'of',sum(len(s[2]) for s in S))
