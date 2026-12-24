"""Simple-substitution search for very short Spanish texts (45-60 signs), with same-length controls.
short_solver.py control | short_solver.py solve NAME   (texts below). Letter 5-gram model es-modern (lang/), then rescoring by words.
Controls are real telegram sentences of October-November 1876 from the same folders, enciphered with random keys."""
import sys,os,re,json,math,random,unicodedata,numpy as np
from collections import Counter
from numba import njit
R='C:/Users/dbour/cypher-hunt500b/'
Q=np.load(R+'lang/cache/es-modern.o5.ns.npy').astype(np.float32).reshape(-1)
AZ='abcdefghijklmnopqrstuvwxyz'
def norm(s): return re.sub('[^a-z ]',' ',''.join(c for c in unicodedata.normalize('NFD',s.lower()) if not unicodedata.combining(c)))
W=Counter(norm(open('C:/Users/dbour/cypher/lang/corpora/es-gutenberg.txt',encoding='utf8').read()).split()) if os.path.exists('C:/Users/dbour/cypher/lang/corpora/es-gutenberg.txt') else Counter()
for w in 'telegrama coronel general fuerza fuerzas convoy tren enemigo caballeria queretaro celaya ministro novedad enfermo comandante marcha salgo llegue gobernador'.split(): W[w]+=300
T=sum(W.values()); LP={w:math.log(c/T) for w,c in W.items() if c>=(3 if len(w)>2 else 60) and (len(w)>1 or w in 'aeyou')}
def words(s):
    n=len(s); b=[0.]+[-1e9]*n; p=[0]*(n+1)
    for i in range(1,n+1):
        for l in range(1,min(16,i)+1):
            v=b[i-l]+LP.get(s[i-l:i],-9.-3.5*l)
            if v>b[i]: b[i]=v;p[i]=i-l
    o=[];i=n
    while i: o.append(s[p[i]:i]);i=p[i]
    return b[n],' '.join(o[::-1])
@njit(cache=True)
def sc(c,k,Q):
    n=len(c);s=0.
    for i in range(n-4): s+=Q[(((k[c[i]]*26+k[c[i+1]])*26+k[c[i+2]])*26+k[c[i+3]])*26+k[c[i+4]]]
    return s
@njit(cache=True)
def run(c,m,Q,rest,it,seed,T0):
    np.random.seed(seed); keys=np.zeros((rest,26),np.int64); S=np.zeros(rest)
    for r in range(rest):
        k=np.random.permutation(26); s=sc(c,k,Q); b=s; bk=k.copy()
        for t in range(it):
            T=T0*(1-t/it)+0.15
            i=np.random.randint(m); j=np.random.randint(26)
            if i==j: continue
            k[i],k[j]=k[j],k[i]; n=sc(c,k,Q)
            if n>=s or np.random.random()<math.exp((n-s)/T):
                s=n
                if s>b: b=s; bk[:]=k
            else: k[i],k[j]=k[j],k[i]
        S[r]=b; keys[r]=bk
    return S,keys
def solve(tok,rest=400,it=60000,seed=1,T0=3.):
    sy=list(dict.fromkeys(tok)); c=np.array([sy.index(x) for x in tok])
    S,K=run(c,len(sy),Q,rest,it,seed,T0); d={}
    for s,k in zip(S,K): d[''.join(AZ[k[i]] for i in c)]=float(s)
    out=[(s,)+words(p)+(p,) for p,s in d.items()]
    return out
TEXT={
'bandala':'j j f t p e f j f v s f u d x v v p n f s t s v l q p m p v c x t p d x t p d x t f c t h m v t',
'bandala_b':'j j f t p e f j f v s f u d x v v p n f s l s r t q p m p v c x t p d x t p d x t f c l p m r l',
'bandala_c':'j j f t p c f j f r s f u d x r r p n f s t s r t q p m p r c x t p d x t p d x t f c t p m r t',
'bandala_d':'j j f t p c f j f r s f u d x r r p n f s l s r t q p m p r c x t p d x t p d x t f c l p m r l',
'vargas':'y x 3 f x i x n 2 f 2 y x g q g 2 h n r 3 r g s d 10 x n r g 2 r g u n 2 g x 3 f 10 3 q g r 2',
'vargas_b':'y x 3 f x i x n 2 f 2 y x g q g 2 h n r 3 r g s 10 x n r g 2 r g u n 2 g x 3 f 10 3 q g r 2',
'vargas_c':'y x 3 f x i x n 2 f 2 y x g q g 2 h n t 3 r g s 10 x n r g 2 r g u n 2 g x 3 f 10 3 q g r 2',
'vargas_d':'g x 3 f x i x n 2 f 2 y x g q g 2 h n r 3 r g s 10 x n r g 2 r g u n 2 g x 3 f 10 3 q g r 2'}
CTRL='''hasta aqui sin novedad me traje a martinez con su fuerza esta y la de olvera
llego a esta con la fuerza habiendo muerto un caballo espero sus ordenes
es muy necesario que lleguen pronto las fuerzas y el general loera
no se el nombre del joven pero antes de mandar el mensaje que firme
acabo de llegar sin novedad voy a ver al general loera y luego dare
tanto el gobernador como su jefe politico a nada se prestan una avanzada
antes de anoche salude a su familia de usted en queretaro y me puse a sus ordenes
estoy a la cabeza de mi fuerza doy a usted sinceras gracias
acabase de poner a mis ordenes el capitan juan miranda con setenta hombres
suplico a usted que antes de tomar cualquiera determinacion se sirva
las frazadas me las entregaran el sabado por que hoy concluidas
en este momento acabo de recibir parte del coronel manuel gonzalez
en cumplimiento de lo que usted dispuso a mi llegada a tula di orden
el gral loera paso a las dos de la manana para queretaro por rotura
preso permanece aqui por no estar general regules en morelia
la columna del valiente coronel magana derroto completamente'''.split('\n')
if __name__=='__main__':
    if sys.argv[1]=='control':
        N=int(sys.argv[2]) if len(sys.argv)>2 else 46; ok=0;okw=0
        for z,l in enumerate(CTRL):
            p=l.replace(' ','')[:N]; k=list(AZ); random.Random(z).shuffle(k)
            o=solve([k[AZ.index(x)] for x in p],seed=z+5); f=lambda a:sum(x==y for x,y in zip(a,p))/len(p)
            a=max(o); b=max(o,key=lambda r:r[0]+r[1]); tr=np.array([AZ.index(x) for x in p]); t=sc(tr,np.arange(26),Q)
            ok+=f(a[3])>.8; okw+=f(b[3])>.8
            print('true %.1f w %.1f | best5 %.1f %.0f%% | bestw %.1f %.0f%% %s'%(t,words(p)[0],a[0],100*f(a[3]),b[0]+b[1],100*f(b[3]),b[2]),flush=True)
        print('N',N,'solved: by letters',ok,'by letters+words',okw,'of',len(CTRL))
        for z in range(6):
            for nm in ('bandala','vargas'):
                t=TEXT[nm].split(); random.Random(z).shuffle(t); o=solve(t,seed=z+70); print('shuffled',nm,'best5 %.1f best sum %.1f'%(max(o)[0],max(a[0]+a[1] for a in o)),flush=True)
    else:
        for n in sys.argv[2:]:
            o=solve(TEXT[n].split(),rest=1500,seed=9); print('==',n,len(TEXT[n].split()),'best5 %.1f'%max(o)[0])
            for r in sorted(o,key=lambda r:-(r[0]+r[1]))[:12]: print('%.1f %.1f  %s'%(r[0]+r[1],r[0],r[2]))
