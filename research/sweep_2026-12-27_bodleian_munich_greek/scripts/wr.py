# written-page test on the page itself: crop away colour chart and black cloth, then share of 24-px tiles with strong edges
import site,sys; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageOps,ImageStat,ImageFilter
def page(i):
    g=ImageOps.grayscale(i); q=g.resize((100,140)); px=q.load()
    col=[sum(px[x,y]>75 for y in range(20,120))>60 for x in range(100)]; best=(0,0);st=None
    for x in range(101):
        on=x<100 and col[x]
        if on and st is None: st=x
        if not on and st is not None:
            if x-st>best[1]-best[0]: best=(st,x)
            st=None
    if best[1]-best[0]>35:
        w,h=i.size; i=i.crop((int(best[0]*w/100),0,int(best[1]*w/100),h))
    return i
def score(f):
    i=page(Image.open(f).convert('RGB')); w,h=i.size; c=i.crop((w//8,h//10,w*7//8,h*9//10))
    sat=ImageStat.Stat(c.convert('HSV')).mean[1]; g=ImageOps.grayscale(c); g=g.resize((420,int(420*g.height/g.width))); e=g.filter(ImageFilter.FIND_EDGES); n=k=0
    for y in range(0,e.height-24,24):
        for x in range(0,e.width-24,24):
            n+=1; k+=ImageStat.Stat(e.crop((x,y,x+24,y+24))).mean[0]>15
    return k/max(n,1),sat
if __name__=='__main__':
    for f in sys.argv[1:]: s,t=score(f); print(round(s,2),round(t),f[-60:])
