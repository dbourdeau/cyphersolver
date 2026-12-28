"""Bari, San Nicola, altar plate: what kind of letters are these? usage: bari.py latlib.zip
Letter counts against (a) running Latin, (b) Latin word initials; then neighbour statistics with shuffled controls."""
import sys,zipfile,re,random,unicodedata,math
from collections import Counter
sys.stdout.reconfigure(encoding='utf-8')
rows={}
for l in open(sys.path[0]+'/bari.txt',encoding='utf-8'):
    k,*v=l.split(); rows[k]=''.join(v)
for k,s in rows.items(): print(k,len(s))
T=''.join(rows.values()); n=len(T); print('total',n,Counter(T).most_common())
ic=lambda s: sum(v*(v-1) for v in Counter(s).values())/len(s)/(len(s)-1)
print('IC',round(ic(T),4))
z=zipfile.ZipFile(sys.argv[1]); words=[]
for f in z.namelist():
    if f.endswith('.txt'):
        t=unicodedata.normalize('NFD',z.read(f).decode('utf-8','replace').lower()); t=''.join(c for c in t if not unicodedata.combining(c))
        words+=re.findall(r'[a-z]+',t.replace('j','i').replace('u','v').replace('k','c').replace('y','i'))
A='ABCDEFGHILMNOPQRSTVX'
def dist(s):
    c=Counter(s.upper()); N=sum(c[a] for a in A); return {a:(c[a]+.5)/(N+10) for a in A}
run=dist(''.join(words[:400000])); ini=dist(''.join(w[0] for w in words)); fin=dist(''.join(w[-1] for w in words))
obs=Counter(T)
for nm,d in (('running',run),('initials',ini),('finals',fin)):
    print(nm,'chi2',round(sum((obs[a]-n*d[a])**2/(n*d[a]) for a in A)),'log-lik/letter',round(sum(obs[a]*math.log(d[a]) for a in A)/n,3))
print('letter obs init run'); print(' '.join(f'{a}:{obs[a]/n:.3f}/{ini[a]:.3f}/{run[a]:.3f}' for a in A))
# neighbour structure: mutual information of adjacent letters v shuffles inside each row
def mi(rs):
    c=Counter();a=Counter();b=Counter()
    for s in rs:
        for x,y in zip(s,s[1:]): c[x+y]+=1;a[x]+=1;b[y]+=1
    N=sum(c.values()); return sum(v/N*math.log2(v*N/a[k[0]]/b[k[1]]) for k,v in c.items())
random.seed(3)
R=[rows[k] for k in ('top1','top2','top3','bot1','bot2','bot3')]
o=mi(R); sh=[mi([''.join(random.sample(s,len(s))) for s in R]) for _ in range(400)]
print('MI adjacent',round(o,3),'shuffled mean',round(sum(sh)/400,3),'p',sum(x>=o for x in sh)/400)
def reps(rs,L):
    c=Counter(s[i:i+L] for s in rs for i in range(len(s)-L+1)); return sum(v-1 for v in c.values() if v>1),[(k,v) for k,v in c.most_common(14) if v>1]
for L in (2,3,4,5):
    o,l=reps(R,L); sh=[reps([''.join(random.sample(s,len(s))) for s in R],L)[0] for _ in range(300)]
    print('repeats',L,o,'shuffled',round(sum(sh)/300,1),'p',sum(x>=o for x in sh)/300,l)
dbl=lambda rs: sum(x==y for s in rs for x,y in zip(s,s[1:]))
sh=[dbl([''.join(random.sample(s,len(s))) for s in R]) for _ in range(400)]; print('doubles',dbl(R),'shuffled',sum(sh)/400)
