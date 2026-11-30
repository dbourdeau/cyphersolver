import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,cv2,numpy as np
from scipy.spatial import Delaunay
from shapely.geometry import Polygon,Point
from shapely.prepared import prep
from faces import L
OUT='../../../docs/ljs51-book/voynich'
BW,BH=450,650
def load(i):
    im=cv2.imread(f'{OUT}/pages/{i}.jpg',cv2.IMREAD_GRAYSCALE)
    return cv2.resize(im,(BW,BH),interpolation=cv2.INTER_AREA)
def mask_of(g):
    sm=cv2.GaussianBlur(g,(5,5),0)
    m=(sm>38).astype(np.uint8)
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n<2: return np.ones_like(m)
    k=1+np.argmax(st[1:,4]); m=(lab==k).astype(np.uint8)
    # fill holes (pad with background so the flood starts outside the leaf)
    pad=np.pad(m,2); inv=(1-pad).astype(np.uint8); mk=np.zeros((inv.shape[0]+2,inv.shape[1]+2),np.uint8)
    cv2.floodFill(inv,mk,(0,0),2)
    m=(inv!=2).astype(np.uint8)[2:-2,2:-2]
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
    return m
def bbox(m):
    ys,xs=np.nonzero(m); return xs.min(),xs.max()+1,ys.min(),ys.max()+1
def build(fid,bid):
    gf,gb=load(fid),load(bid)
    mf=mask_of(gf); mb=mask_of(gb[:,::-1])      # back mirrored: spine-left like the front
    f0,f1,fy0,fy1=bbox(mf); b0,b1,by0,by1=bbox(mb)
    sx=(b1-b0)/(f1-f0); sy=(by1-by0)/(fy1-fy0)
    # warp back mask into front coords: front (x,y) -> back (bx,by)
    Minv=np.float32([[sx,0,b0-f0*sx],[0,sy,by0-fy0*sy]])
    mbw=cv2.warpAffine(mb,Minv,(BW,BH),flags=cv2.INTER_NEAREST|cv2.WARP_INVERSE_MAP) if False else None
    # sample: for each front pixel (x,y) take mb at (bx,by)
    xs,ys=np.meshgrid(np.arange(BW),np.arange(BH))
    bx=(xs*sx+b0-f0*sx).astype(np.float32); by=(ys*sy+by0-fy0*sy).astype(np.float32)
    mbw=cv2.remap(mb,bx,by,cv2.INTER_NEAREST,borderValue=0)
    m=mf&mbw
    if m.sum()<0.85*mf.sum(): m=mf
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    k=1+np.argmax(st[1:,4]); m=(lab==k).astype(np.uint8)
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
    c=max(cs,key=cv2.contourArea)[:,0,:].astype(np.float32)
    # simplify to roughly 60-130 points
    eps=1.0
    while True:
        ap=cv2.approxPolyDP(c.reshape(-1,1,2),eps,True)[:,0,:]
        if len(ap)<=110 or eps>8: break
        eps+=0.5
    poly=Polygon(ap)
    if not poly.is_valid: poly=poly.buffer(0)
    if poly.geom_type!='Polygon': poly=max(poly.geoms,key=lambda g:g.area)
    pts=np.array(poly.exterior.coords)[:-1]
    # densify boundary to <=14 px
    dense=[]
    for i in range(len(pts)):
        a,b=pts[i],pts[(i+1)%len(pts)]; n=max(1,int(np.ceil(np.hypot(*(b-a))/16)))
        for t in range(n): dense.append(a+(b-a)*t/n)
    dense=np.array(dense)
    # sign: boundary order any; fine
    pp=prep(poly)
    grid=[]
    s=14
    bd=poly.exterior
    for gy in np.arange(s/2,BH,s):
        for gx in np.arange(s/2,BW,s):
            p=Point(gx,gy)
            if pp.contains(p) and bd.distance(p)>5: grid.append((gx,gy))
    P=np.vstack([dense,np.array(grid)]) if grid else dense
    tri=Delaunay(P)
    keep=[]
    for t in tri.simplices:
        cen=P[t].mean(axis=0)
        if not pp.contains(Point(*cen)): continue
        a,b,c2=P[t]
        ar=(b[0]-a[0])*(c2[1]-a[1])-(b[1]-a[1])*(c2[0]-a[0])
        if abs(ar)<1e-3: continue
        keep.append(t if ar<0 else t[[0,2,1]])
    keep=np.array(keep)
    # back coords (in the mirrored-back box, which the viewer's mirrored texture expects)
    BX=P[:,0]*sx+b0-f0*sx; BY=P[:,1]*sy+by0-fy0*sy
    verts=[[round(float(P[i,0]),1),round(float(P[i,1]),1),round(float(BX[i]),1),round(float(BY[i]),1)] for i in range(len(P))]
    nb=len(dense)
    # drop unused vertices (none expected) — keep all
    return dict(vertices=verts,indices=[int(v) for v in keep.reshape(-1)],borders=[list(range(nb))]),dict(sx=sx,sy=sy,area=float(m.sum())/(BW*BH),nb=nb,nv=len(P))
if __name__=='__main__':
    meshes={};info={}
    for l in L:
        if l.get('board'): continue
        fid,bid=l['front']['id'],l['back']['id']
        mm,inf=build(fid,bid); meshes[fid]=mm; info[fid]=inf
    json.dump(meshes,open(f'{OUT}/leaf-meshes.json','w'),separators=(',',':'))
    json.dump(info,open('mesh_info.json','w'))
    print(len(meshes),os.path.getsize(f'{OUT}/leaf-meshes.json')/1e6,'MB')
    a=[v['area'] for v in info.values()];print('area min/med',min(a),np.median(a))
    print('nv med',np.median([v['nv'] for v in info.values()]),'nb med',np.median([v['nb'] for v in info.values()]))
    odd=[k for k,v in info.items() if abs(v['sx']-1)>0.1 or abs(v['sy']-1)>0.1];print('sx/sy off>10%:',odd)
