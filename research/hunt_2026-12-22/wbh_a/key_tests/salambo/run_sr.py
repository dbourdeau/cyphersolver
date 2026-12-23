"""Second reader's order test (wbh_b/order_test/second_reader/run2.py) on lane wbh_a's letter texts."""
import sys,random,time,re,numpy as np
SR='C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/wbh_b/order_test/second_reader'
sys.path.insert(0,SR); sys.path.insert(0,SR+'/..')
import run2 as R
from test import load
T={}
for f in ('sal/msgs.txt','sal/rai.txt','sal/rai2.txt'): T.update(load(f))
CELLS={'44228':228,'22910':910,'50437':437}
O=R.harvest(); print(len(O),'orders incl inverses',flush=True); it=5000
for lab,t in T.items():
    t=re.sub('[^a-z]','',t)
    for L in sorted({len(t),CELLS.get(lab,len(t))}):
        if L<len(t): continue
        s=np.array([ord(z)-97 for z in t]); t0=time.time()
        f=lambda o,sd: max((R.sc(s,L,np.array(o),R.M,it,sd+j) for j in range(3)),key=lambda x:x[0])
        res=sorted(((f(o,1),nm,o) for o,nm in O.items()),key=lambda x:-x[0][0])
        rng=random.Random(5); nul=[]; ks=list(O)
        for j in range(170):
            o=list(rng.choice(ks)); rng.shuffle(o); nul.append(f(o,100+j)[0])
        nul.sort()
        print(lab,'L',L,'letters',len(t),'top',[(round(r[0][0],1),r[1][:60]) for r in res[:3]],'null max %.1f med %.1f'%(nul[-1],nul[85]),'%.0fs'%(time.time()-t0),flush=True)
        if res[0][0][0]>nul[-1]: print('   ',R.plain(s,L,res[0][2],res[0][0][1])[:700],flush=True)
