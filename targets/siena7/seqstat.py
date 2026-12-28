"""Sequential structure of sign files: adjacent-pair mutual information and repeats against shuffles (within the whole text)."""
import sys,re,random,collections,math
def load(f):
    r=[]
    for l in open(f,encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        for p in re.split(r'\[[^\]]*\]',l):
            t=[x for x in p.split() if x!='.']
            if t: r.append(t)
    return r
def stats(r):
    b=collections.Counter(); t=collections.Counter(); g2=collections.Counter()
    for x in r:
        for i in range(len(x)-1): b[x[i],x[i+1]]+=1
        for i in range(len(x)-2): t[tuple(x[i:i+3])]+=1; g2[x[i],x[i+2]]+=1
    pr=sum(v*(v-1)/2 for v in b.values()); tr=sum(v*(v-1)/2 for v in t.values()); p2=sum(v*(v-1)/2 for v in g2.values()); dbl=sum(v for (a,c),v in b.items() if a==c)
    return pr,tr,p2,dbl
rnd=random.Random(1)
for f in sys.argv[1:]:
    r=load(f); o=stats(r); fl=[s for x in r for s in x]; n=len(fl); ic=sum(v*(v-1) for v in collections.Counter(fl).values())/n/(n-1)
    sh=[]
    for _ in range(1000):
        rnd.shuffle(fl); k=0; q=[]
        for x in r: q.append(fl[k:k+len(x)]); k+=len(x)
        sh.append(stats(q))
    out=[]
    for i,nm in enumerate(['pairs','triples','skip-pairs','doubled']):
        m=sum(s[i] for s in sh)/len(sh); sd=(sum((s[i]-m)**2 for s in sh)/len(sh))**.5
        out.append('%s %d (shuffled %.1f, z %.1f)'%(nm,o[i],m,(o[i]-m)/max(sd,.01)))
    print(f.split('/')[-1],'n',n,'signs',len(set(fl)),'IC %.4f'%ic,'; '.join(out))
