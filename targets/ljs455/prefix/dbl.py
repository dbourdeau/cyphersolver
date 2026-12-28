from units import *; import random, numpy as np
random.seed(1)
def seqs(mode):
    out=[]
    for h,u in U:
        cur=[]
        for x in u:
            if x=='|': out.append(cur);cur=[];continue
            cur.append(x if mode=='unit' else (x[1:] if x[0]=='A' and len(x)>1 else x))
        out.append(cur)
    return out
def lag(S,k): 
    n=sum(max(0,len(s)-k) for s in S); return sum(s[i]==s[i+k] for s in S for i in range(len(s)-k)),n
def shuffle(S):
    f=[x for s in S for x in s];random.shuffle(f);o=[];i=0
    for s in S:o.append(f[i:i+len(s)]);i+=len(s)
    return o
if __name__=="__main__":
  for mode in ('unit','base'):
      S=seqs(mode)
      for k in range(1,9):
          v,n=lag(S,k); sh=[lag(shuffle(S),k)[0] for _ in range(4000)]
          print(mode,'lag',k,v,'of',n,'exp %.1f'%np.mean(sh),'p>= %.4f p<= %.4f'%(np.mean([x>=v for x in sh]),np.mean([x<=v for x in sh])))
  s=''.join(open(f'corpus/{x}.let',encoding='utf8').read()[:300000] for x in ['jaldaki','jawbari','mansuri'])
  ic=sum(v*v for v in Counter(s).values())/len(s)**2
  for k in range(1,9): print('Arabic lag',k,'ratio %.2f'%(sum(a==b for a,b in zip(s,s[k:]))/len(s)/ic))
