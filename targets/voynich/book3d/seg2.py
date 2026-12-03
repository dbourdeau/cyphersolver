import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,glob,cv2,numpy as np
S=6   # analysis scale (master px per analysis px)
_cache={}
def load_small(c):
    if c in _cache: return _cache[c]
    im=cv2.imread(glob.glob(f'master/{c:03d}_*.jpg')[0])
    sm=cv2.resize(im,(im.shape[1]//S,im.shape[0]//S),interpolation=cv2.INTER_AREA)
    _cache.clear(); _cache[c]=sm; return sm
def grab(sm,box,xr_lim,gutter,inflate=0.04):
    """box = old box in master px [x0,y0,x1,y1]; xr_lim = [xa,xb] hard limits (master px) or None; gutter 'L'|'R'.
    returns mask (uint8 0/1) at analysis scale, full canvas size"""
    H,W=sm.shape[:2]
    x0,y0,x1,y1=[v/S for v in box]
    bw,bh=x1-x0,y1-y0
    # ROI: inflate top/bottom and the fore-edge side only
    fl=inflate*bw; fv=inflate*bh
    rx0=x0-(fl if gutter=='R' else 0.0); rx1=x1+(fl if gutter=='L' else 0.0)
    ry0=y0-fv; ry1=y1+fv
    if xr_lim: rx0=max(rx0,xr_lim[0]/S); rx1=min(rx1,xr_lim[1]/S)
    rx0,ry0,rx1,ry1=[int(round(v)) for v in (max(0,rx0),max(0,ry0),min(W,rx1),min(H,ry1))]
    roi=sm[ry0:ry1,rx0:rx1]
    gray=cv2.cvtColor(roi,cv2.COLOR_BGR2GRAY)
    mask=np.full(gray.shape,cv2.GC_PR_BGD,np.uint8)
    bx0,by0,bx1,by1=int(x0-rx0),int(y0-ry0),int(x1-rx0),int(y1-ry0)
    mask[max(0,by0):by1,max(0,bx0):bx1]=cv2.GC_PR_FGD
    cx0=bx0+int(0.06*bw); cx1=bx1-int(0.06*bw); cy0=by0+int(0.06*bh); cy1=by1-int(0.06*bh)
    mask[cy0:cy1,cx0:cx1]=cv2.GC_FGD
    blk=cv2.GaussianBlur(gray,(5,5),0)<34
    mask[blk]=cv2.GC_BGD
    mask[cy0:cy1,cx0:cx1][blk[cy0:cy1,cx0:cx1]]=cv2.GC_PR_BGD   # a dark hole inside the core stays arguable
    img=cv2.GaussianBlur(roi,(3,3),0)
    lab=cv2.cvtColor(img,cv2.COLOR_BGR2LAB)
    bgd=np.zeros((1,65),np.float64); fgd=np.zeros((1,65),np.float64)
    cv2.grabCut(lab,mask,None,bgd,fgd,6,cv2.GC_INIT_WITH_MASK)
    m=((mask==cv2.GC_FGD)|(mask==cv2.GC_PR_FGD)).astype(np.uint8)
    full=np.zeros((H,W),np.uint8); full[ry0:ry1,rx0:rx1]=m
    return full
def clean(full,gutter_x=None,gutter='L',min_hole=40):
    """largest component; fill only small / non-dark holes handled by caller; here fill specks"""
    n,lab,st,_=cv2.connectedComponentsWithStats(full)
    if n<2: return full
    k=1+np.argmax(st[1:,4]); m=(lab==k).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    return m
def fill_holes(m,sm,dark=75,minarea=6):
    """fill enclosed background regions unless they are dark (see-through) and larger than minarea"""
    pad=np.pad(m,1); inv=(1-pad).astype(np.uint8)
    n,lab,st,_=cv2.connectedComponentsWithStats(inv,connectivity=4)
    g=cv2.cvtColor(sm,cv2.COLOR_BGR2GRAY)
    out=m.copy()
    # background component touching the border = label of (0,0)
    bg=lab[0,0]
    for k in range(1,n):
        if k==bg: continue
        reg=(lab==k)[1:-1,1:-1]
        if st[k,4]<minarea or g[reg].mean()>dark: out[reg]=1
    return out
