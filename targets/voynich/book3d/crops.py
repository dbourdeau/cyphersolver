import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,glob,os,sys,cv2,numpy as np
from faces import L,SPINE,LABEL
os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
OUT='../../../docs/ljs51-book/voynich'
os.makedirs(OUT+'/pages',exist_ok=True); os.makedirs(OUT+'/detail',exist_ok=True); os.makedirs(OUT+'/fold',exist_ok=True)
A=json.load(open('boxes_auto.json'))
try: OV=json.load(open('boxes_override.json'))
except Exception: OV={}
def canvas_box(c):
    if str(c) in OV: return OV[str(c)]
    return A[str(c)]['box']
COVER={0,1,212}
faces=[]  # (spec,kind)
for l in L:
    faces+= [l['front'],l['back']]
    if 'fold' in l:
        for k in ('front','back'):
            f=l['fold'][k]
            if f: faces.append(dict(f,fold=True))
faces.append(SPINE)
byc={}
for f in faces: byc.setdefault(f['canvas'],[]).append(f)
boxes={}
def box_for(f,W,H):
    c=f['canvas']
    if c in COVER or c in (211,):
        x0,y0,x1,y1=A[str(c)]['outer']
    else:
        x0,y0,x1,y1=canvas_box(c)
    if f.get('xr'): x0,x1=int(f['xr'][0]*W),int(f['xr'][1]*W)
    if f.get('yr'): y0,y1=int(f['yr'][0]*H),int(f['yr'][1]*H)
    return [x0,y0,x1,y1]
todo=sorted(byc) if len(sys.argv)<2 else [int(a) for a in sys.argv[1:]]
for c in todo:
    im=cv2.imread(glob.glob(f'master/{c:03d}_*.jpg')[0]); H,W=im.shape[:2]
    for f in byc[c]:
        b=box_for(f,W,H); x0,y0,x1,y1=b
        crop=im[max(0,y0):y1,max(0,x0):x1]
        key=f['id']+('F' if f.get('fold') else '')
        boxes[key]=dict(canvas=c,box=b,size=[W,H])
        if f.get('fold'):
            s=min(1,2800/crop.shape[1]); r=cv2.resize(crop,(int(crop.shape[1]*s),int(crop.shape[0]*s)),interpolation=cv2.INTER_AREA)
            cv2.imwrite(f"{OUT}/fold/{f['id']}.jpg",r,[cv2.IMWRITE_JPEG_QUALITY,82]); continue
        p=cv2.resize(crop,(720,1040),interpolation=cv2.INTER_AREA)
        cv2.imwrite(f"{OUT}/pages/{f['id']}.jpg",p,[cv2.IMWRITE_JPEG_QUALITY,85])
        if c not in COVER and c!=211:
            d=cv2.resize(crop,(1500,2160),interpolation=cv2.INTER_AREA)
            from PIL import Image,ImageFilter
            Image.fromarray(d[:,:,::-1]).filter(ImageFilter.GaussianBlur(0.7)).save(f"{OUT}/detail/{f['id']}.jpg",quality=52,optimize=True,progressive=True,subsampling=2)
    del im
old={}
if os.path.exists('boxes.json'): old=json.load(open('boxes.json'))
old.update(boxes); json.dump(old,open('boxes.json','w'))
print('done',len(boxes))
