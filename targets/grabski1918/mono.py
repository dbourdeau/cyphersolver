"""Monoalphabetic test of the Grabski dispatch: python mono.py  (cached quadgram models only, network blocked)"""
import socket,sys,random,collections
def _no(*a,**k): raise OSError('network blocked')
socket.socket.connect=_no
import pathlib; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[2]))  # repository root
import numpy as np
from lang import lm
T=''.join(l.strip().replace(' ','').replace('.','') for l in open(__file__.replace('mono.py','ct.txt')) if l[0]!='#')
A='abcdefghijklmnopqrstuvwxyz'
def solve(t,m,restarts=6,it=6000,seed=1):
  rnd=random.Random(seed); idx=np.array([A.index(c) for c in t]); best=(-1e18,None)
  al=m.alpha; pos=np.array([al.index(c) if c in al else 0 for c in A])
  sc=lambda k: m.score_idx(pos[k[idx]])
  fr=[A.index(c) for c,_ in collections.Counter(t).most_common()]+[i for i in range(26) if A[i] not in t]
  for r in range(restarts):
    k=np.zeros(26,int)
    order=list('easintrulodcmpvqfbghjxyzkw'); 
    if r: 
      for _ in range(r*4): i,j=rnd.sample(range(26),2); order[i],order[j]=order[j],order[i]
    for f,o in zip(fr,order): k[f]=A.index(o)
    s=sc(k); T0=30.
    for n in range(it):
      i,j=rnd.sample(range(26),2); k[i],k[j]=k[j],k[i]; s2=sc(k)
      if s2>=s or rnd.random()<np.exp((s2-s)/(T0*(1-n/it)+.01)): s=s2
      else: k[i],k[j]=k[j],k[i]
    if s>best[0]: best=(s,k.copy())
  return best[0]/len(t),''.join(A[best[1][i]] for i in idx),dict((A[i],A[best[1][i]]) for i in set(idx))
for name in ('fr-modern','pl-modern','de-modern'):
  m=lm.load(name,order=4,spaces=False)
  for lab,t in (('text',T),('reversed',T[::-1])):
    s,p,k=solve(t,m); print(name,lab,round(s,3),p[:400],sorted(k.items()) if lab=='text' else '')
  L=list(T); random.Random(5).shuffle(L); print(name,'shuffled',round(solve(''.join(L),m,3)[0],3))
