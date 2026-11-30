import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,glob,pickle,numpy as np,cv2
from scipy import ndimage
from scipy.spatial import Delaunay
from shapely.geometry import Polygon,Point,LineString
from shapely.prepared import prep
from PIL import Image,ImageFilter
from faces import L
OUT='../../../docs/ljs51-book/voynich'
BW,BH=450,650
HOLE_LEAVES={'v129b'}   # the only see-through holes found: f72r1 (and f72v1 behind it)
def loops(mask450x2):
    cs,hier=cv2.findContours(mask450x2,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    return cs,hier[0]
def simplify(c,eps):
    return cv2.approxPolyDP(c.reshape(-1,1,2),eps,True)[:,0,:].astype(np.float64)
def outline_polys(M,hole_comps=()):
    """M: analysis mask (h,w) 0/1 -> shapely polygon (with holes) in 450x650 box coords"""
    f=cv2.resize(M.astype(np.float32),(BW*2,BH*2),interpolation=cv2.INTER_LINEAR)
    f=cv2.GaussianBlur(f,(0,0),1.0)
    m=(f>0.5).astype(np.uint8)
    pad=np.pad(m,1,mode='edge'); pad[0,:]=0 if False else pad[0,:]
    cs,h=loops(np.pad(m,1,mode='edge'))
    outer=[(i,c) for i,c in enumerate(cs) if h[i][3]<0]
    i0,c0=max(outer,key=lambda t:cv2.contourArea(t[1]))
    eps=1.2
    while True:
        o=simplify(c0,eps)
        if len(o)<=260 or eps>6: break
        eps+=0.4
    def fix(p): return np.clip((p-1)/2.0,0,[BW,BH])
    shell=fix(o)
    holes=[]
    for comp in hole_comps:       # see-through holes: only the ones identified by hand (see holes.py / README)
        hc,_=cv2.findContours(cv2.dilate(comp,np.ones((3,3),np.uint8)),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        hp=cv2.approxPolyDP(max(hc,key=cv2.contourArea),1.0,True)[:,0,:].astype(np.float64)
        if len(hp)>=3: holes.append(np.clip(hp,0,[BW,BH]))
    poly=Polygon(shell,holes)
    if not poly.is_valid: poly=poly.buffer(0)
    if poly.geom_type!='Polygon': poly=max(poly.geoms,key=lambda g:g.area)
    return poly,eps
def densify(ring,step):
    pts=np.array(ring.coords)[:-1]; out=[]
    for i in range(len(pts)):
        a,b=pts[i],pts[(i+1)%len(pts)]; n=max(1,int(np.ceil(np.hypot(*(b-a))/step)))
        for t in range(n): out.append(a+(b-a)*t/n)
    return np.array(out)
def mesh_of(poly,sp=12.5):
    rings=[poly.exterior]+list(poly.interiors)
    bpts=[densify(r,12) for r in rings]
    P=[b for b in bpts]
    pp=prep(poly); bd=poly.boundary
    grid=[]
    for gy in np.arange(sp/2,BH,sp):
        for gx in np.arange(sp/2,BW,sp):
            p=Point(gx,gy)
            if pp.contains(p) and bd.distance(p)>5: grid.append((gx,gy))
    allp=np.vstack(P+[np.array(grid)]) if grid else np.vstack(P)
    tri=Delaunay(allp); keep=[]
    pb=poly.buffer(0.6)
    ppb=prep(pb)
    for t in tri.simplices:
        a,b,c=allp[t]
        cen=(a+b+c)/3
        if not pp.contains(Point(*cen)): continue
        ok=all(ppb.contains(Point(*((u+v)/2))) for u,v in ((a,b),(b,c),(c,a)))
        if not ok: continue
        ar=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(ar)<1e-3: continue
        keep.append(t if ar<0 else t[[0,2,1]])
    loops_idx=[]; k=0
    for b in bpts: loops_idx.append(list(range(k,k+len(b)))); k+=len(b)
    return allp,np.array(keep),loops_idx
def crop(im,x0,y0,w,h):
    H,W=im.shape[:2]
    out=np.zeros((h,w,3),np.uint8)
    xa,ya=max(0,x0),max(0,y0); xb,yb=min(W,x0+w),min(H,y0+h)
    if xb>xa and yb>ya: out[ya-y0:yb-y0,xa-x0:xb-x0]=im[ya:yb,xa:xb]
    return out
def fill_outside(img,mask_small,er):
    """img BGR (h,w); mask_small = 450x650 float/uint8 inside mask in this image's own orientation"""
    h,w=img.shape[:2]
    m=cv2.resize(mask_small.astype(np.float32),(w,h),interpolation=cv2.INTER_LINEAR)
    m=(cv2.GaussianBlur(m,(0,0),0.8)>0.5).astype(np.uint8)
    if er: m=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*er+1,2*er+1)))
    if m.all() or not m.any(): return img
    idx=ndimage.distance_transform_edt(m==0,return_distances=False,return_indices=True)
    return img[idx[0],idx[1]]
