import sys,collections,random; sys.path.insert(0,__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','..','..')); sys.stdout.reconfigure(encoding='utf8')
from lang import lm
import numpy as np, numba as nb
@nb.njit(cache=True)
def tot(x,seg,k,lp,A):
    s=0.0
    for g in range(len(seg)-1):
        a,b=seg[g],seg[g+1]
        for i in range(a,b-3): s+=lp[((k[x[i]]*A+k[x[i+1]])*A+k[x[i+2]])*A+k[x[i+3]]]
    return s
@nb.njit(cache=True)
def anneal(x,seg,lp,A,S,first,I,seed,T0,fixed):
    np.random.seed(seed); L=A-first; p=np.random.permutation(L)+first   # letters; positions >=S unused
    k=p.copy()
    if fixed>=0: k[fixed]=0
    c=tot(x,seg,k,lp,A); bc=c; bk=k.copy()
    for i in range(I):
        T=T0*(1-i/I)+.2; a=np.random.randint(S); b=np.random.randint(L)
        if a==b or a==fixed or b==fixed: continue
        k[a],k[b]=k[b],k[a]; d=tot(x,seg,k,lp,A)
        if d>c or np.random.random()<np.exp((d-c)/T):
            c=d
            if c>bc: bc=c; bk=k.copy()
        else: k[a],k[b]=k[b],k[a]
    return bc,bk
MN=lm.load('ar-mamluk',spaces=False); MS=lm.load('ar-mamluk',spaces=True)
def run(segs,space=None,null=None,R=40,I=60000,show=2,name=''):
    if null: segs=[[c for c in g if c!=null] for g in segs]
    segs=[g for g in segs if len(g)>3]; M=MS if space else MN; first=1 if space else 0
    syms=[c for c,_ in collections.Counter(c for g in segs for c in g).most_common()]; ix={c:i for i,c in enumerate(syms)}
    x=np.array([ix[c] for g in segs for c in g]); seg=np.array([0]+list(np.cumsum([len(g) for g in segs]))); n=sum(len(g)-3 for g in segs)
    lp=M.lp.astype(np.float64); res=[]
    for r in range(R):
        c,k=anneal(x,seg,lp,M.A,len(syms),first,I,r,8.0,ix[space] if space else -1); res.append((c/n,r,k))
    res.sort(key=lambda t:-t[0]); print(f'{name:26s} best',[round(t[0],3) for t in res[:5]],'signs',len(syms),'n',len(x))
    for t in res[:show]: print('   ',' / '.join(''.join(M.alpha[t[2][ix[c]]] for c in g) for g in segs))
    return res
def ct(): return [g.split() for g in ' '.join(open('ct2698.txt').read().split()).split('/') if g.split()]
BOOK='فصل في صفة تركيب الاسما وكيفية استخراجها من علم الحرف بعد التكسير وهو التركيب الطبيعي الذي يخرج الاسم من اربع طبايع من نار وهوا وما وتراب وكل اسم لا يخرج من اربع طبايع فما له تاثير والسر في صناعة تركيبه وانما ذكرنا استخراج اسما الاعوان والاسم والقسم الصريح في رسالتنا'
if __name__=='__main__':
    b=BOOK.replace(' ','')[:236]; print('truth book',round(MN.per_char(b),3))
    run([list(b[i:i+17]) for i in range(0,len(b),17)],name='CONTROL enciphered book')
    s=ct(); run(s,name='2698 plain'); run([g[::-1] for g in s],name='2698 reversed',show=1)
    run(s,space='2',name='2698 2=space'); run(s,null='2',name='2698 2=null',show=1)
    f=[c for g in s for c in g]; random.seed(1); random.shuffle(f); it=iter(f); run([[next(it) for _ in g] for g in s],name='CONTROL shuffled 2698',show=0)
