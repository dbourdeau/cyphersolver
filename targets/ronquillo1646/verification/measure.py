import random,json
exec(open(__file__.replace('measure.py','align.py')).read())  # path made relative after the freeze
K0=loadkey(); K=dict(K0)
for l in open(W+'K1b_add.tsv').read().splitlines()[1:]:
    s,v=l.split('\t')[:2]; K[s]='' if v=='(null)' else norm(v)
for s in ('u+','c+','x+','36+','o+'): K.setdefault(s,'')   # small crossed mark above a sign: no value in D.104 (u+ c+ 33+ 41+ 2+ up+)
T=toks('D102'); C=norm(clear('D103'))
def sc(k):
    d=norm(''.join(k.get(t,'') for t,_,_ in T)); return 1-ed(d,C)/max(len(d),len(C)),d
cls=lambda t:'code' if re.match(r'\d{3}',t) or re.match(r'[a-z]{3}',t) else ('syl' if len(K.get(t,''))>1 else 'let')
if __name__=='__main__':
    r,d=sc(K); r0,d0=sc(K0); R=random.Random(20261222); ctl=[]
    G=collections.defaultdict(list)
    for t in K: G[cls(t)].append(t)
    for _ in range(200):
        k={}
        for g in G.values():
            v=[K[t] for t in g]; R.shuffle(v); k.update(zip(g,v))
        ctl.append(sc(k)[0])
    miss=[t for t,_,_ in T if t not in K]
    print('tokens',len(T),'without value',len(miss),sorted(set(miss)))
    print('K1b %.4f  K0 %.4f  controls max %.4f mean %.4f'%(r,r0,max(ctl),sum(ctl)/200))
    print('PASS' if r>=.85 and r>=max(ctl)+.30 else 'FAIL'); print(d); print(C)
