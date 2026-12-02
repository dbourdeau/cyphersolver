"""Babbi round 2 held-out test on 444 c. 113 (figure lines), run once after the freeze. Claude Opus 5.5, 28 Nov 2026.
S = matched letters / decoded letters along an edit-distance alignment of the decode to my reading of the interlinear
words of 444 c. 113 (free end gaps on the reference side; '?' never matches); controls = 1000 shuffled round-2 tables
(seed 20261128). Pass: S >= 0.50 and S above the maximum of the controls.
Secondary (reported, not in the rule): share of decoded letters inside words of 4+ letters from a fixed Italian list
(upstream lang/lexicons/it.json.gz, words of 4+ letters with count >= 5, j->i, v->u), same controls."""
import os,sys,json,random,re
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from b2_lib import *
import nucci_test as NT
def strict_cover(text):
    L={w for w in B.lexicon() if len(w)>=4}; t=text; n=len(t); best=[-1]*(n+1); best[0]=0
    for i in range(n):
        if best[i]<0: continue
        if best[i]>best[i+1]: best[i+1]=best[i]
        for j in range(i+4,min(n,i+16)+1):
            w=t[i:j]
            if '?' in w: break
            if w in L and best[i]+len(w)>best[j]: best[j]=best[i]+len(w)
    return best[n]/max(1,n)
def dec(page,table): return B.norm_it(''.join(B.decode_page(os.path.join(ROOT,'transcripts',page+'.txt'),table)))
if __name__=='__main__':
    T2=json.load(open(os.path.join(H,'table_round2.json')))['table']
    page=sys.argv[1] if len(sys.argv)>1 else 'S_444_113'
    ref=''.join(units(os.path.join(H,'slip_444_113_interlinear_reading.txt')))
    d=dec(page,T2); s=NT.S(d,ref); w=strict_cover(d)
    rng=random.Random(20261128); ks=sorted(T2); vs=[T2[k] for k in ks]; cs=[];cw=[]
    for _ in range(1000):
        v=vs[:]; rng.shuffle(v); dc=dec(page,dict(zip(ks,v))); cs.append(NT.S(dc,ref)); cw.append(strict_cover(dc))
    cs.sort(); cw.sort()
    print('page',page,'decoded letters',len(d),'unknown',d.count('?')); print('decode:',d)
    print('S = %.3f; controls max %.3f, 99.9th pct %.3f, mean %.3f'%(s,cs[-1],cs[998],sum(cs)/1000))
    print('PASS' if (s>=0.50 and s>cs[-1]) else 'FAIL','(rule: S >= 0.50 and S above the maximum of the 1000 controls)')
    print('secondary: 4+ letter word share %.3f; controls max %.3f mean %.3f'%(w,cw[-1],sum(cw)/1000))
