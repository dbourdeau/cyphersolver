import re,unicodedata,random
def norm(s):
    s=s.lower().replace('ç','c')
    s=unicodedata.normalize('NFD',s); s=''.join(c for c in s if c.isalpha() and not unicodedata.combining(c) or c=='#')
    return s.replace('z','c').replace('v','u').replace('y','i').replace('j','i').replace('qu','q')
def cipher(p):
    out=[]
    for l in open(p,encoding='utf8'):
        if l.startswith('#') or not l.strip(): continue
        a=l.split(); out.append((a[0],[x.rstrip('?') for x in a[1:]]))
    return out
def margin(p): 
    return ''.join(l for l in open(p,encoding='utf8') if not l.startswith('#')).replace('[','').replace(']','')
def bare(s):
    t=re.sub(r"[-_+~*='’]+$",'',s); return t or s
def lcs(a,b):
    prev=[0]*(len(b)+1)
    for x in a:
        cur=[0]
        for j,y in enumerate(b): cur.append(prev[j]+1 if x==y and x!='#' else max(prev[j+1],cur[j]))
        prev=cur
    return prev[-1]
def look(t,s,conv):
    if conv=='a':
        if s in t: return t[s]
        return t.get(bare(s))
    return t.get(bare(s))
def strip_table(t):
    o={}
    for k,v in t.items(): o.setdefault(bare(k),v)
    return o
def score(groups,t,ref):
    best=None
    for conv,tt in(('a',t),('b',strip_table(t))):
        o=[look(tt,s,conv) for s in groups]; cov=sum(x is not None for x in o)/len(o)
        s=norm(''.join('#' if x is None else x for x in o)); S=lcs(s,ref)/max(len(s),len(ref))
        if best is None or S>best[0]: best=(S,cov,conv)
    return best
def controls(groups,t,ref,n=200,seed=7954):
    r=random.Random(seed); ks=list(t); vs=[t[k] for k in ks]; out=[]
    for _ in range(n):
        w=vs[:]; r.shuffle(w); out.append(score(groups,dict(zip(ks,w)),ref)[0])
    return sorted(out)
