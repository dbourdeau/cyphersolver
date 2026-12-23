import pymupdf,sys,os
P='C:/Users/dbour/AppData/Local/Temp/claude/s/588975942831/scratchpad/wbh2/I_301_8_660_%d.pdf'
docs={}
def render(part,pg,h=1800,out=None,split=False):
    d=docs.setdefault(part,pymupdf.open(P%part)); p=d[pg-1]
    z=h/p.rect.height; pix=p.get_pixmap(matrix=pymupdf.Matrix(z,z),colorspace=pymupdf.csGRAY)
    out=out or f'img/p{part}_{pg:03d}.png'; pix.save(out)
    if split:
        r=p.rect
        for k,(a,b) in enumerate([(0,.55),(.45,1)]):
            cl=pymupdf.Rect(r.x0,r.y0+a*r.height,r.x1,r.y0+b*r.height)
            z2=1800/cl.height*0.75
            pix=p.get_pixmap(matrix=pymupdf.Matrix(z2*1.2,z2*1.2),clip=cl,colorspace=pymupdf.csGRAY)
            pix.save(out.replace('.png',f'_{"ab"[k]}.png'))
    return out
if __name__=='__main__':
    for a in sys.argv[1:]:
        pt,pg=map(int,a.split('/')); print(render(pt,pg,split=True))
