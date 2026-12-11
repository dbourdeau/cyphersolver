import json, pickle, numpy as np, sys
from PIL import Image
from scipy import ndimage as ndi
from skimage.segmentation import watershed
from skimage.feature import peak_local_max
letters="ا ب ت ث ج ح خ د ر ز س ش ص ض ط ظ ع غ ف ق ك ل م ن و ه ی".split()
tpl=pickle.load(open('keytpl.pkl','rb'))
S=24
def norm(b):
    b=b.astype(float)
    ys,xs=np.where(b>0.5)
    if len(ys)==0: return np.zeros((S,S))
    b=b[ys.min():ys.max()+1,xs.min():xs.max()+1]
    h,w=b.shape; sc=(S-4)/max(h,w)
    im=Image.fromarray((b*255).astype('uint8')).resize((max(1,int(w*sc)),max(1,int(h*sc))),Image.BILINEAR)
    out=np.zeros((S,S)); a=np.array(im)/255.
    y0=(S-a.shape[0])//2; x0=(S-a.shape[1])//2; out[y0:y0+a.shape[0],x0:x0+a.shape[1]]=a
    return ndi.gaussian_filter(out,1.0)
T={k:norm(v) for k,v in tpl.items()}
def score(f,t):
    best=-1
    for dy in (-1,0,1):
        for dx in (-1,0,1):
            g=np.roll(np.roll(f,dy,0),dx,1)
            a=g-g.mean(); b=t-t.mean()
            best=max(best,(a*b).sum()/np.sqrt((a*a).sum()*(b*b).sum()+1e-9))
    return best
def tokens(plate,crop,tag,marg,skipbig=70):
    im=Image.open(plate).convert('L').crop(crop); A=np.array(im).astype(float)
    bg=ndi.uniform_filter(A,61); B=(A<bg-30)&(A<150); B=ndi.binary_opening(B,structure=np.ones((2,2)))
    L=json.load(open(f'seg/{tag}.json')); res=[]
    for l in L:
        a,b=l['y']
        if b-a>skipbig: res.append(None); continue
        y0=max(0,a-4); sub=B[y0:b+4,marg:]
        dist=ndi.gaussian_filter(ndi.distance_transform_edt(sub),1.0)
        pk=peak_local_max(dist,min_distance=5,threshold_abs=2.2,labels=ndi.label(sub,structure=np.ones((3,3)))[0])
        mk=np.zeros(sub.shape,int)
        for i,(y,x) in enumerate(pk,1): mk[y,x]=i
        ws=watershed(-dist,mk,mask=sub); toks=[]
        for k,o in enumerate(ndi.find_objects(ws)):
            if o is None: continue
            m=(ws[o]==k+1)
            if m.sum()<40: continue
            toks.append({'x0':o[1].start+marg,'x1':o[1].stop+marg,'y0':o[0].start+y0,'y1':o[0].stop+y0,'bm':m})
        toks.sort(key=lambda t:-(t['x0']+t['x1'])/2); res.append(toks)
    return res
if __name__=='__main__':
    R=tokens('dp4.png',(560,270,1480,2620),'T',25)
    for ti,t in enumerate(R[0][:14]):
        f=norm(t['bm']); sc=sorted(((score(f,v),k) for k,v in T.items()),reverse=True)[:3]
        print(ti,t['x1']-t['x0'],t['y1']-t['y0'],[(k,round(s,2)) for s,k in sc])
