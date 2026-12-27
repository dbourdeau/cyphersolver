"""Cut the pages of the Taiping jing doubled characters (Daozang, three-publisher ed., vol. 24) into single signs and count them.
python -I segment_fuwen.py <dir with cNNN.png> <first> <last>   -> prints signs per register and column, writes cells/<page>_<reg>_<col>_<row>.png
Blocks more than 0.06 page widths wide are taken as signs; running titles and the ordinary text of the juan headings are narrower or are dropped by hand."""
import sys,site,os; sys.path.append(site.getusersitepackages())
from PIL import Image
import numpy as np
d=sys.argv[1]; a,b=int(sys.argv[2]),int(sys.argv[3]); os.makedirs(os.path.join(d,'cells'),exist_ok=True)
def runs(v,gap,minlen):
    out=[]; s=None; last=None
    for i,x in enumerate(v):
        if x:
            if s is None: s=i
            last=i
        elif s is not None and i-last>gap:
            if last-s+1>=minlen: out.append((s,last+1))
            s=None
    if s is not None and last-s+1>=minlen: out.append((s,last+1))
    return out
tot=0
for p in range(a,b+1):
    f=os.path.join(d,'c%d.png'%p)
    if not os.path.exists(f): print(p,'missing'); continue
    im=Image.open(f).convert('L'); A=np.array(im)<128; H,W=A.shape
    # frame: long dark rows and columns
    rows=[i for i in range(H) if A[i].sum()>0.6*W]; cols=[j for j in range(W) if A[:,j].sum()>0.6*H]
    top,bot=min(rows),max(rows); left,right=min(cols),max(cols)
    # register lines: mostly dotted, take thirds
    h=(bot-top)/3; line=[]
    for reg in range(3):
        y0=int(top+reg*h)+14; y1=int(top+(reg+1)*h)-10
        R=A[y0:y1,left+14:right-12]
        cs=runs(R.sum(0)>2,int(0.012*W),int(0.045*W))
        for ci,(x0,x1) in enumerate(reversed(cs)):
            C=R[:,x0:x1]; rs=runs(C.sum(1)>1,int(0.0035*H),int(0.022*H))
            line.append((reg,ci,len(rs)))
            for ri,(q0,q1) in enumerate(rs):
                im.crop((left+14+x0-4,y0+q0-4,left+14+x1+4,y0+q1+4)).save(os.path.join(d,'cells','%d_%d_%d_%d.png'%(p,reg,ci,ri)))
    n=sum(x[2] for x in line); tot+=n
    print(p,'page',p-8,n,' | '.join(','.join(str(x[2]) for x in line if x[0]==r) for r in range(3)))
print('total',tot)
