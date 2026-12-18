from pathlib import Path
from collections import Counter
import random
from positions import P
for lang in ['de','fr','en']:
 a=Path(lang+'.answer').read_text().split();assert list(map(len,a))==list(map(len,P))
 s=''.join(a)
 c=Counter(s)
 ids=sorted(set(sum(P,[])))
 rng=random.Random(9955)
 rng.shuffle(ids)
 m={z:[ids.pop()]for z in c}
 while ids:
  z=max(m,key=lambda x:c[x]/len(m[x]))
  m[z].append(ids.pop())
 enc={}
 for z in m:
  enc[z]=[m[z][i%len(m[z])]for i in range(c[z])]
  rng.shuffle(enc[z])
 out=[[enc[z].pop() for z in t]for t in a];assert len(set(sum(out,[])))==35
 Path(lang+'.ctrl35').write_text(''.join(' '.join(map(str,t))+'\n'for t in out))
