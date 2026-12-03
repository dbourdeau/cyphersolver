import glob, sys
import numpy as np
from PIL import Image, ImageOps, ImageFilter
SRC='C:/Users/dbour/cypher/research/newberry_visit_2026-12-02/3_ayer_ms_1425'
_cache={}
def load(num):
    if num not in _cache:
        f=glob.glob(f'{SRC}/{num:03d}_*.jpg')[0]
        _cache[num]=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    return _cache[num]
def strip(num,x0,y0,x1,y1,out,width=2000,thr=None):
    im=load(num).crop((x0,y0,x1,y1))
    g=np.asarray(im.convert('L')).astype(np.float32)
    # local background estimate
    bg=np.asarray(im.convert('L').filter(ImageFilter.GaussianBlur(40))).astype(np.float32)
    d=bg-g   # darkness relative to background
    t=thr or 55
    # soft threshold: ink (d>t) black, bleed-through (d<t*0.6) white
    v=np.clip((d-t*0.55)/(t*0.6),0,1)
    o=(255*(1-v)).astype(np.uint8)
    im2=Image.fromarray(o)
    if width:
        im2=im2.resize((width,int(im2.height*width/im2.width)),Image.LANCZOS)
    im2.save(out,quality=80); print(out,im2.size)
if __name__=='__main__':
    a=sys.argv[1:]
    strip(int(a[0]),*map(int,a[1:5]),a[5])
