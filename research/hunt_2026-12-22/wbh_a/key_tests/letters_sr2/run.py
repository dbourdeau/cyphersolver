"""Second reader (22 Dec 2026): wbh_b's order test (order_test/second_reader/run2.py: every column order in targets/*/key*.json
and its inverse, with column drift, against 170 shuffled held orders) on the two-pass consensus texts of lane wbh_a's letter
messages (test_texts.json; '?' = letters on which the two passes differ, scored as unknown). Usage: run.py <shard> <nshards>"""
import sys,json,random,time,numpy as np
SR='C:/Users/dbour/cypher-hunt500b/research/hunt_2026-12-22/wbh_b/order_test/second_reader'
sys.path.insert(0,SR); sys.path.insert(0,SR+'/..')
import run2 as R
from texts2 import X as CTL
T=json.load(open(__file__.replace('run.py','test_texts.json')))
jobs=[(k,L,v['text']) for k,v in sorted(T.items()) for L in v['cells']]
jobs.append(('ctl95949',949,CTL['ctl95949','949'][0]))
sh,ns=int(sys.argv[1]),int(sys.argv[2])
O=R.harvest(); it=5000
for n,(lab,L,t) in enumerate(jobs):
    if n%ns!=sh: continue
    s=np.array([ord(z)-97 if 'a'<=z<='z' else 26 for z in t]); t0=time.time()
    f=lambda o,sd: max((R.sc(s,L,np.array(o),R.M,it,sd+j) for j in range(3)),key=lambda x:x[0])
    res=sorted(((f(o,1),nm,o) for o,nm in O.items()),key=lambda x:-x[0][0])
    rng=random.Random(5); nul=[]; ks=list(O)
    for j in range(170):
        o=list(rng.choice(ks)); rng.shuffle(o); nul.append(f(o,100+j)[0])
    nul.sort()
    print(lab,'L',L,'cells',len(t),'top',[(round(r[0][0],1),r[1][:60]) for r in res[:3]],'null max %.1f med %.1f'%(nul[-1],nul[85]),'%.0fs'%(time.time()-t0),flush=True)
    if res[0][0][0]>nul[-1]: print('   ',R.plain(s,L,res[0][2],res[0][0][1])[:600],flush=True)
