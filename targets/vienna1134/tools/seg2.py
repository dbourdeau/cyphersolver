import sys
from PIL import Image
import numpy as np
from scipy.signal import find_peaks
p,x0,x1,y0,y1,d=sys.argv[1],*map(int,sys.argv[2:7])
im=np.asarray(Image.open(p).convert('L')).astype(float)
reg=im[y0:y1,x0:x1]
thr=np.percentile(reg,8)
ink=(reg<thr).sum(1)
s=np.convolve(ink,np.ones(15)/15,'same')
pk,_=find_peaks(s,distance=d,prominence=5)
print(','.join(str(int(p+y0)) for p in pk))
