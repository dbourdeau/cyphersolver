import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,glob,numpy as np,cv2
from scipy import ndimage
from scipy.spatial import Delaunay
from shapely.geometry import Polygon,Point
from shapely.prepared import prep
from faces import L
OUT='../../../docs/ljs51-book/voynich'
S=6
HN,WN=3564,2610
SCALE={129:2760/3528}
meta=json.load(open('work/masks/meta.json'))
BW,BH=450,650
def hw(c):
    k=SCALE.get(c,1.0); return int(round(HN*k)),int(round(WN*k))
def row_extent(m):
    cov=m.sum(axis=1); wm=np.median(cov[cov>0]); ys=np.nonzero(cov>0.5*wm)[0]; return ys.min(),ys.max()+1
def window(m,xg,y0,w,h,gut):
    """leaf-frame window (u from gutter outward, v down) from analysis mask m; sizes in analysis px; zero padded"""
    out=np.zeros((h,w),np.uint8)
    H,W=m.shape
    for_u=np.arange(w)
    xs=(xg+for_u) if gut=='L' else (xg-for_u)
    ys=np.arange(h)+y0
    okx=(xs>=0)&(xs<W); oky=(ys>=0)&(ys<H)
    sub=m[np.ix_(ys[oky],xs[okx])]
    out[np.ix_(np.nonzero(oky)[0],np.nonzero(okx)[0])]=sub
    return out
def shifted(m,du,dv):
    out=np.zeros_like(m)
    h,w=m.shape
    ys0,ys1=max(0,dv),min(h,h+dv); xs0,xs1=max(0,du),min(w,w+du)
    out[ys0:ys1,xs0:xs1]=m[ys0-dv:ys1-dv,xs0-du:xs1-du]
    return out
def iou(a,b): 
    u=(a|b).sum(); return (a&b).sum()/u if u else 0
def process(leaf):
    ff,bb=leaf['front'],leaf['back']
    mf=np.load(f"work/masks/{ff['id']}.npz")['m']; mb=np.load(f"work/masks/{bb['id']}.npz")['m']
    gf,gb=meta[ff['id']]['gutter'],meta[bb['id']]['gutter']
    hn,wn=hw(ff['canvas']); hnb,wnb=hw(bb['canvas'])
    # one physical box: height/width of the front canvas scale; the back is scaled to it if its canvas scale differs
    kb=hnb/hn
    h,w=int(hn/S),int(wn/S)
    ta,tb=row_extent(mf); yf0=int(round((ta+tb)/2-h/2))
    xgf=meta[ff['id']]['xg']
    ta2,tb2=row_extent(mb); yb0=int(round((ta2+tb2)/2-h*kb/2)); xgb=meta[bb['id']]['xg']
    Mf=window(mf,xgf,yf0,w,h,gf)
    # back window sampled at the back canvas scale (kb) -> resize to the frame
    wb,hb=int(round(w*kb)),int(round(h*kb))
    best=(-1,0,0)
    for dv in range(-18,19,2):
        for du in range(-48,49,2):
            Mbw=window(mb,xgb+du*(1 if gb=='L' else -1)*0 + (du if gb=='L' else du),yb0+dv,wb,hb,gb)
            Mbf=cv2.resize(Mbw,(w,h),interpolation=cv2.INTER_NEAREST) if kb!=1 else Mbw
            v=iou(Mf,Mbf)
            if v>best[0]: best=(v,du,dv)
    v,du,dv=best
    # refine 1 px
    for ddv in (-1,0,1):
        for ddu in (-1,0,1):
            du2,dv2=du+ddu,dv+ddv
            Mbw=window(mb,xgb+du2,yb0+dv2,wb,hb,gb); Mbf=cv2.resize(Mbw,(w,h),interpolation=cv2.INTER_NEAREST) if kb!=1 else Mbw
            v2=iou(Mf,Mbf)
            if v2>v: v,du,dv=v2,du2,dv2
    Mbw=window(mb,xgb+du,yb0+dv,wb,hb,gb); Mbf=cv2.resize(Mbw,(w,h),interpolation=cv2.INTER_NEAREST) if kb!=1 else Mbw
    Mfin=Mf&Mbf
    if Mfin.sum()<0.8*Mf.sum():
        Mfin=Mf   # registration failed: use the front outline alone
        flag='front-only'
    else: flag='intersection'
    # master-pixel boxes (front, back)
    fbox=dict(x0=xgf*S if gf=='L' else xgf*S-wn, y0=yf0*S, w=wn, h=hn, gut=gf)
    bbox=dict(x0=(xgb+du)*S if gb=='L' else (xgb+du)*S-int(wn*kb), y0=(yb0+dv)*S, w=int(round(wn*kb)), h=int(round(hn*kb)), gut=gb)
    return dict(Mfin=Mfin,Mf=Mf,Mbf=Mbf,iou=float(v),du=du,dv=dv,flag=flag,fbox=fbox,bbox=bbox,wh=(w,h))
if __name__=='__main__':
    import pickle
    only=set(sys.argv[1:]); res={}
    for l in L:
        if l.get('board'): continue
        if only and l['front']['id'] not in only: continue
        r=process(l); res[l['front']['id']]=r
        print(l['front']['id'],r['flag'],round(r['iou'],3),r['du'],r['dv'],flush=True)
    if only and os.path.exists('work/stage2_part.pkl'): old=pickle.load(open('work/stage2_part.pkl','rb')); old.update(res); res=old
    pickle.dump(res,open('work/stage2.pkl' if not only else 'work/stage2_part.pkl','wb'))
