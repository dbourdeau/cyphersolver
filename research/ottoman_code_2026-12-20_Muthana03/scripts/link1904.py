# Does the 1904 book (same-page line offsets of identified words) reappear in the 1915-18 numberings?
from corp import *
import numpy as np, random
random.seed(1)
def mat(h,conv):
    M=np.zeros((100,100))
    for g,n in counter(h).items():
        p,l=(int(g[2:]),int(g[:2])) if conv=='last' else (int(g[:2]),int(g[2:]))
        M[p,l]+=n
    return M
def best(M,offs,sign=1):
    S=sum(np.log1p(np.roll(M,-sign*o,axis=1)) for o in offs)   # S[p,t]=sum log1p M[p,(t+sign*o)]
    i=np.unravel_index(np.argmax(S),S.shape); return S.max(),i
sets_={'de/de la/de l\'/dans':[84,90,92,69],'de/de la/de l\'':[84,90,92],'a-page':[27,32,53,83],'so-page':[99,34,64],'et/etait':[46,55],'porte/pour':[39,67]}
if __name__=='__main__':
  for h in ('H1','H2'):
    for conv in ('last','first'):
      M=mat(h,conv)
      for name,offs in sets_.items():
        for sign in (1,-1):
          b,i=best(M,offs,sign)
          ctl=np.array([best(M,random.sample(range(100),len(offs)),1)[0] for _ in range(2000)])
          p,t=i
          print(h,conv,'%-22s'%name,sign,'best %.2f page %02d shift %02d freqs %s'%(b,p,t,[int(M[p,(t+sign*o)%100]) for o in offs]),'| ctl mean %.2f p=%.3f'%(ctl.mean(),(ctl>=b).mean()))
