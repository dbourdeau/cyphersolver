import sys, glob
from PIL import Image, ImageOps, ImageEnhance
SRC='C:/Users/dbour/cypher/research/newberry_visit_2026-12-02/3_ayer_ms_1425'
def crop(num, x0,y0,x1,y1, out=None, width=2000, rot=0):
    f=glob.glob(f'{SRC}/{num:03d}_*.jpg')[0]
    im=ImageOps.exif_transpose(Image.open(f))
    if rot: im=im.rotate(rot, expand=True)
    c=im.crop((x0,y0,x1,y1))
    if width and c.width!=width:
        c=c.resize((width,int(c.height*width/c.width)),Image.LANCZOS)
    c=ImageEnhance.Contrast(c).enhance(1.25)
    out=out or f'c{num:03d}_{y0}.jpg'
    c.save(out,quality=88); print(out,c.size)
if __name__=='__main__':
    a=sys.argv[1:]
    num=int(a[0]); x0,y0,x1,y1=map(int,a[1:5])
    crop(num,x0,y0,x1,y1, a[5] if len(a)>5 else None)
