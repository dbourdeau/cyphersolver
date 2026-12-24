"""Second reader, 23 Dec 2026: Rossia-family orders and Sixteenth Army rule on MLAWA, BULBA, VOLGA."""
import sys,json,random,glob,math,os
from collections import Counter
sys.path.insert(0,'research/hunt_2026-12-23/wbh_z1'); sys.stdout.reconfigure(encoding='utf8')
from transcriptions import T
CNT={f'{i:05d}' for i in range(25,400,25)}
ORD={}
def walk(o,src):
    if isinstance(o,dict):
        for k,v in o.items():
            if 'order' in k and isinstance(v,list) and len(v)>4 and all(isinstance(x,int) for x in v):
                m=min(v); v=[x-m for x in v]
                if sorted(v)==list(range(len(v))): ORD.setdefault(tuple(v),src)
            else: walk(v,src)
    elif isinstance(o,list):
        for v in o: walk(v,src)
for f in glob.glob('targets/**/key*.json',recursive=True):
    try: walk(json.load(open(f,encoding='utf8')),f)
    except Exception: pass
print(len(ORD),'distinct orders from',len({s for s in ORD.values()}),'files; widths',sorted({len(o) for o in ORD}))
print(sum('rossia1920' in s for s in ORD.values()),'of them first met in rossia1920')
def ic(p): c=Counter(p);n=len(p);return 100*sum(v*(v-1) for v in c.values())/n/(n-1)
def pic(s): return max(ic([s[i:i+2] for i in range(o,len(s)-1,2)]) for o in (0,1))
def untr(s,o):
    w=len(o);full,rem=divmod(len(s),w);cols=['']*w;i=0
    for c in o:
        L=full+(c<rem);cols[c]=s[i:i+L];i+=L
    return ''.join(cols[c][r] for r in range(full+1) for c in range(w) if r<len(cols[c]))
def rowtr(s,o): return ''.join(''.join(s[i:i+len(o)][c] for c in o if c<len(s[i:i+len(o)])) for i in range(0,len(s),len(o)))
def inv(o):
    v=[0]*len(o)
    for i,x in enumerate(o): v[x]=i
    return v
def orders(s): 
    r=[]
    for o,src in ORD.items():
        for nm,q in (('order',list(o)),('inverse',inv(o))): r.append((pic(untr(s,q)),nm,src,len(o))); r.append((pic(rowtr(s,q)),nm+' rows',src,len(o)))
    return max(r)
# XVI Army
X=json.load(open('targets/xviarmy1921/key.json',encoding='utf8'))['curated']; X={f'{int(k):02d}':v for k,v in X.items()}
import re
rus=''
for f in glob.glob('targets/xviarmy1921/texts/*/ru.txt')+glob.glob('targets/swet1921/texts/*/ru.txt')+glob.glob('targets/swet1921/texts/*/*.txt')[:60]:
    rus+=re.sub('[^а-я]','',open(f,encoding='utf8',errors='ignore').read().lower().replace('ё','е'))
tri=Counter(rus[i:i+3] for i in range(len(rus)-2));N=sum(tri.values());print('russian letters for trigrams',len(rus))
def sc(t): return sum(math.log((tri[t[i:i+3]]+.1)/N) for i in range(len(t)-2))/max(1,len(t)-2)
def xvi(s,g):
    r=[]
    st={'drop1of6@%d'%k:''.join(s[i] for i in range(len(s)) if i%6!=k) for k in range(6)}
    st.update({'drop1of5@%d'%k:''.join(x[:k]+x[k+1:] for x in g) for k in range(5)}); st['none']=s
    for n,q in st.items():
        for ph in (0,1):
            p=[q[i:i+2] for i in range(ph,len(q)-1,2)]; r.append((ic(p),sc(''.join(X.get(x,'') for x in p)),n,ph))
    return max(r)[0::2],max(r,key=lambda z:z[1])[1:3]
random.seed(5)
for k in T:
    g=[x for x in T[k].split() if x not in CNT and '?' not in x and len(x)==5]
    for lab,h in (('all',g),('without first',g[1:])):
        s=''.join(h);b=orders(s);x=xvi(s,h);m=[];m2=[];m3=[]
        for _ in range(20 if lab=='all' else 0):
            q=''.join(random.sample(s,len(s)));m.append(orders(q)[0]);y=xvi(q,[q[i:i+5] for i in range(0,len(q),5)]);m2.append(y[0][0]);m3.append(y[1][0])
        print(k,lab,len(s),'| orders best %.2f %s'%(b[0],b[1:]),'| XVI pair IC %.2f %s, letters %.2f %s'%(*x[0],*x[1]),*( ['| shuffled max: orders %.2f XVI IC %.2f letters %.2f'%(max(m),max(m2),max(m3))] if m else []))
