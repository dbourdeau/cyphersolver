import re,glob,collections,random,sys
def norm(s): return re.sub('[^a-z]','',s.lower().replace('ij','y').replace('j','i').replace('v','u').replace('w','w'))
def key(p):
    d={}
    for l in open(p,encoding='utf-8').read().split('\n')[1:]:
        if l: c,v=l.split('\t')[:2]; d[c]=v
    return d
def runs(p,labs,k):
    """runs of letters; clear text, struck text, words codes, unknown codes and doubtful codes end a run / count as missed"""
    R=[];miss=0;run=''
    for l in open(p,encoding='utf-8'):
        if l[0]=='#': continue
        lab=l.split()[0]
        if not labs(lab): continue
        for t in re.findall(r'\{[^}]*\}|\[struck[^\]]*\]|\S+',l[len(lab):]):
            if t[0]=='[': continue
            if t[0]=='{': R.append(run);run='';continue
            v=k.get(t.strip('?'))
            if v is not None and len(v)==1: run+=v
            elif v=='' : continue
            elif int(t.strip('?'))>130: R.append(run);run=''
            else: miss+=1;R.append(run);run=''
    R.append(run)
    return [r for r in R if r],miss
W=collections.Counter()
for p in sorted(glob.glob('../../../OUTIL-NL-2312/dl/*/text.txt')):
    for w in re.findall(r"[A-Za-z]+",open(p,encoding='utf-8',errors='ignore').read()): W[norm(w)]+=1
MINC,MINL=int(sys.argv[1]),int(sys.argv[2])
OK2={'en','de','te','in','is','op','an','of','om','by','my','hy','ick','ue','so','ia','al','se','er','uw','nu','na','da'}
LEX={w for w,c in W.items() if c>=MINC and (len(w)>=MINL or (len(w)==2 and w in OK2))}
ML=18
def cover(r):
    n=len(r);b=[0]*(n+1)
    for i in range(1,n+1):
        b[i]=b[i-1]
        for L in range(2,min(ML,i)+1):
            if r[i-L:i] in LEX: b[i]=max(b[i],b[i-L]+L)
    return b[n]
def score(p,labs,k):
    R,m=runs(p,labs,k);n=sum(map(len,R))+m
    return sum(map(cover,R))/n,n
def test(p,labs,k,seed=16751204,N=200):
    s,n=score(p,labs,k);one=[c for c in k if len(k[c])==1];rnd=random.Random(seed);r=[]
    for _ in range(N):
        v=[k[c] for c in one];rnd.shuffle(v);r.append(score(p,labs,{**k,**dict(zip(one,v))})[0])
    return s,n,sum(r)/N,max(r)
