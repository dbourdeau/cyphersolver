"""Held-out test of the frozen Nucci table on 395 c. 130r, figure lines 1-10 (run once, after the freeze).
Score S: decode the page with the frozen table; align the decoded letters to the reference reading of the slip
395 c. 131r (lines 1-12) by edit distance with free end gaps on the reference side; S = matched letters / decoded letters.
Controls: 1000 tables made by shuffling the frozen table's values among its symbols (seed 20261128).
Pass rule: S >= 0.70 and S above the maximum of the 1000 controls. Claude Opus 5.5, 28 Nov 2026."""
import sys,os,json,random,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import nucci_lib as N
R=N.ROOT
EXP={'CHE':'che','PER':'per','VS':'vs','SEX':'sex'}
def decode(toks,table): return ''.join(EXP.get(table.get(t,'?'),table.get(t,'?')) for t in toks)
def S(dec,ref):
    n,m=len(dec),len(ref)
    # D[j]: best (cost) aligning dec[:i] to ref[:j] with free start in ref; track matches
    prevc=[0]*(m+1); prevm=[0]*(m+1)
    for i in range(1,n+1):
        a=dec[i-1]; curc=[i]+[0]*m; curm=[0]*(m+1)
        for j in range(1,m+1):
            eq=(a==ref[j-1] and a!='?')
            c1=prevc[j-1]+(0 if eq else 1); m1=prevm[j-1]+(1 if eq else 0)
            c2=prevc[j]+1; c3=curc[j-1]+1
            if c1<=c2 and c1<=c3: curc[j]=c1;curm[j]=m1
            elif c2<=c3: curc[j]=c2;curm[j]=prevm[j]
            else: curc[j]=c3;curm[j]=curm[j-1]
        prevc,prevm=curc,curm
    j=min(range(m+1),key=lambda j:(prevc[j],-prevm[j]))
    return prevm[j]/max(1,n)
if __name__=='__main__':
    table=json.load(open(os.path.join(R,'table_frozen.json')))['table']
    page=sys.argv[1] if len(sys.argv)>1 else 'S_395_130r'
    toks=N.tokens(page); ref=N.slip('slip_395_131r_reading_top.txt')
    dec=decode(toks,table); s=S(dec,ref)
    rng=random.Random(20261128); keys=sorted(table); vals=[table[k] for k in keys]; ctrl=[]
    for k in range(1000):
        v=vals[:]; rng.shuffle(v); ctrl.append(S(decode(toks,dict(zip(keys,v))),ref))
    ctrl.sort()
    print('page',page,'symbols',len(toks),'decoded letters',len(dec),'unknown',dec.count('?'))
    print('decode:',dec)
    print('S = %.3f; controls max %.3f, 99.9th pct %.3f, mean %.3f'%(s,ctrl[-1],ctrl[998],sum(ctrl)/1000))
    print('PASS' if (s>=0.70 and s>ctrl[-1]) else 'FAIL','(rule: S >= 0.70 and S above the maximum of the 1000 controls)')
