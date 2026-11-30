import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import glob,cv2,numpy as np,json
from scipy.signal import find_peaks
C={120:[0.028,0.973],121:[0.027,0.967],122:[0.02,0.995],123:[0.03,0.98],125:[0.0,0.974],126:[0,0.9],129:[0.0,0.985],130:[0,0.985],155:[0,1],161:[0.0,0.978],163:[0.0,0.97],169:[0,0.97],177:[0.0,0.977],179:[0,0.995]}
out={}
for c,(a,b) in C.items():
    g=cv2.imread(glob.glob(f'master/{c:03d}_*.jpg')[0],cv2.IMREAD_GRAYSCALE); H,W=g.shape
    s=cv2.resize(g,(W//6,H//6),interpolation=cv2.INTER_AREA)
    h,w=s.shape; core=s[int(h*.12):int(h*.88)]
    p=np.percentile(core,50,axis=0).astype(np.float32)
    k=int(0.03*w)|1; base=cv2.blur(p.reshape(1,-1),(k,1)).ravel()
    d=base-p      # positive = dark dip
    d[:int(a*w)]=0; d[int(b*w):]=0
    pk,pr=find_peaks(d,height=4,distance=int(0.03*w))
    out[c]=[(round(float(x)/w,3),round(float(d[x]),1)) for x in pk]
    print(c,W,H,out[c])
