"""Descriptive, after the run: where cursive letters stand on the held-out pages, and what single wrong assumption would do (leave-one-letter score)."""
import sys; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
model()
for nm,ps in (('1418,9',['A02','A03','A04','A05']),('1418,14',['C02','C03'])):
    R=[r for q in ps for r in rows(H/f'copies/final/{q}.txt')]; base,_=score(segs(R,K1)); c=Counter()
    for _,ts in R:
        for t in ts:
            m=TOK.match(t or '')
            if m and m[1] in NEXT and not (m[1]+m[2] in CODES) : c[m[1]]+=1
    print(nm,'cursive letters as consonants:',sum(c.values()),dict(c))
    for L in c:
        rk=[]
        for v in 'bcdfghjlmnpqrstvxz':
            K=dict(K1,l=dict(K1['l'],**{L:v})); rk.append((score(segs(R,K))[0],v))
        rk.sort(reverse=True); own=K1['l'][L]; pos=[i for i,(s,v) in enumerate(rk,1) if v==own[0]]
        print('  ',L,'n',c[L],'rule',own,'rank of the rule value among 18:',pos,'best',[v for _,v in rk[:3]])
