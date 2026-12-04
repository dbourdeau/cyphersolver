import pickle,sys,statistics as st
from key import *
from diag import errors,decode_words
LOO={X:pickle.load(open(f'loo_{X}.pkl','rb')) for X in LET}
def code_stats(kw,letters):
    use=collections.Counter(); bad=collections.Counter()
    for X in letters:
        OC,seed=LOO[X]; key=build(OC,seed,**kw); T={c:v[0] for c,v in key.items() if v[1]=='HIGH'}
        G=groupes(f'{D}/{X}-chiffre.txt')
        for w,cs,raw in decode_words(T,G):
            for c in cs: use[c]+=1
        er,n=errors(key,X)
        for w,cs,raw in er:
            for c in cs: bad[c]+=1
    return use,bad
def demlist(use,bad,thr,minbad=2): return {c for c in bad if bad[c]>=minbad and bad[c]/use[c]>=thr}
def run(kw,thr=None,label=''):
    res=[]
    if thr is not None:
        per={X:code_stats(kw,[X]) for X in LET}
    for X in LET:
        OC,seed=LOO[X]; dem=()
        if thr is not None:
            use=collections.Counter(); bad=collections.Counter()
            for Y in LET:
                if Y!=X: use.update(per[Y][0]); bad.update(per[Y][1])
            dem=demlist(use,bad,thr)
        key=build(OC,seed,demote=dem,**kw); res.append((X,)+measure(key,X,nctrl=0)+(len(dem),))
    hs=[r[1] for r in res]
    print(label,kw,thr,'moy %.3f min %.3f pond %.3f n=%d  <0.85: %s'%(st.mean(hs),min(hs),sum(r[1]*r[2] for r in res)/sum(r[2] for r in res),sum(r[2] for r in res),' '.join('%s=%.2f'%(r[0],r[1]) for r in res if r[1]<0.85)),flush=True)
    return res
if __name__=='__main__':
    run(dict(),None,'A')
    run(dict(mixed=True),None,'B')
    run(dict(),0.34,'C')
    run(dict(mixed=True),0.34,'BC')
    run(dict(minpin=3,share=0.85,mfrac=0.8),0.34,'C3')
