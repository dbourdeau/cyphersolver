"""Soehlde bell (lost 1920): letters from Mithoff's plate, tests against corpora. usage: soehlde.py <vulgate> <german>"""
import re,sys,math,random,collections
from swords import nrm
T='MARIA/UUESR/DODOENRMDONDENRMARINQUUESR/ACGNQUUESR/LCGNQUUESR/LUUESR/LCGNOICGNOF/GENU'  # W counted as one U here
raw='MARIA[]VWESR+ DODOENRMDONDENRMARINQVWESR+ ACGNQVWESR+ LCGNQVWESR+ LVWESR+ LCGNOICGNOF / GENV'
L=re.sub('[^A-Z]','',raw); print(len(L),'letters',collections.Counter(L).most_common())
F=[nrm(x) for x in re.sub(r'\[\]|\+|/',' ',raw).split()]
types=[ 'maria','uuesr','dodoenrmdondenrmarinquuesr','acgnquuesr','lcgnoicgnof','genu']
random.seed(1)
for name,p in (('Latin',sys.argv[1]),('German',sys.argv[2])):
    t=nrm(open(p,encoding='utf8',errors='replace').read(6000000)); u=collections.Counter(t); N=len(t); b=collections.Counter(zip(t,t[1:]))
    def sc(X): 
        v=[math.log((b[(a,c)]+.5)/(N+300))-math.log((u[a]+1)*(u[c]+1)/N/N) for f in X for a,c in set(zip(f,f[1:]))]; return sum(v)/len(v)
    X=['dodoenrmdondenrmarinquuesr','acgnquuesr','lcgnoicgnof','genu']   # MARIA left out, repeats once
    o=sc(X); r=sc([x[::-1] for x in X]); c=[sc([''.join(random.sample(x,len(x))) for x in X]) for _ in range(3000)]
    g=[sc([t[i:i+len(x)] for x in X for i in [random.randrange(N-50)]]) for _ in range(500)]; g.sort()
    print(name,'score %.3f, p forwards %.3f, backwards %.3f; genuine text %.3f (95%% %.3f to %.3f)'%(o,sum(x>=o for x in c)/3000,sum(x>=r for x in c)/3000,sum(g)/500,g[12],g[487]))
