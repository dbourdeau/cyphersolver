# Scan for groups whose occurrences are concentrated in a narrow calendar window (month names, seasonal words).
from corp import *
import datetime, numpy as np, random
random.seed(2)
def doy(k):
    d=T[k]['date']
    if not d or d=='None': return None
    y,m,dd=map(int,d.split('-')); return datetime.date(2001,m,dd).timetuple().tm_yday
for h in ('H1','H2'):
    tel={k:doy(k) for k in H[h] if doy(k)}
    days=list(tel.values())
    occ=collections.defaultdict(set)
    for k in tel:
        for g in H[h][k]: occ[g].add(k)
    # exclude duplicate telegram pairs (same text) by treating same-day telegrams as one
    res=[]
    for g,ks in occ.items():
        ds=sorted(set(tel[k] for k in ks))
        if len(ds)<3: continue
        span=max(ds)-min(ds)
        # null: probability that len(ds) random telegram-days fall within such a span
        cnt=0;N=3000
        ud=sorted(set(days))
        for _ in range(N):
            s=random.sample(ud,len(ds))
            if max(s)-min(s)<=span: cnt+=1
        res.append((cnt/N,g,len(ds),span,[T[k]['date'] for k in sorted(ks,key=lambda k:T[k]['date'])]))
    res.sort()
    print('==',h,'groups tested',len(res))
    for r in res[:14]: print('  p=%.4f %s n=%d span=%dd %s'%r)
