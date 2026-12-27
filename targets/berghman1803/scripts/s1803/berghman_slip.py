"""Run from the berghman1803 project folder layout (work/, settled/, reading/ as in the working copy); kept here as the record of the Berghman test in NOTES.
"""
"""berghman_slip.py: does the Berranger slip rule (key goes back to its first letter at a word start) close any of Berghman's open words?
Uses the berghman1803 settled sources, run rule, alternatives and lexicon unchanged (key BEST 2,5,18,19). For each run: R0 = frozen
running key from B; R1 = may go back to B at any word start inside a run (penalty 1 per restart). Reports words that are not read
(tier N, S, 1, W, P) in reading/R_*.tsv but give a lexicon word on the R1 path, and the same gain for random wrong keys.
usage: berghman_slip.py NRANDOM SEED"""
import sys,os,re,random,glob
B=os.path.abspath('../berghman1803_2026-12-25'); os.chdir(B); sys.path.insert(0,B+'/code')
import decode
from tiers import alts,LEX,prep,nlet
from decode import runs,A
def dec(w,ph,K):
    o='';k=ph
    for c in decode.norm(w):
        if c in A: o+=A[(A.index(c)-K[k%4])%25]; k+=1
        elif c=='?': o+='?'; k+=1
        else: o+=c
    return o
def dp(run,K,rule):
    st={0:(0.0,[])}
    for wi,w in enumerate(run):
        As=alts(w); cand={}
        for p,(sc,path) in st.items():
            for q,r in ([(p,0)]+([(0,1)] if rule=='R1' and wi>0 and p!=0 else [])):
                for a in As:
                    o=dec(a,q,K); g=1 if (len(o)>=2 and o in LEX) else 0
                    np=(q+nlet(a))%4; s=sc+g-r
                    if np not in cand or s>cand[np][0]: cand[np]=(s,path+[(a,o,g,r)])
        st=cand
    return max(st.values(),key=lambda x:x[0])[1]
docs=[]
for f in sorted(glob.glob('reading/R_*.tsv')):
    i=f.split('R_')[1][:-4]
    if i.startswith('C') or i.startswith('S1803'): continue
    src=next((s for s in (f'settled/M3_{i}.txt',f'settled/M_{i}.txt',f'settled/S_{i}.txt') if os.path.exists(s)),None)
    if not src: continue
    rows=[l.rstrip('\n').split('\t') for l in open(f)][1:]
    docs.append((i,runs(prep(open(src).read())),rows))
def total(K,rule,collect=False):
    tot=0;gains=[]
    for i,rs,rows in docs:
        n=0
        for r in rs:
            p=dp(r,K,rule)
            for (a,o,g,rr) in p:
                tot+=g
                if collect and n<len(rows):
                    row=rows[n]; gains.append((i,row[0],row[1],o,g,rr,row[3],row[4],row[5] if len(row)>5 else ''))
                n+=1
    return tot,gains
BEST=(2,5,18,19)
t0,g0=total(BEST,'R0',True); t1,g1=total(BEST,'R1',True)
print('true key: R0',t0,'R1',t1,'gain',t1-t0)
new=[(x,y) for x,y in zip(g0,g1) if y[4] and not x[4]]
lost=[(x,y) for x,y in zip(g0,g1) if x[4] and not y[4]]
print('words gained on R1 path that are not read (N/S/1/W/P/?) in R files:')
for x,y in new:
    if y[6] not in ('R','B'): print('  ',y[0],y[1],y[2][:30],'->',y[3],'| tier',y[6],'| note',y[8][:60])
print('gained words already read by hand judgement or other path:',sum(1 for x,y in new if y[6] in ('R','B')),' lost:',len(lost))
N=int(sys.argv[1]); rng=random.Random(int(sys.argv[2])); gs=[]
for _ in range(N):
    K=tuple(rng.randrange(25) for _ in range(4))
    if K==BEST: continue
    a,_=total(K,'R0'); b,_=total(K,'R1'); gs.append(b-a)
gs.sort(); print('random keys: gain R1-R0 mean %.1f p95 %d max %d (n=%d)'%(sum(gs)/len(gs),gs[int(.95*len(gs))],gs[-1],len(gs)))
