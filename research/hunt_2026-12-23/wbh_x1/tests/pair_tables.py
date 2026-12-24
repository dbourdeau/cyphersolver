import json,glob,re,random,math,numpy as np,sys
sys.path.insert(0,'.')
import ath
from collections import Counter
B='C:/Users/dbour/cypher-hunt500b/'
tabs={}
def walk(o,p):
    if isinstance(o,dict):
        k2=[k for k in o if re.fullmatch(r'\d\d',str(k))]
        if len(k2)>=15 and all(isinstance(o[k],(str,list,dict)) for k in k2):
            t={}
            for k in k2:
                v=o[k]
                if isinstance(v,dict): v=next((x for x in v.values() if isinstance(x,str)),'')
                if isinstance(v,list): v=v[0] if v and isinstance(v[0],str) else ''
                if 0<len(v)<=6: t[int(k)]=v
            if len(t)>=15: tabs.setdefault(json.dumps(t,sort_keys=True),(p,t))
        iv={}
        for k,v in o.items():
            if len(str(k))<=3 and re.search('[а-яa-z]',str(k).lower()):
                vs=v if isinstance(v,list) else [v]
                for x in vs:
                    if re.fullmatch(r'\d\d',str(x)): iv[int(x)]=str(k)
        if len(iv)>=15: tabs.setdefault(json.dumps(iv,sort_keys=True),(p,iv))
        for k,v in o.items(): walk(v,p+'/'+str(k)[:20])
    elif isinstance(o,list):
        iv={}
        for x in o:
            if isinstance(x,dict):
                c=[y for y in x.values() if re.fullmatch(r'\d\d',str(y))]; l=[y for y in x.values() if isinstance(y,str) and 0<len(y)<=3 and re.search('[а-яa-z]',y.lower())]
                if len(c)==1 and l: iv[int(c[0])]=l[0]
        if len(iv)>=15: tabs.setdefault(json.dumps(iv,sort_keys=True),(p,iv))
        for i,v in enumerate(o[:300]): walk(v,p+'/%d'%i)
import os
for f in glob.glob(B+'targets/*/*.json')+glob.glob(B+'targets/*/*/*.json')+glob.glob(B+'research/hunt_2026-12-2*/**/*.json',recursive=True):
    if os.path.getsize(f)>2e6 or 'profile' in f: continue
    try: walk(json.load(open(f,encoding='utf8')),f[len(B):].replace('\\','/'))
    except Exception: pass
print(len(tabs),'pair tables')
tr=dict(zip('абвгдеёжзийклмнопрстуфхцчшщъыьэюя',['a','b','v','g','d','e','e','zh','z','i','i','k','l','m','n','o','p','r','s','t','u','f','h','c','ch','sh','sch','','y','','e','yu','ya']))
lat=lambda s:''.join(tr.get(c,c) for c in s.lower() if c in tr or c.isalpha())
txt=''
for f in glob.glob(B+'targets/rossia1920/*/reading_ru.md')+glob.glob(B+'targets/trud1920/**/reading*.md',recursive=True)+glob.glob(B+'targets/*1920*/reading*.md'):
    txt+=re.sub('[^a-z]','',lat(re.sub('[A-Za-z]','',open(f,encoding='utf8').read())))
print('model',len(txt))
def tri(t): return [t[i:i+3] for i in range(len(t)-2)]
C=Counter(tri(txt));N=sum(C.values());V=17576
lp=lambda t:sum(math.log10((C[x]+.1)/(N+.1*V)) for x in tri(t))/max(1,len(t)-2)
segs=ath.segs
def ev(tb,segs,a,sub):
    out=[]
    for s in segs:
        for i in range(0,len(s)-1,2):
            c=int(s[i:i+2]); c=(c+a)%100 if sub==0 else ((c//10+a//10)%10)*10+(c%10+a%10)%10
            out.append(lat(tb.get(c,'')) or '')
    return out
res=[]
for k,(p,tb) in tabs.items():
    for a in range(100):
        for m in (0,1):
            o=ev(tb,segs,a,m); cov=sum(1 for x in o if x)/len(o)
            t=''.join(o)
            if cov>.6: res.append((lp(t),cov,p,a,m,t[:150]))
res.sort(reverse=True)
for r in res[:6]: print(r)
print('median',res[len(res)//2][0],len(res))
rng=random.Random(1);best=-9
for _ in range(3000):
    p,tb=rng.choice(list(tabs.values()));v=list(tb.values());rng.shuffle(v);tb=dict(zip(tb,v))
    o=ev(tb,segs,0,0); 
    if sum(1 for x in o if x)/len(o)>.6: best=max(best,lp(''.join(o)))
print('shuffled-table max',best,'russian self',lp(txt[:600]))
