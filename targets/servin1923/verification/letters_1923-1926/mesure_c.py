import re,sys,random,unicodedata,math
sys.path.insert(0,sys.path[0] if False else __file__.rsplit('/',1)[0])
from compare import load
def norm(s): return ''.join(c for c in unicodedata.normalize('NFD',s.lower()) if c.isalpha() and c.isascii())
K={}
for l in open(sys.argv[1],encoding='utf8'):
    p=l.rstrip('\n').split('\t')
    if p[0]=='E': K[p[1]]=norm(p[2])
cop=load(sys.argv[2]); cl={};c=None
for l in open(sys.argv[3],encoding='utf8'):
    m=re.match(r'\[([\d.]+)\]$',l.strip())
    if m: c=m.group(1); cl[c]=''; continue
    if c and not l.startswith('#'): cl[c]+=l.rstrip()+'\n'
words={}
for k,t in cl.items():
    t=re.sub(r'\{x:[^}]*\}','',t); t=re.sub(r'-\n','',t).replace('\n',' ')
    ws=[]
    for w in t.split():
        if '[...]' in w: continue
        for x in re.split(r'[^\w\[\]()?]+',w):
            n=norm(x)
            if len(n)>=5: ws.append(n)
    words[k]=ws
def dec(k,K): return ''.join(K.get(g.rstrip('?'),'#') for _,g in cop[k])
def sc(K):
    r={}
    for k,ws in words.items():
        d=dec(k,K); r[k]=(sum(w in d for w in ws),len(ws))
    return r
r=sc(K); ok=sum(a for a,b in r.values()); n=sum(b for a,b in r.values())
R=random.Random(1923); ks=list(K); W=[]
for _ in range(2000):
    v=[K[k] for k in ks]; R.shuffle(v); s=sc(dict(zip(ks,v))); W.append(sum(a for a,b in s.values())/n)
print(f'global {ok}/{n} = {ok/n:.3f} | meilleur temoin {max(W):.3f} moyenne {sum(W)/len(W):.4f}')
for k in r:
    d=dec(k,K); print(k,r[k],'absents:',[w for w in words[k] if w not in d])
