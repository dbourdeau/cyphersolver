import csv,random,re,sys
key={}
for l in open('key_v1.tsv'):
    if l.startswith('#') or not l.strip(): continue
    s,v,src=l.rstrip('\n').split('\t'); key[s]=(v,src[0])
runs=[l.rstrip('\n').split('\t') for l in open('holdout_f26-27.tsv')]
def norm(s):
    s=re.sub('[^a-z?]','',s.lower()); return s.replace('j','i').replace('y','i').replace('v','u')
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
def look(t,k):
    if t in k: return k[t]
    m=re.match(r'(\d+)$',t)   # accent absent in the transcription
    if m:
        c={k[t+d] for d in 'gamc' if t+d in k}
        if len(c)==1: return c.pop()
def score(k,only=None):
    A=B='' 
    for i,c,g in runs:
        if only and i not in only: continue
        A+=norm(''.join(look(t,k) or '?' for t in c.split())); B+=norm(g)
    return 1-lev(A,B)/max(len(A),len(B)),len(B)
def report(name,k,show=False):
    cov={i for i,c,g in runs if all(look(t,k) for t in c.split())}
    T=[t for _,c,_ in runs for t in c.split()]
    print(name,'signs covered',sum(bool(look(t,k)) for t in T),'/',len(T),'; runs fully covered',len(cov),'/',len(runs))
    rnd=random.Random(23202); ks=list(k)
    for lab,sel in(('covered',cov),('all',None)):
        s,n=score(k,sel); w=[]
        for _ in range(200):
            v=[k[x] for x in ks]; rnd.shuffle(v); w.append(score(dict(zip(ks,v)),sel)[0])
        print('  ',lab,'score %.3f on %d letters; best control %.3f mean %.3f'%(s,n,max(w),sum(w)/200))
    if show:
        for i,c,g in runs: print(i,'|'.join(look(t,k) or '<%s>'%t for t in c.split()),' = ',g)
report('v1',{s:v for s,(v,_) in key.items()},True)
report('f23 only',{s:v for s,(v,x) in key.items() if x in'FC'})
