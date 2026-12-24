# coherence des valeurs de 1910 : une piece retiree a la fois
import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import test1_a as T
P={}
for l in open(sys.argv[1]+'/paires_par_piece.txt',encoding='utf8'):
    a,r=l.rstrip().split(': ',1); P[a]=dict(x.split('=',1) for x in r.split('; '))
bad=[]
for a in P:
    c=[]
    for z in a.split('-'):
        pass
    ns=[k for k in T.cab if k in a.split('-') or (a=='26-28' and k=='27')]
    X=set(sum((T.cab[k] for k in ns),[])); big=''.join(sum((T.cab[k] for k in ns),[]))
    for w in P[a]:
        if not all(T.norm(u) in X or T.norm(u) in big for u in w.split()): bad.append((a,w))
print('absents du cable:',bad)
occ={}
for a,d in P.items():
    for w,v in d.items(): occ.setdefault(w,[]).append((a,v))
def ac(v,w): return any(T.acc(v,T.norm(x)) for x in w.replace('.','').split()) if ' ' in w else T.acc(v,T.norm(w))
def loo(o):
    ok=n=0;e=[]
    for w,l in o.items():
        if len(l)<2: continue
        for i,(a,v) in enumerate(l):
            n+=1; r=[x for j,(b,x) in enumerate(l) if j!=i]; m=max(r,key=r.count); g=ac(m,v) or ac(v,m); ok+=g
            if not g: e.append((w,a,v,m))
    return ok,n,e
print('mots',len(occ),'couples',sum(map(len,occ.values())),'mots vus dans 2 pieces ou plus',sum(len(l)>1 for l in occ.values()))
ok,n,e=loo(occ); print('test 2:',ok,n,round(ok/n,3),e)
rnd=random.Random(1910); fl=[(w,a) for w,l in occ.items() for a,_ in l]; vs=[v for l in occ.values() for _,v in l]; B=[]
for _ in range(1000):
    rnd.shuffle(vs); o={}
    for (w,a),v in zip(fl,vs): o.setdefault(w,[]).append((a,v))
    k,m,_e=loo(o); B.append(k/m)
print('temoin max',round(max(B),3))
K=T.cle(); q=[(w,K[w],l[0][1]) for w,l in occ.items() if w in K]; d=[x for x in q if not(ac(x[1],x[2]) or ac(x[2],x[1]))]
print('dans la cle 1899-1900:',len(q),'nouveaux mots:',len(occ)-len(q),'desaccords:',d)
