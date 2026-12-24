"""Held additives and pair statistics on MLAWA, BULBA, VOLGA. python key_tests.py (worktree root)"""
import sys,random
from collections import Counter
sys.path.insert(0,'research/hunt_2026-12-23/wbh_z1'); sys.stdout.reconfigure(encoding='utf8')
from transcriptions import T
from zarnica import K
CNT={f'{i:05d}' for i in range(25,400,25)}
def ic(p): c=Counter(p); n=len(p); return 100*sum(v*(v-1) for v in c.values())/n/(n-1)
def stat(s): return max(ic([s[i:i+2] for i in range(o,len(s)-1,2)]) for o in(0,1))
def add(s): 
    r=[]
    for a in('128732','237821','015243'):
        for ph in range(6):
            for sg in(1,-1):
                r.append((stat(''.join(str((int(x)+sg*int(a[(i+ph)%6]))%10) for i,x in enumerate(s))),a,ph,sg))
    return max(r)
random.seed(2)
for k in T:
    s=''.join(x for x in T[k].split() if x not in CNT and '?' not in x)
    c=Counter(s); chi=sum((c[d]-len(s)/10)**2/(len(s)/10) for d in '0123456789')
    m=[];m2=[]
    for _ in range(200):
        q=''.join(random.sample(s,len(s))); m.append(stat(q)); 
        if _<40: m2.append(add(q)[0])
    p=[s[i:i+2] for i in range(0,len(s)-1,2)]
    print(f"{k:15} digits {len(s)} chi2 {chi:.1f} (9 df, 5% = 16.9) pair IC {stat(s):.2f} (shuffled max {max(m):.2f}); additives best {add(s)[0]:.2f} (shuffled max {max(m2):.2f}); 85 at pairs {p.count('85')}/{len(p)}")
