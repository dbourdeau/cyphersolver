"""Within-word rearrangement test for divided runic texts (Sö 93, Vg 19). usage: python -I wordtest.py <srdb xml dir>"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import random
from runelm import *
recs=load(sys.argv[1]); lm=LM([r for r in recs if r[0] not in ('Sö 93','Vg 19')])
def ops():
    yield 'plain',lambda w:w
    yield 'reversed',lambda w:w[::-1]
    yield 'pairs swapped',lambda w:''.join(w[i:i+2][::-1] for i in range(0,len(w),2))
    yield 'odd then even',lambda w:w[::2]+w[1::2]
    yield 'even then odd',lambda w:w[1::2]+w[::2]
    yield 'halves swapped',lambda w:w[len(w)//2:]+w[:len(w)//2]
    for k in (1,2,3,-1,-2,-3): yield f'rotated {k}',lambda w,k=k:w[k%len(w):]+w[:k%len(w)]
    yield 'outside in',lambda w:''.join(w[i//2] if i%2==0 else w[-1-i//2] for i in range(len(w)))
    yield 'inside out',lambda w:''.join(w[i//2] if i%2==0 else w[-1-i//2] for i in range(len(w)))[::-1]
def sc(ws): return sum(lm.score(w)*len(w) for w in ws if w)/sum(map(len,ws))
def best(ws): return sorted(((sc([f(w) for w in ws]),n,' '.join(f(w) for w in ws)) for n,f in ops()),reverse=True)
for nm,ws in (('Sö 93','naRrRiR Rlifauin isRnmik aurþao þuilR auamnkti ara Rliku itf'.split()),
              ('Sö 93 without R','narri lifauin isnmik aurþao þuil auamnkti ara liku itf'.split()),
              ('Vg 19','tua rRbur fuin þua isR þuaRnu Rtbrhakr taiR'.split()),
              ('check: reversed words','itsir niats aniþ ritfi ruþaf nis naþuk'.split())):
    b=best(ws); print('==',nm,'(as it stands %.3f)'%sc(ws))
    for x in b[:4]: print('   %.3f %-14s %s'%x)
    rnd=random.Random(5); N=1000; k=0
    for _ in range(N):
        s=[]
        for w in ws: l=list(w); rnd.shuffle(l); s.append(''.join(l))
        k+=best(s)[0][0]>=b[0][0]
    print('   shuffled within words, as good or better: %.3f'%(k/N))
