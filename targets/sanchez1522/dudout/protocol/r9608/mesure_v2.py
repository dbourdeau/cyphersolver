"""mesure.py SIGNS KEY CORPUS PAGE : une mesure par table (A, B) sur la page tenue à l'écart ; 400 témoins (200 clés permutées, 200 ordres mélangés)."""
import sys,random,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tables2, tables as T, measure_2025 as M
raw=open(sys.argv[3],encoding='utf-8').read(); a=raw.find('*** START'); b=raw.find('*** END'); raw=raw[a:b] if a>=0 and b>a else raw
lm=M.LM(M.clean(raw)); K=M.load_key(sys.argv[2])
toks=[]
for l in open(sys.argv[1],encoding='utf-8'):
    if l.startswith(sys.argv[4]+'.'):
        toks+=[t.rstrip('?') for t in l.split()[1:] if not t.startswith(('=','[')) and t.rstrip('?') not in T.NULLS]
one=lambda S:{k:M.clean(v.strip('()').split('|')[0]) for k,v in S.items()}
def run(S,seed):
    r,u=M.decode(toks,K,S); s=lm.per_char(r); g=random.Random(seed); c=[]; ks=list(K); vs=[K[x] for x in ks]; sl=list(S); sv=[S[x] for x in sl]
    for i in range(200):
        p=vs[:]; g.shuffle(p); q=sv[:]; g.shuffle(q); c.append(lm.per_char(M.decode(toks,dict(zip(ks,p)),dict(zip(sl,q)))[0]))
    for i in range(200):
        t=toks[:]; g.shuffle(t); c.append(lm.per_char(M.decode(t,K,S)[0]))
    m=sum(c)/len(c); sd=(sum((x-m)**2 for x in c)/len(c))**.5
    return len(r),u,s,m,sd,max(c),(s-m)/sd
print('jetons',len(toks))
for n in 'AB':
    L,u,s,m,sd,mx,z=run(one(getattr(T,n)),20261224)
    print('table %s car. %d sans valeur %d S %.4f témoins moy %.4f sd %.4f max %.4f z %.2f %s'%(n,L,u,s,m,sd,mx,z,'PASS' if L>=300 and s>mx and z>=5 else 'FAIL'))
b=one(T.B); s0=lm.per_char(M.decode(toks,K,b)[0])
for k,v in T.SWAP.items():
    c=dict(b); c[k]=M.clean(v); d=s0-lm.per_char(M.decode(toks,K,c)[0]); print('échange %s : %s contre %s, %d occ., delta S %+.4f %s'%(k,b[k],v,toks.count(k),d,'confirmé' if d>0 and toks.count(k)>=3 else 'non concluant' if toks.count(k)<3 else 'contredit'))
