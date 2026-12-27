"""Simple systems on further strings, with a null-rune test. usage: python -I runetest2.py <srdb xml dir>"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import random
from runelm import *
recs=load(sys.argv[1]); skip=('Sö 93','Vg 19','N 352')
lm=LM([r for r in recs if r[0] not in skip]); print(lm.n,'runes in the model')
def nulls(name,x,N=1000):
    x=''.join(c for c in norm(x) if c in FU)
    def best(y): return max((lm.score(y.replace(c,'')),c) for c in set(y))
    b=best(x); rnd=random.Random(4); B=[]
    # control: remove one rune, put it back at random places, then ask whether the best null gain is as large
    for _ in range(N):
        y=list(x); rnd.shuffle(y); y=''.join(y); B.append(best(y)[0]-lm.score(y))
    g=b[0]-lm.score(x)
    print(f'   null rune: best {b[1]} gives {x.replace(b[1],"")} ({b[0]:.3f}, gain {g:.3f}); shuffled controls with as large a gain {sum(v>=g for v in B)/N:.3f}')
for nm,x in (('Sö 93 Berga','naʀrʀiʀʀlefauinisʀnmikaurþaoþyilʀauamnktiaraʀlikuitf'.replace('ʀ','R')),
             ('Vg 19 Gösslunda','tuarRburfuenþuaisRRrþuaRnuRtbrhakrtaiR'),
             ('Sl 91 side B','isiiiuuii'),('Sl 76 side d','tnfrmfli'),('N B406','')):
    if not x: continue
    test_string(lm,nm,x,N=400); nulls(nm,x)
