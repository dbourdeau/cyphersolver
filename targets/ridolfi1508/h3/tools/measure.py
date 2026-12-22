# measure.py KEY CHIFFRE GLOSE : fonctions de measure_orig.py (inchangées), graine 22121508
import sys,random,runpy,io,contextlib,difflib,re
src=open(__file__.replace('measure.py','measure_orig.py'),encoding='utf8').read().split('k=load(sys.argv[1])')[0]
exec(src)
k=load(sys.argv[1]); toks=[t for l in lines(sys.argv[2]) for t in l.split()]; ref=norm(' '.join(lines(sys.argv[3])))
d=norm(dec(toks,k)); a=acc(d,ref)
rng=random.Random(22121508); ks=list(k); vs=[k[x] for x in ks]; c=[]
for i in range(200):
    v=vs[:]; rng.shuffle(v); c.append(acc(norm(dec(toks,dict(zip(ks,v)))),ref))
c.sort(); print('decode:',d); print('ref   :',ref)
print('signes %d ; inconnus %d ; ref %d lettres'%(len(toks),sum(t not in k for t in toks),len(ref)))
print('accord %.3f ; temoins max %.3f moy %.3f ; marge %.3f'%(a,c[-1],sum(c)/200,a-c[-1]))
print('precision (couvert/decode) %.3f'%(a*len(ref)/len(d)))
print('CRITERE >=0.85 et >=max+0.30 :',a>=.85 and a>=c[-1]+.30)
