"""Fit the Kod St I vocabulary (targets/kodst1920) to the 632/3 telegrams re-divided into four-digit units.
python kodst_test.py ; the target's rule: margin >= 12 and best score at least 15 above the best null."""
import sys,random,pathlib
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[2]/'targets/kodst1920'))
import os; sys.dont_write_bytecode=True
import fit
lp,c=fit.frame_logp()
R={r[0]:r[4].split() for r in (l.strip().split('|') for l in open(H/'sztgen_transcription.txt') if l[0]!='#')}
for p,cut in (('73',(0,0)),('73',(1,1)),('73',(1,0)),('66',(1,1)),('69',(1,1))):
    g=R[p]; s=''.join(g[cut[0]:len(g)-cut[1]]); u=[s[i:i+4] for i in range(0,len(s)-3,4)]
    t,sc,m=fit.search(u,lp); r=random.Random(1); n=[]
    for _ in range(4): n.append(float(fit.totals([''.join(r.sample(x,4)) for x in u],lp).max()))
    print(p,cut,len(u),t,round(sc,1),'margin',round(m,1),'null max',round(max(n),1),flush=True)
