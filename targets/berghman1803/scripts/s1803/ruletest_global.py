"""ruletest_global.py: the whole letter as one running key from key letter 1 (frozen SYSTEM_AMEN rule), plus a slip rule:
R0 none; R1 the key may go back to key letter 1 at any word start (penalty lam); R2 any phase at any word start (penalty lam);
R3 back to key letter 1 at every line start. The path is chosen on the whole letter; words are counted per half (odd/even lines).
Score = lexicon words of 2+ letters (berghman1803 lexicon). usage: SOURCE N SEED"""
import sys,random,json
sys.path.insert(0,'scripts/s1803'); from ruletest import load,dec,LEX,AMEN
def best(L,K,rule,lam):
    seq=[(li,alts) for li,line in enumerate(L,1) for alts in line]
    linestart={0}|{k for k in range(1,len(seq)) if seq[k][0]!=seq[k-1][0]}
    st={0:(0.0,[])}
    for wi,(li,alts) in enumerate(seq):
        cand={}
        for p,(sc,path) in st.items():
            opts=[(p,0)]
            if rule=='R1' and wi>0 and p!=0: opts.append((0,1))
            if rule=='R2' and wi>0: opts+=[(q,1) for q in range(4) if q!=p]
            if rule=='R3' and wi in linestart: opts=[(0,0)]
            for q,r in opts:
                for a in alts:
                    o=dec(a,q,K); g=1 if (len(o)>=2 and o in LEX) else 0
                    np=(q+len(a))%4; s=sc+g-lam*r
                    if np not in cand or s>cand[np][0]: cand[np]=(s,path+[(li,a,q,o,g,r)])
        st=cand
    return max(st.values(),key=lambda x:x[0])[1]
def count(path,half):
    return sum(x[4] for x in path if (x[0]%2==1)==(half=='odd'))
if __name__=='__main__':
    L=load(sys.argv[1]); N=int(sys.argv[2]); rng=random.Random(int(sys.argv[3])); keys=[]
    while len(keys)<N:
        k=tuple(rng.randrange(25) for _ in range(4))
        if k!=AMEN: keys.append(k)
    configs=[('R0',0),('R3',0)]+[(r,l) for r in ('R1','R2') for l in (0.5,1.0,1.5,2.0)]
    out={}
    for rule,lam in configs:
        p=best(L,AMEN,rule,lam); t={h:count(p,h) for h in ('odd','even')}
        rp=[best(L,k,rule,lam) for k in keys]
        for h in ('odd','even'):
            rs=sorted(count(x,h) for x in rp)
            out[f'{rule}|{lam}|{h}']=dict(true=t[h],mean=sum(rs)/N,p95=rs[int(.95*N)],max=rs[-1],p=sum(r>=t[h] for r in rs)/N,restarts=sum(x[5] for x in p))
            print(rule,lam,h,out[f'{rule}|{lam}|{h}'],flush=True)
    json.dump(out,open(sys.argv[4] if len(sys.argv)>4 else 'words/S1803_slips/ruletest_global.json','w'),indent=1)
