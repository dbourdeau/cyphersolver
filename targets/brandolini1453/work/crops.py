# Per-line crops of a family C page: python crops.py PAGE.jpg OUTDIR
import numpy as np,sys,os
from PIL import Image
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d
f,out=sys.argv[1],sys.argv[2];os.makedirs(out,exist_ok=True)
im=Image.open(f);a=np.array(im.convert('L')).astype(float);h,w=a.shape
x0,x1=int(w*.18),int(w*.88)
sub=a[:,x0:x1];ink=(sub<np.median(sub)-40).sum(1);p=gaussian_filter1d(ink.astype(float),4)
pk,_=find_peaks(p,distance=24,prominence=p.max()*.04,height=p.max()*.08)
print(len(pk),list(map(int,pk)))
# horizontal ink extent
for i,y in enumerate(pk):
    band=a[max(0,y-26):y+26]
    cols=(band<np.median(band)-40).sum(0);xs=np.where(gaussian_filter1d(cols.astype(float),8)>1.5)[0]
    L,R=(int(xs.min())-10,int(xs.max())+10) if len(xs) else (0,w)
    L=max(L,0);R=min(R,w);n=max(1,int(np.ceil((R-L)/420)));step=(R-L)/n
    for j in range(n):
        a0=int(L+j*step)-25;a1=int(L+(j+1)*step)+25;a0=max(a0,0);a1=min(a1,w)
        im.crop((a0,max(0,y-30),a1,y+26)).resize(((a1-a0)*3,168),Image.LANCZOS).save(f'{out}/L{i+1:02d}_{j}.png')