def savejpg(path,img,q,detail=False):
    pil=Image.fromarray(img[:,:,::-1])
    if detail: pil=pil.filter(ImageFilter.GaussianBlur(0.7)); pil.save(path,quality=52,optimize=True,progressive=True,subsampling=2)
    else: pil.save(path,quality=85,optimize=True,subsampling=2)
if __name__=='__main__':
    res=pickle.load(open('work/stage2.pkl','rb'))
    if os.path.exists('work/stage2_part.pkl'): res.update(pickle.load(open('work/stage2_part.pkl','rb')))
    only=set(sys.argv[1:]); meshes={}; info={}
    if os.path.exists('work/mesh_info.json') and only: info=json.load(open('work/mesh_info.json'))
    if os.path.exists(OUT+'/leaf-meshes.json') and only: meshes=json.load(open(OUT+'/leaf-meshes.json'))
    byc={}
    for l in L:
        if l.get('board'): continue
        if only and l['front']['id'] not in only: continue
        byc.setdefault(l['front']['canvas'],[]).append(l)
        byc.setdefault(l['back']['canvas'],[]).append(l)
    done=set()
    cache={}
    def master(c):
        if c not in cache:
            cache.clear(); cache[c]=cv2.imread(glob.glob(f'master/{c:03d}_*.jpg')[0])
        return cache[c]
    # mesh first (cheap)
    for l in L:
        if l.get('board'): continue
        fid=l['front']['id']
        if only and fid not in only: continue
        r=res[fid]
        hc=[]
        if fid in HOLE_LEAVES:
            import holes as H
            m450=cv2.resize(r['Mfin'].astype(np.uint8),(BW,BH),interpolation=cv2.INTER_NEAREST)
            hc=[x[6] for x in H.detect(cv2.imread(f'{OUT}/pages/{fid}.jpg'),m450)]
        poly,eps=outline_polys(r['Mfin'],hc)
        P,T,loops_idx=mesh_of(poly)
        verts=[[round(float(x),1),round(float(y),1),round(float(x),1),round(float(y),1)] for x,y in P]
        meshes[fid]=dict(vertices=verts,indices=[int(v) for v in T.reshape(-1)],borders=loops_idx)
        info[fid]=dict(nv=len(P),nt=len(T),nb=len(loops_idx[0]),holes=len(loops_idx)-1,eps=eps,area=poly.area/(BW*BH),flag=r['flag'],iou=r['iou'],du=r['du'],dv=r['dv'])
        fm=cv2.resize(r['Mfin'].astype(np.uint8),(BW,BH),interpolation=cv2.INTER_NEAREST)
        for comp in hc: fm[cv2.dilate(comp,np.ones((3,3),np.uint8))>0]=0
        np.save(f'work/final_{fid}.npy',fm)
    json.dump(meshes,open(OUT+'/leaf-meshes.json','w'),separators=(',',':'))
    json.dump(info,open('work/mesh_info.json','w'))
    print('meshes',len(meshes),os.path.getsize(OUT+'/leaf-meshes.json')/1e6,'MB')
    # images
    for c in sorted(byc):
        im=master(c)
        for l in byc[c]:
            for side in ('front','back'):
                f=l[side]
                if f['canvas']!=c: continue
                r=res[l['front']['id']]; bx=r['fbox'] if side=='front' else r['bbox']
                x0,y0,w,h=int(bx['x0']),int(bx['y0']),int(bx['w']),int(bx['h'])
                cr=crop(im,x0,y0,w,h)
                mk=poly_mask=np.load(f"work/final_{l['front']['id']}.npy")
                if side=='back': mk=mk[:,::-1]
                p=cv2.resize(cr,(720,1040),interpolation=cv2.INTER_AREA)
                p=fill_outside(p,mk,2)
                savejpg(f"{OUT}/pages/{f['id']}.jpg",p,85)
                d=cv2.resize(cr,(1500,2160),interpolation=cv2.INTER_AREA)
                d=fill_outside(d,mk,4)
                savejpg(f"{OUT}/detail/{f['id']}.jpg",d,52,True)
        print('canvas',c,flush=True)
