from PIL import Image,ImageFilter
import numpy as np
def trim(im,f=0.70):
    g=im.convert('L').filter(ImageFilter.GaussianBlur(6)); a=np.asarray(g).astype(float)
    m=a>f*np.percentile(a,92)
    r=m.mean(1)>0.4; c=m.mean(0)>0.4
    if r.sum()<0.3*im.height or c.sum()<0.3*im.width: return im
    ys=np.where(r)[0]; xs=np.where(c)[0]
    return im.crop((max(0,xs[0]-8),max(0,ys[0]-8),xs[-1]+9,ys[-1]+9))
def ink(im):
    g=im.convert('L').resize((400,int(400*im.height/im.width))); a=np.asarray(g).astype(float)
    b=np.asarray(g.filter(ImageFilter.GaussianBlur(9))).astype(float)
    ok=b>0.72*np.percentile(b,90)
    d=((b-a)>20)&ok
    return float(d[25:-25,25:-25].mean())
def split(p):
    im=Image.open(p).convert('RGB')
    if im.width>im.height*1.1:
        t=trim(im,0.55); m=t.width//2
        if t.width>t.height*1.05: return [('L',trim(t.crop((0,0,m,t.height)))),('R',trim(t.crop((m,0,t.width,t.height))))]
        return [('',trim(t))]
    return [('',trim(im))]
