"""mesure_lot.py KEY CORPUS SIGNS... : par lettre, tables A et B (mesure.py), puis échanges de valeur de B sur l'ensemble du lot."""
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import tables5, tables as T, measure_2025 as M
raw=open(sys.argv[2],encoding='utf-8').read(); a=raw.find('*** START'); b=raw.find('*** END'); raw=raw[a:b] if a>=0 and b>a else raw
lm=M.LM(M.clean(raw)); K=M.load_key(sys.argv[1])
one=lambda S:{k:M.clean(v.strip('()').split('|')[0]) for k,v in S.items()}
def toks(p): return [t.rstrip('?') for l in open(p,encoding='utf-8') if l.strip() and l[0]!='#' for t in l.split()[1:] if not t.startswith(('=','[')) and t.rstrip('?') not in T.NULLS]
al=[]
for p in sys.argv[3:]:
    tk=toks(p); al+=tk
    for n in 'AB':
        S=one(getattr(T,n)); r,u=M.decode(tk,K,S); s=lm.per_char(r); g=random.Random(20261224); c=[]; ks=list(K); vs=[K[x] for x in ks]; sl=list(S); sv=[S[x] for x in sl]
        for i in range(200):
            x=vs[:]; g.shuffle(x); q=sv[:]; g.shuffle(q); c.append(lm.per_char(M.decode(tk,dict(zip(ks,x)),dict(zip(sl,q)))[0]))
        for i in range(200):
            t=tk[:]; g.shuffle(t); c.append(lm.per_char(M.decode(t,K,S)[0]))
        m=sum(c)/400; sd=(sum((x-m)**2 for x in c)/400)**.5
        print('%s %s jetons %d car. %d sans valeur %d S %.4f témoins moy %.4f max %.4f z %.2f %s'%(os.path.basename(p),n,len(tk),len(r),u,s,m,max(c),(s-m)/sd,'PASS' if len(r)>=300 and s>max(c) and (s-m)/sd>=5 else 'FAIL'))
b=one(T.B); s0=lm.per_char(M.decode(al,K,b)[0])
for k,v in T.SWAP.items():
    c=dict(b); c[k]=M.clean(v); d=s0-lm.per_char(M.decode(al,K,c)[0]); n=al.count(k); print('échange %s : %s contre %s, %d occ., delta S %+.4f %s'%(k,b[k],v,n,d,'non concluant' if n<3 else 'confirmé' if d>0 else 'contredit'))
