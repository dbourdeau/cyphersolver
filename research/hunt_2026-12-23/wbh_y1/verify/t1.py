import sys; sys.path.insert(0,__import__('os').path.dirname(__file__))
from w37 import *
from collections import Counter
allg=W1+W2
print(len(W1),len(W2))
# digit freq per position
for i in range(6): print(i,Counter(g[i] for g in allg).most_common())
# pair-range test for additive period p (groups), digitwise mod 10 and integer
for per in (1,2,3):
  for mode in ('digit','int'):
    ok=[]
    for par in range(per):
      gs=[g for k,g in enumerate(W2) if k%per==par]
      for pos in range(3):
        cnt=0
        for a in range(100):
          good=True
          for g in gs:
            if mode=='int':
              pass
            c=int(g[2*pos:2*pos+2])
            if mode=='digit': v=((c//10-a//10)%10)*10+(c%10-a%10)%10
            else: v=(c-a)%100
            if not 1<=v<=33: good=False;break
          cnt+=good
        ok.append(cnt)
    print(per,mode,ok)
