"""inv: pair-swap (reciprocal) letter tables; clear words left out by the archive's own vocabulary and a fuzzy header filter."""
import sys,re,os,json,numpy as np,concurrent.futures as cf,unicodedata,difflib
from numba import njit
from mono import *
import mono
HD='compania telegrafica mexicana mexican telegraph company via galveston comunicacion rapida entre las oficinas de la centro y sud america los estados unidos todas partes europa etc ciudad mexico esquina san juan letran av independencia vera cruz calle fecha rectificacion palabras dudosas debera solicitarse por mediacion quien encargara obtenerla sin estipendio alguno veracruz venustiano carranza washington mensaje constitucionalista arredondo primer jefe ejercito general republica nacionales telegrafos oficial saludolo respetuosamente urgente sanantonio laredo newyork elpaso philadelphia'.split()
@njit
def pair(s,L,it,seed,Th):
    np.random.seed(seed);n=len(s);k=np.arange(27);q=np.random.permutation(26)
    for i in range(0,26,2):k[q[i]]=q[i+1];k[q[i+1]]=q[i]
    p=np.empty(n,np.int64)
    for i in range(n):p[i]=k[s[i]]
    cur=0.
    for i in range(4,n):cur+=L[p[i-4],p[i-3],p[i-2],p[i-1],p[i]]
    best=cur;bk=k.copy();o=k.copy()
    for t in range(it):
        T=Th*(1-t/it)+.3;a=np.random.randint(26);b=np.random.randint(26)
        if a==b:continue
        o[:]=k;A=k[a];B=k[b]
        if A==b:k[a]=a;k[b]=b
        else:
            k[A]=A;k[B]=B;k[a]=b;k[b]=a
            if A!=a and B!=b and np.random.random()<.8:k[A]=B;k[B]=A
        for i in range(n):p[i]=k[s[i]]
        v=0.
        for i in range(4,n):v+=L[p[i-4],p[i-3],p[i-2],p[i-1],p[i]]
        if v>=cur or np.random.random()<np.exp((v-cur)/T):
            cur=v
            if v>best:best=v;bk=k.copy()
        else:k[:]=o
    return best,bk
def toks(v,W):
    for L in open(f'../ocr_{v}.txt',encoding='utf-8'):
        n,_,t=L.partition('\t');p=int(n[-7:-4])
        t=''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c));raw=t
        w=re.findall(r'\b[A-Za-z]{4,12}\b',t);b=[x for x in w if sum(c in 'aeiouAEIOU1l0' for c in x)<=.2*len(x) and not re.search(r'(.)\1\1',x)]
        if len(b)<3 or len(b)<=.05*len(w):continue
        o=''
        for x in re.findall(r'[A-Za-z01]+',t.replace('$','s')):
            y=x.lower().replace('0','o').replace('1','i')
            if len(y)>=4 and y not in W and not y.isdigit() and max(difflib.SequenceMatcher(None,y,h).ratio() for h in HD)<.72:o+=y
            elif o and o[-1]!='#':o+='#'
        if len(o.replace('#',''))>=30:
            d=re.findall(r'\b(lunes|martes|miercoles|jueves|viernes|sabado|domingo)\b',raw,re.I);m=re.search(r'\b(ENE|JAN|FEB|MAR|ABR|APR|MAY|JUN|JUL|AGO|AUG|SEP|OCT|NOV|DIC|DEC)\W*(\d{1,2})\W*(19\d\d|1\S{3})',raw,re.I)
            yield v,p,o.strip('#'),','.join(d),m[0] if m else ''
def w2(a):
    v,p,run,d,dt,H=a;s=np.array([26]+[26 if c=='#' else ord(c)-97 for c in run]+[26],np.int64);LM=mono.LM
    P=lambda x:''.join(' ' if c==26 else chr(97+c) for c in x)
    base=score(s);best=(-99,'','')
    for n,k in H:
        m=np.array([ord(k[chr(97+i)])-97 if chr(97+i) in k else i for i in range(26)]+[26]);x=m[s];b=score(x)
        if b>best[0]:best=(b,n,P(x))
    R=sorted((pair(s,LM,40000,sd,10.) for sd in range(6)),key=lambda z:-z[0]);k=R[0][1];x=k[s]
    return v,p,d,dt,run,base,best,(score(x),P(x),''.join(chr(97+int(c)) for c in k[:26]),sum(abs(r[0]-R[0][0])<3 for r in R))
if __name__=='__main__':
    import allkeys
    H=[(n,{a:b for a,b in k.items() if len(a)==1 and len(b)==1 and a.isascii() and b.isascii() and a.isalpha() and b.isalpha()}) for n,k in allkeys.L.items()];H=[(n,k) for n,k in H if len(k)>=15]
    W=set(json.load(open('vocab.json')));J=[x for v in sys.argv[2:] for x in toks(v,W)]
    print(len(J));D={}
    with cf.ProcessPoolExecutor(5,initializer=init) as ex:
        for v,p,d,dt,run,b,h,m in ex.map(w2,[(*x,H) for x in J]):
            D[f'{v}:{p}']=[d,dt,run,b,h,m];print(f'{v}:{p}',len(run.replace('#','')),d[:22],dt,f'{b:.1f} | {h[0]:.2f} {h[1][:14]} {h[2][:40]} | {m[0]:.2f} x{m[3]} {m[1][:110]}')
    json.dump(D,open(sys.argv[1],'w'))
