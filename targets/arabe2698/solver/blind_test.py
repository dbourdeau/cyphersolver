"""Key fitted on some phrases of 2698 only, then used unchanged on the others. Compared with the same on shuffled text. Also weight of the author's wording."""
import domain as d,random,collections,numpy as np
from concurrent.futures import ProcessPoolExecutor
def sc(segs,k,lp):
    s=n=0
    for g in segs:
        v=[d.ai[k[c]] if c in k else -1 for c in g]
        for i in range(len(v)-3):
            w=v[i:i+4]
            if min(w)>=0: s+=lp[((w[0]*d.A+w[1])*d.A+w[2])*d.A+w[3]]; n+=1
    return s/max(n,1)
def job(a):
    kind,arg,seed=a; S=d.S0
    if kind=='weight':
        import builtins
        lp=np.log((1-arg)*np.exp(d.MN.lp.astype(float))+arg*(2*np.exp(d.mix(d.P))-np.exp(d.MN.lp.astype(float))).clip(1e-9)); r=d.solve(S,lp,R=30)[0]; return kind,arg,seed,r[0],r[1]
    if seed>=0:
        f=[c for g in S for c in g]; random.Random(seed).shuffle(f); S=d.cut(f)
    fit=[g for i,g in enumerate(S) if (i%2==arg if arg<2 else (i<6)==(arg==2))]; rest=[g for g in S if g not in fit]; lp=d.mix(d.P)
    r=d.solve(fit,lp,R=30)[0]; return kind,arg,seed,sc(rest,r[2],lp),' / '.join(''.join(r[2].get(c,'·') for c in g) for g in rest)
if __name__=='__main__':
    J=[('blind',a,s) for a in range(4) for s in [-1]+list(range(12))]+[('weight',w,0) for w in (.1,.25,.5,.75)]
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(job,J))
    N=['fit on phrases 1,3,5,7,9,11','fit on phrases 2,4,6,8,10','fit on phrases 1-6','fit on phrases 7-11']
    for a in range(4):
        v=[r for r in R if r[0]=='blind' and r[1]==a]; m=[r for r in v if r[2]<0][0]; o=sorted(r[3] for r in v if r[2]>=0); print(N[a],'| unseen phrases score',round(m[3],2),'| 12 shuffles: best',round(o[-1],2),'mean',round(np.mean(o),2)); print('   ',m[4])
    for r in R:
        if r[0]=='weight': print('weight of author wording',r[1],round(r[3],3),r[4])
