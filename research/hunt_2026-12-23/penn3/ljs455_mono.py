"""Plain monoalphabetic control (no homophones) and letter-share check for ljs455_solve.py"""
from ljs455_solve import *
full=[c.norm(c.b[k],c.B1) for k in sorted(c.b)]
for nm,runs in(('334 signs',full),('234 signs (alif dropped)',[[x for x in q if x!='A'] for q in full])):
    n=sum(map(len,runs)); z=np.concatenate([train,ctrl])
    sh=[np.bincount(z[i:i+n]).max()/n for i in range(0,len(z)-n,20)]; f=sum(runs,[])
    ic=lambda v:sum(x*(x-1) for x in Counter(v).values())/len(v)/(len(v)-1)
    I=[ic(list(z[i:i+n])) for i in range(0,len(z)-n,20)]; D=[len(set(z[i:i+n])) for i in range(0,len(z)-n,20)]
    print(nm,'top sign share %.3f, classes %d, IoC %.4f | recipe windows: top share max %.3f, letters %d-%d, IoC %.4f-%.4f'%(max(Counter(f).values())/n,len(set(f)),ic(f),max(sh),min(D),max(D),min(I),max(I)))
    for err in(0,.06,.15):
        res=[]
        for i in range(4):
            rng=np.random.default_rng(i);a=rng.integers(0,len(ctrl)-n);pt=[int(x) for x in ctrl[a:a+n]];al=sorted(set(pt))
            ct=[int(rng.choice(al)) if rng.random()<err else x for x in pt];o=[];p=0
            for q in runs:o.append(ct[p:p+len(q)]);p+=len(q)
            x=solve(o,20,i);res.append('%.3f/%.0f%%'%(x[0],100*np.mean([a==alpha[b] for a,b in zip(''.join(x[2]),pt)])))
        print('  mono control err',err,'obj/letters right',*res,flush=True)
