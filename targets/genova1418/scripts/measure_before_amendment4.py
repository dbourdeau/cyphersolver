"""The single run on the held-out images (PROTOCOL.md, AMENDMENT-1.md, AMENDMENT-2.md)."""
import sys,datetime; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
P=H/'MEASURE.txt'; assert not P.exists(),'already measured'
model(); out=[f'run {datetime.datetime.now():%Y-%m-%d %H:%M:%S}']
tr=lambda x,k: int(x*10**k)/10**k
for nm,ps in (('1418,9 images 2-5',['A02','A03','A04','A05']),('1418,10 image 2',['B02']),('1418,14 images 2-5',['C02','C03','C04','C05'])):
    R=[r for q in ps for r in rows(H/f'copies/final/{q}.txt')]
    for kn,K,kinds in (('K0 published key, unchanged (decides)',K0,'CV'),('K1 with the next-letter rule',K1,'CVL')):
        n,v=cover(R,K); short=n<300; N_=2000 if short else 200
        s,l,d=stat(R,K,kinds,N_)
        c,w=d['C'],d['V']; ok=v/max(n,1)>=.8 and c['above']==0 and w['above']==0 and (short or (c['z']>=4 and w['gap']>=.3))
        out.append(f"{nm} | {kn}: signs {n} valued {v} ({tr(100*v/max(n,1),1)} %) letters {l} score {s:.3f} controls {N_}/family{' SHORT-TEXT RULE' if short else ''} => {'PASS' if ok else 'FAIL'}")
        for k in kinds: out.append(f"    {k}: best control {d[k]['max']:.3f} gap {d[k]['gap']:.3f} z {tr(d[k]['z'],2)} controls at or above the key {d[k]['above']}")
P.write_text('\n'.join(out)+'\n'); print('\n'.join(out))
