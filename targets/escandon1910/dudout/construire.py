"""Table built outside the reserved part. usage: construire.py 3729.txt gloses3729.tsv notice3729.txt 2284.txt notice2284.txt out.tsv
Votes: (a) pencil letters of 3729 not marked doubtful; (b) clean runs of 3729; (c) clean runs of 2284, first half only.
A place where (a) and (b) differ gives no vote. A second pass adds places standing between two agreeing neighbours.
Value kept if it has more than half of the votes of its number."""
import collections,sys
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def main(s1,gl,n1,s2,n2,out):
    A,B=sheet(s1),sheet(s2); NA,NB=notice(n1),notice(n2)
    ga=[v for k,v in A if k=='g']; gb=[v for k,v in B if k=='g']; H=(len(gb)+1)//2
    G={}
    for l in open(gl,encoding='utf8'):
        f=l.rstrip('\n').split('\t')
        if f[0].isdigit() and len(f)>2 and f[2] and not f[2].endswith('?') and f[2]!='-': G[int(f[0])-1]=norm(f[2])
    for i in G: pass
    P={('A',i):x for i,x in G.items()}; clash=[]
    for g,k,seg,u in runs(A,NA):
        for d,x in enumerate(u or ()):
            if P.get(('A',g+d),x)!=x: clash.append((g+d+1,ga[g+d],P[('A',g+d)],x)); P[('A',g+d)]=None
            else: P[('A',g+d)]=x
    for g,k,seg,u in runs(B,NB):
        for d,x in enumerate(u or ()):
            if g+d<H: P[('B',g+d)]=x
    def vote():
        V=collections.defaultdict(list)
        for (s,i),x in sorted(P.items()):
            if x and x.isalpha(): V[(ga if s=='A' else gb)[i]].append((x,s,i+1))
        t={}
        for c,v in V.items():
            if c=='??': continue
            x,n=collections.Counter(y[0] for y in v).most_common(1)[0]
            if 2*n>len(v): t[c]=x
        return t,V
    t,V=vote()
    for s,sh,no,lim in (('A',A,NA,len(ga)),('B',B,NB,H)):
        al=[x for x in align(sh,no,t)]; idx=[i for i,x in enumerate(al) if x[0][0]=='g']
        ok=lambda i:0<=i<len(al) and al[i][1] is not None and (al[i][1]==(t.get(al[i][0][1]) if al[i][0][0]=='g' else al[i][0][1]))
        for q,i in enumerate(idx):
            if q<lim and (s,q) not in P and al[i][1] and ok(i-1) and ok(i+1) and al[i-1][2]+len(al[i-1][1])==al[i][2] and al[i][2]+len(al[i][1])==al[i+1][2]: P[(s,q)]=al[i][1]
    t,V=vote()
    with open(out,'w',encoding='utf8') as f:
        f.write('cipher\tplain\tvotes\tplaces\n')
        for c in sorted(V):
            if c=='??': continue
            f.write(f"{c}\t{t.get(c,'-')}\t{len(V[c])}\t{' '.join(('3729:' if s=='A' else '2284:')+str(i)+'='+x for x,s,i in V[c])}\n")
    print('3729 groups',len(ga),'2284 groups',len(gb),'reserved from group',H+1,'values',len(t),'gloss/notice clashes',clash)
main(*sys.argv[1:7])
