import sys,re,importlib.util,json
import numpy as np
from pathlib import Path
base=Path(sys.argv[1]).resolve()/'targets'
sys.path.insert(0,str((base/'stomoniakov1921').resolve()))
import verify_stomoniakov as s
w=s.load_frozen_wikipedia()
wt=s.translit_1921(w,1921).lower()
corpus=[re.sub('[^a-z]','',wt)]
for name in ['chicherin1919no1499/decryption.txt', 'chicherin1919no1586/decryption.txt', 'rossia1920/6245/decryption.txt', 'rossia1920/6217/decryption.txt', 'rossia1920/6284/decryption.txt', 'rossia1920/6604/decryption.txt', 'rossia1920/6243/decryption.txt', 'lejava1921/decryption.txt', 'voikov1921/decryption.txt', 'kopp1920/telegrams/6208/decryption.txt', 'kopp1920/telegrams/6644/decryption.txt', 'kopp1920/telegrams/6645/literal.txt', 'stomoniakov1921/decryption_m0616.txt', 'stomoniakov1921/decryption_m0505.txt', 'stomoniakov1921/decryption_m0516.txt', 'stomoniakov1921/decryption_m0426.txt', 'violet1920/6714/decryption.txt']:
 f=base/name
 text="".join(f.read_text().lower().split())
 corpus.extend(re.split("[?]+",text))
def counts(parts):
 c=np.zeros((26,)*4)
 for x in parts:
  if len(x)<4:continue
  a=np.frombuffer(x.encode('ascii'),dtype=np.uint8)-97
  np.add.at(c,(a[:-3],a[1:-2],a[2:-1],a[3:]),1)
 return c
c=counts(corpus[:1])+3*counts(corpus[1:])
p=c.sum((0,1,2))+15;p=p/p.sum()
b=np.einsum('i,j,k,l->ijkl',p,p,p,p)
p4=c/c.sum()
# approximate transmission noise with 13% independent resampling at each site
for j in range(4):
 shape=[1]*4;shape[j]=26
 p4=.87*p4+.13*p4.sum(j,keepdims=True)*p.reshape(shape)
p4=.93*p4+.07*b
L=np.zeros((27,)*4)
for mask in range(16):
 idx=tuple(26 if mask>>i&1 else slice(26) for i in range(4))
 axis=tuple(i for i in range(4) if mask>>i&1)
 L[idx]=np.log(p4.sum(axis)/b.sum(axis))
# A completely unknown window integrates both distributions to one.
# Set the exact log ratio rather than keeping a summation rounding residual.
L[(26,) * 4] = 0.0
L.astype(np.float32).tofile(sys.argv[2])
