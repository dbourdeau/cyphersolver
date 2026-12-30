"""Would real writing pass the tests in stats.py? Windows of real text cut to LB 892's line lengths, with a share of signs misread at random or marked doubtful."""
import random,sys,os
from stats import *
from lang import lm
HERE=os.path.dirname(os.path.abspath(__file__)); D=os.path.join(HERE,'..','..','lang','corpora')
def run(name,txt,noise,N=150):
    r=random.Random(7);al=sorted(set(txt));hit=h2=0;z=[]
    for _ in range(N):
        def cut(T):
            i=r.randrange(len(txt)-400);out=[]
            for t in T:
                out.append(''.join('?' if x=='?' else (r.choice(al) if r.random()<noise else c) for x,c in zip(t,txt[i:])));i+=len(t)
            return out
        a,b=cut(AB),cut(M)
        o=rep(a,2)+rep(b,2);v=[rep(shuf(a,r),2)+rep(shuf(b,r),2) for _ in range(60)];m=sum(v)/60;s=(sum((x-m)**2 for x in v)/60)**.5;z.append((o-m)/s)
        o=cross(a,b,2);v=[cross(shuf(a,r),shuf(b,r),2) for _ in range(60)];h2+=o>sum(v)/60
    z.sort();print(f'{name}, {int(noise*100)}% misread: z of repeated pairs median {z[N//2]:.1f}, 5th percentile {z[N//20]:.1f}; share of windows as low as the tablets {sum(x<=Z for x in z)/N:.2f}; shares more pairs than chance {h2/N:.2f}',flush=True)
r=random.Random(3);o=rep(AB,2)+rep(M,2);v=[rep(shuf(AB,r),2)+rep(shuf(M,r),2) for _ in range(2000)];m=sum(v)/2000;s=(sum((x-m)**2 for x in v)/2000)**.5;Z=(o-m)/s
if __name__=='__main__':
    print(f'tablets: z of repeated pairs {Z:.2f}')
    for name,src,scheme in (('Greek','el-gutenberg-demotic','greek'),('Latin','la-gutenberg','latin'),('Hebrew','he-sefaria-tanakh','hebrew')):
        f=os.path.join(D,src+'.txt')
        if not os.path.exists(f): print('no corpus',src);continue
        t=lm.norm(open(f,encoding='utf-8').read()[:3000000],scheme).replace(' ','')
        for n in (0,.2,.35): run(name,t,n)
