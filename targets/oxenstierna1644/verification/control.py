import random,re
src=open('./ox/screen.py').read().split("keys={}")[0]
exec(src)
base={}
for l in open(B+'targets/spens1626/key.tsv').read().splitlines()[1:]:
    c=l.split('\t')
    if c[0].isdigit() and int(c[0])<100: base[int(c[0])]=c[1]
print(len(base))
S=[(round(score(base,s)[0],3),s,score(base,s)[2]) for s in range(-24,25)]
for x in sorted(S,reverse=True)[:4]: print(x)
real=score(base,5)[0]
# controls that keep the period: the 24 residues get shuffled letters (20 letters + 4 empty)
res=sorted({k%24 for k in base}); let={r:next(base[k] for k in base if k%24==r) for r in res}
R=random.Random(20261222); m=0;ge=0;N=20000
allr=list(range(24)); vals=[let.get(r) for r in allr]
for _ in range(N):
    R.shuffle(vals); k={c:vals[c%24] for c in base if vals[c%24]}
    t=score(k,0)[0]; m=max(m,t); ge+=t>=real
print('real',real,'controls (period kept, letters shuffled) max',m,'>=real',ge,'/',N)
# the last 25 groups alone: Latin cover
tail=r2[14:]; W=lex['la']; f=lambda k,s:cover(''.join(k.get(x+s,'') for x in tail),W)/len(tail)
rt=f(base,5); mm=0
for _ in range(N):
    R.shuffle(vals); mm=max(mm,f({c:vals[c%24] for c in base if vals[c%24]},0))
print('tail',''.join(base.get(x+5,'_') for x in tail),rt,'controls max',mm)
