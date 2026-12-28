"""mono: letter ciphers. For every flagged page: cipher tokens (not army-Spanish/English words) -> held letter keys, then one-alphabet search with the five-letter model."""
import sys,re,os,json,glob,numpy as np,concurrent.futures as cf,unicodedata,collections
sys.path.insert(0,os.path.abspath('..'))
from numba import njit
L5=np.load('L5.npy',mmap_mode='r');LM=None
@njit
def bij(s,L,it,seed,k,Th):
    np.random.seed(seed);n=len(s);p=np.empty(n,np.int64)
    for i in range(n):p[i]=k[s[i]]
    cur=0.
    for i in range(4,n):cur+=L[p[i-4],p[i-3],p[i-2],p[i-1],p[i]]
    best=cur;bk=k.copy()
    for t in range(it):
        T=Th*(1-t/it)+.3;a=np.random.randint(26);b=np.random.randint(26)
        if a==b:continue
        k[a],k[b]=k[b],k[a]
        for i in range(n):
            if s[i]==a:p[i]=k[a]
            elif s[i]==b:p[i]=k[b]
        v=0.
        for i in range(4,n):v+=L[p[i-4],p[i-3],p[i-2],p[i-1],p[i]]
        if v>=cur or np.random.random()<np.exp((v-cur)/T):
            cur=v
            if v>best:best=v;bk=k.copy()
        else:
            k[a],k[b]=k[b],k[a]
            for i in range(n):
                if s[i]==a:p[i]=k[a]
                elif s[i]==b:p[i]=k[b]
    return best,bk
def score(p):return float(np.array(LM[p[:-4],p[1:-3],p[2:-2],p[3:-1],p[4:]]).mean())
def init():
    global LM
    LM=np.array(L5)
def work(a):
    v,p,run,H=a;s=np.array([26]+[26 if c=='#' else ord(c)-97 for c in run]+[26],np.int64)
    best=(-99,'','')
    for n,k in H:
        for tag,q in(('',k),('^-1',{y:x for x,y in k.items()})):
            m=np.array([ord(q[chr(97+i)])-97 if chr(97+i) in q else 23 for i in range(26)]+[26]);x=m[s];b=score(x)
            if b>best[0]:best=(b,n+tag,''.join(' ' if c==26 else chr(97+c) for c in x))
    R=sorted((bij(s,LM,60000,sd,np.append(np.random.default_rng(sd).permutation(26),26).astype(np.int64),10.) for sd in range(5)),key=lambda z:-z[0]);k=R[0][1];x=k[s];b=score(x)
    return v,p,run,best,(b,''.join(' ' if c==26 else chr(97+c) for c in x),''.join(chr(97+int(c)) for c in k[:26]),R[1][0]-R[0][0])
def pages(V):
    os.chdir('..');import flag;os.chdir('sv')
    W=set(json.load(open('vocab.json')))
    for v in V:
        for L in open(f'../ocr_{v}.txt',encoding='utf-8'):
            n,_,t=L.partition('\t');p=int(n[-7:-4])
            t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))
            w=re.findall(r'\b[A-Za-z]{4,12}\b',t);b=[x for x in w if sum(c in 'aeiouAEIOU1l0' for c in x)<=.2*len(x) and not re.search(r'(.)\1\1',x)]
            if len(b)<3 or len(b)<=.05*len(w):continue
            r=[];o=''
            for x in re.findall(r'[A-Za-z]+',t):
                y=x.lower()
                if len(y)>=4 and y not in W:o+=y
                elif o and o[-1]!='#':o+='#'
            if len(o.replace('#',''))>=40:yield v,p,o.strip('#'),p in flag.idx[v] or p in flag.ctl[v]
if __name__=='__main__':
    import allkeys
    H=[(n,{a:b for a,b in k.items() if len(a)==1 and len(b)==1 and a.isascii() and b.isascii() and a.isalpha() and b.isalpha()}) for n,k in allkeys.L.items()];H=[(n,k) for n,k in H if len(k)>=15]
    J=list(pages(sys.argv[1:]));I={(v,p):i for v,p,o,i in J};D=json.load(open('mono.json')) if os.path.exists('mono.json') else {}
    with cf.ProcessPoolExecutor(11,initializer=init) as ex:
        for v,p,run,h,m in ex.map(work,[(v,p,o,H) for v,p,o,i in J]):
            D[f'{v}:{p}']=[run,h,m];print(f'{v}:{p}','IDX' if I[v,p] else '',len(run.replace('#','')),f'| {h[0]:.2f} {h[1][:22]} {h[2][:46]} | {m[0]:.2f} {m[3]:.0f} {m[1][:80]}')
    json.dump(D,open('mono.json','w'))
