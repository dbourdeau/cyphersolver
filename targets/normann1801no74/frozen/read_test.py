"""Is a cipher read by the key? Language score of the letters decoded from the number runs, against shuffled keys.
usage: read_test.py key.tsv cipher.txt [first_line_regex]"""
import sys,re,gzip,json,math,random,unicodedata
from collections import Counter
def nm(s): return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower().replace('ß','ss'))).replace('j','i').replace('y','i')
def words(l):
    d=json.load(gzip.open(l+'.json.gz'));
    c=Counter()
    for w,n in d.items():
        if isinstance(n,(int,float)) and nm(w): c[nm(w)]+=n
    return c
def model(l):
    c=words(l); rng=random.Random(1); ws=list(c); t=''.join(rng.choices(ws,[c[w] for w in ws],k=200000))
    n3=Counter(t[i:i+3] for i in range(len(t)-2)); n2=Counter(t[i:i+2] for i in range(len(t)-1)); n1=Counter(t); N=len(t)
    def p(a,b,x): 
        u=(n1[x]+1)/(N+26); q=(n2[b+x]+5*u)/(n1[b]+5); return math.log((n3[a+b+x]+5*q)/(n2[a+b]+5))
    return {a+b+x:p(a,b,x) for a in map(chr,range(97,123)) for b in map(chr,range(97,123)) for x in map(chr,range(97,123))}
def runs(path):
    """numbers only; a run ends at any letter code, clear word or section break; punctuation and [?] ignored, struck-out marks end a run"""
    out=[];r=[]
    for l in open(path,encoding='utf8'):
        if l[0]=='#': 
            if r: out.append(r); r=[]
            continue
        if '\t' in l: l=l.split('\t',1)[1]; l=re.sub(r'\{[^}]*\}',' ; ',l)
        l=re.sub(r'\[[^\]]*\]',' ; ',l.replace('[?]','')); l=re.sub(r'[|/:,]|;(?=\s*\d)|(?<=\d);',' ',l)
        for x in l.split():
            y=x.strip('.')
            if y.isdigit(): r.append(y)
            elif y and r: out.append(r); r=[]
    if r: out.append(r)
    return out
def ev(R,k,M):
    s=n=0
    for r in R:
      for d in ''.join(k.get(x,'?') for x in r).split('?'):   # a number not in the key ends the run
        if len(d)<3: continue
        s+=max(sum(m[d[i-2:i+1]] for i in range(2,len(d))) for m in M); n+=len(d)-2
    return s/max(n,1),n
if __name__=='__main__':
    key={}
    for l in open(sys.argv[1],encoding='utf8').read().splitlines()[1:]:
        c,kd,v=l.split('\t')[:3]
        if c.isdigit(): key[c]=v
    M=[model('de'),model('fr')]; R=runs(sys.argv[2]); tot=sum(map(len,R)); kn=sum(x in key for r in R for x in r)
    s,n=ev(R,key,M); print(f'{sys.argv[2]}: numbers {tot}, in key {kn} ({kn/tot:.0%}), letter triples {n}, score {s:.3f}')
    rng=random.Random(1801); xs=sorted(key,key=int); ls=[x for x in xs if key[x]]; ok=True
    for name,pool in (('all values shuffled',xs),('letters shuffled, nulls kept',ls)):
        c=[]
        for _ in range(1000):
            v=[key[x] for x in pool]; rng.shuffle(v); q=dict(key); q.update(zip(pool,v)); c.append(ev(R,q,M)[0])
        mu=sum(c)/1000; sd=(sum((x-mu)**2 for x in c)/999)**.5; z=(s-mu)/sd; ok&=s>max(c) and z>=4
        print(f'  {name}: mean {mu:.3f} sd {sd:.3f} best {max(c):.3f} z {z:.1f}')
    print('  PASS' if ok else '  FAIL')
