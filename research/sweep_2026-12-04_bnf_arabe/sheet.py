import sys, io, urllib.request, concurrent.futures as cf
from PIL import Image
def img(ark,n,w):
    u=f'https://openapi.bnf.fr/iiif/image/v3/ark:/12148/{ark}/f{n}/full/{w},/0/default.jpg'
    for _ in range(3):
        try: return Image.open(io.BytesIO(urllib.request.urlopen(u,timeout=60).read())).convert('L')
        except Exception as e: err=e
    return None
def sheet(ark,views,w,cols,out):
    with cf.ThreadPoolExecutor(6) as ex: ims=list(ex.map(lambda n:img(ark,n,w),views))
    h=max(i.height for i in ims if i)
    rows=(len(ims)+cols-1)//cols
    S=Image.new('L',(cols*w,rows*h),255)
    from PIL import ImageDraw
    d=ImageDraw.Draw(S)
    for k,(n,i) in enumerate(zip(views,ims)):
        if i: S.paste(i,((k%cols)*w,(k//cols)*h)); d.text(((k%cols)*w+4,(k//cols)*h+4),str(n),fill=0)
    S.save(out,quality=80)
if __name__=='__main__':
    ark,a,b,w,cols,out=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]),sys.argv[6]
    sheet(ark,list(range(a,b+1)),w,cols,out)
