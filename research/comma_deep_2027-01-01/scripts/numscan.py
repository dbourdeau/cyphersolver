"""Number ciphers: runs of numbers that spell words when each number is the place of a letter in the alphabet. usage: numscan.py data_dir out.tsv workers
Reads Arabic figures, Roman numerals, and ordinals written as words (tertium, primum, uicesimum: Bede's example 'caute age'). Runs of 6+ numbers, joined over line ends. Keys: 23-letter alphabet, without k,
with w or j (24), backwards, and letter values 1-9, 10-90, 100-500. Score: letter model without word breaks, mean log probability per trigram, minus the same for the best of 20 wrong orders of the alphabet.
Columns: margin, score, best wrong, key, kind, numbers, different numbers, id, date, man, page, line, decoded, numbers, line text."""
import os
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys,gzip,glob,json,time,re,numpy as np
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import core
A=core.A;IX={c:i for i,c in enumerate(A)}
def key(s):return {i+1:IX[c] for i,c in enumerate(s)}
K={'abc23':key(A),'no k':key(A.replace('k','')),'j24':key('abcdefghiiklmnopqrstuxyz'),'w24':key('abcdefghiklmnopqrstuuxyz'),'back23':key(A[::-1]),
   'values':{v:IX[c] for c,v in zip(A,[1,2,3,4,5,6,7,8,9,10,20,30,40,50,60,70,80,90,100,200,300,400,500])}}
W=np.random.default_rng(3);WR=[W.permutation(23) for _ in range(20)]
RO=re.compile(r'^(c{0,3})(xc|xl|l?x{0,4})(ix|iv|u?i{0,4})$');VAL={'':0,'ix':9,'iv':4,'xc':90,'xl':40}
def roman(t):
    t=t.replace('j','i').replace('v','u').replace('iu','iv') if 'iu' in t.replace('j','i').replace('v','u') else t.replace('j','i').replace('v','u')
    m=RO.match(t)
    if not m or not t:return 0
    c,x,i=m.groups();return 100*len(c)+(VAL[x] if x in VAL else 50*('l' in x)+10*x.count('x'))+(VAL[i] if i in VAL else 5*('u' in i)+i.count('i'))
ST=[('undecim',11),('duodecim',12),('prim',1),('secund',2),('terti',3),('terci',3),('quart',4),('quint',5),('sext',6),('septim',7),('octau',8),('octav',8),('decim',10),('uicesim',20),('vicesim',20),('uigesim',20),('vigesim',20)]
ORD=re.compile(r'^(undecim|duodecim|prim|secund|ter[tc]i|quart|quint|sext|septim|octa[uv]|non|decim|[uv]i[cg]esim)(us|um|a|am|o|i|e|ū|ũ|u)$');OV={**dict(ST),'non':9}
SKIP={'et','⁊','&','deinde','item','ac','atque','est','primo'}
TOK=re.compile(r'[^\s.,·:;/|¶]+')
def value(t):
    if t.isascii() and t.isdigit() and len(t)<4:return int(t),'fig'
    u=t.lower()
    if re.fullmatch(r'[ivujxlc]+',u):
        v=roman(u)
        if v:return v,'rom'
    m=ORD.match(u)
    if m:return OV.get(m[1],0),'ord'
    return 0,''
def runs(T):
    """T: (line, token). Yields (kind, numbers, lines)"""
    cur=[];kd=None
    def out():
        return (kd,[v for v,_ in cur],[n for _,n in cur]) if len(cur)>=6 else None
    i=0
    while i<len(T):
        n,t=T[i];v,k=value(t)
        if k=='ord' and i+1<len(T):                 # nonum decimum = 19, tertium decimum = 13
            w,q=value(T[i+1][1])
            if q=='ord' and w==10 and v<10:v+=10;i+=1
            elif q=='ord' and v==20 and w<10 and kd!='ord':pass
        if k and (kd in(None,k)):kd=k;cur.append((v,n))
        elif k:
            r=out();cur=[(v,n)];kd=k
            if r:yield r
        elif cur and t.lower() in SKIP:pass
        else:
            r=out();cur=[];kd=None
            if r:yield r
        i+=1
    r=out()
    if r:yield r
def model(f,nb=60):
    t=np.zeros((23,23,23))
    for n,s in enumerate(gzip.open(f,'rt',encoding='utf8')):
        if n>=nb:break
        x=core.enc(' '.join(l[6] for p in json.loads(s)['pages'] for l in p['l']));x=x[(x>0)&(x<24)].astype(np.int64)-1
        np.add.at(t,(x[:-2],x[1:-1],x[2:]),1)
    t+=.5;return np.log(t/t.sum(2,keepdims=True))
def score(x):return float(LP[x[:-2],x[1:-1],x[2:]].mean())
def judge(v):
    best=None
    for k,m in K.items():
        if sum(a in m for a in v)<len(v):continue
        x=np.array([m[a] for a in v]);s=score(x);w=max(score(p[x]) for p in WR);r=(s-w,s,w,k,''.join(A[i] for i in x))
        if best is None or r[0]>best[0]:best=r
    return best
def init(lp):
    global LP;LP=lp
def work(f):
    R=[]
    for s in gzip.open(f,'rt',encoding='utf8'):
        j=json.loads(s)
        for p in j['pages']:
            L=p['l'];T=[(n,t) for n,l in enumerate(L) for t in TOK.findall(l[6])]
            for kd,v,ns in runs(T):
                if len(set(v))<4:continue
                b=judge(v)
                if b:R.append((round(b[0],3),round(b[1],3),round(b[2],3),b[3],kd,len(v),len(set(v)),j['id'],j['d0'],j['man'],p['p'],ns[0],b[4],' '.join(map(str,v)),' / '.join(L[n][6] for n in sorted(set(ns)))[:300].replace('\t',' ')))
    return R
if __name__=='__main__':
    d,o,n=sys.argv[1:4];t=time.time();fs=sorted(glob.glob(d+'/*.jsonl.gz')) if os.path.isdir(d) else [d];lp=model(fs[0]);init(lp)
    for q in('cauteage','scriptorquiscripsit','deogratiasamen','mariadefrancia','iohannesmescripsit','ioannes'):  # planted
        print('planted',q,[round(z,2) if isinstance(z,float) else z for z in judge([IX[c]+1 for c in q])],flush=True)
    A_=[]
    with Pool(int(n),init,(lp,)) as P:
        for i,r in enumerate(P.imap_unordered(work,fs)):A_+=r;print(i+1,round(time.time()-t),len(A_),flush=True)
    A_.sort(key=lambda r:-r[0]);open(o,'w',encoding='utf8').writelines('\t'.join(map(str,r))+'\n' for r in A_)
