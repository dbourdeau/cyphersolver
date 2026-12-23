import sys,string,random,re
sys.path.insert(0,'sw'); from test import *
T2=T+'swet1921_latin'; sys.path.insert(0,'C:/Users/dbour/cypher-hunt500b')
import gzip
from lang.lm import DenseLM
def model(*languages):
    counts=sum(np.frombuffer(gzip.decompress(open(T2+'/'+l+'.u32.gz','rb').read()),dtype='<u4') for l in languages).astype(float)
    h,start=counts[:26],26; p=(h+50/26)/(h.sum()+50)
    for n,alpha in ((2,50),(3,25),(4,12)):
        old,h=h,counts[start:start+26**n]; p=(h+alpha*np.tile(p,26))/np.repeat(old+alpha,26); start+=26**n
    return np.log(p)
LM=DenseLM(model('de','fr'),4,string.ascii_lowercase)
LV=[LK[f'{i:02d}'] for i in range(100)]
def lscore(z):
    s=''.join(LV[v] if v<100 and LV[v].isalpha() else '|' for v in z)
    tot=n=0
    for run in s.split('|'):
        if len(run)>=4: tot+=LM.score(run); n+=len(run)-3
    return (tot/n if n>=30 else -99), s
def lbest(a,known=False):
    r=(-99,)
    for c in O:
        for f in range(5):
            n=len(a)-f
            if n%2: continue
            m,s=lscore(dinomes(a,c,n))
            if m>r[0]: r=(m,c,f,s)
    return r
if __name__=='__main__':
    D=norm(); rng=random.Random(3)
    for k in sys.argv[1:]:
        g=D[k][0]; R=lbest(arr(seq(g)))
        mx=[lbest(arr(seq(shuf(g,rng))))[0] for _ in range(99)]
        print(f'{k}: latin best {R[0]:.3f} order {R[1]} fill {R[2]}; shuffles max {max(mx):.3f} mean {np.mean(mx):.3f} n=99 || {R[3][:120]}',flush=True)
