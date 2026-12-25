import sys,re,random,math,collections,unicodedata,os
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,D)  # repository layout: rest/
from decode import key,lines
LAS=D+"/../lasry/report/readable.md"  # the run used a byte-identical local copy
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); s=''.join(c for c in s if not unicodedata.combining(c)).replace('œ','oe').replace('v','u').replace('j','i')
    return re.sub('[^a-z]','',s)
txt=open(LAS,encoding='utf-8').read(); pg={p.split('\n')[0]:norm(p.split('\n',1)[1]) for p in re.split(r'^## ',txt,flags=re.M)[1:]}
def model(ts):
    c3=collections.Counter();c2=collections.Counter()
    for t in ts:
        for i in range(len(t)-2): c3[t[i:i+3]]+=1; c2[t[i:i+2]]+=1
    return lambda s: sum(math.log((c3[s[i:i+3]]+.1)/(c2[s[i:i+2]]+2.6)) for i in range(len(s)-2))/max(1,len(s)-2)
cv={p:model([v for q,v in pg.items() if q!=p])(t) for p,t in pg.items() if len(t)>400}
m=model(pg.values()); k=key()
T=[]
for p in ('128r','136v','138v'):
    for n,t in lines(f'{D}/transcription/{p}.txt'):
        if n[0]=='L': T+=[x.rstrip('?') for x in t if x.rstrip('?') in k]
def sc(kk): return m(''.join('' if kk[x]=='NULL' else kk[x] for x in T))
true=sc(k); R=random.Random(1588); ks=list(k); w=[]
for _ in range(2000):
    v=list(k.values()); R.shuffle(v); w.append(sc(dict(zip(ks,v))))
print('signes',len(T)); print('vrai %.4f  meilleur temoin %.4f  moyenne %.4f'%(true,max(w),sum(w)/2000))
print('Lasry CV',{a:round(b,3) for a,b in cv.items()},'moyenne %.4f'%(sum(cv.values())/len(cv)))
print('critere1',true>max(w)+.30,'critere2',true>=sum(cv.values())/len(cv)-.30)
def lev(a,b):
    p=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        q=[i]
        for j,y in enumerate(b,1): q.append(min(p[j]+1,q[-1]+1,p[j-1]+(x!=y)))
        p=q
    return p[-1]
for p in ('128r','136v','138v'):
    g=lambda s:[x.rstrip('?').rstrip('.') for n,t in lines((f'{D}/transcription/{p}.txt' if s=='A' else f'{D}/transcription/B/{p}.txt')) if n[0]=='L' for x in t if x[0]!='<']
    a,b=g('A'),g('B'); print(p,len(a),len(b),'accord signes %.4f'%(1-lev(a,b)/max(len(a),len(b))))
