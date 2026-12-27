import sys,site,os
sys.path.append(site.getusersitepackages())
from PIL import Image
seen=sys.argv[1]; S=open(seen).read().split('\n') if os.path.exists(seen) else []
prev=None;out=[]
for f in sys.argv[2:]:
    im=Image.open(f).convert('L').resize((32,32)); d=list(im.getdata())
    m=sum(d)/len(d); white=sum(x>235 for x in d)/len(d)
    b=im.getbbox()
    # shift-tolerant: compare sorted row means
    r=sorted(sum(d[i*32:(i+1)*32])/32 for i in range(32))
    if white>0.35: prev=None if prev is None else prev; continue
    if prev and max(abs(a-b) for a,b in zip(r,prev))<6: continue
    prev=r
    if f not in S: out.append(f)
print(' '.join(out))
