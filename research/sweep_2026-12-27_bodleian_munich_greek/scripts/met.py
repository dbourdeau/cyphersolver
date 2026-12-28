import sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageFilter,ImageStat
def met(f):
    i=Image.open(f).convert('L'); w,h=i.size; i=i.resize((470,h*470//w)); w,h=i.size
    # strips of the inner page: share of rows/tiles with strong edges
    c=i.crop((int(w*.12),int(h*.08),int(w*.88),int(h*.92))).filter(ImageFilter.FIND_EDGES)
    n=0;t=0
    for y in range(0,c.height-24,24):
        for x in range(0,c.width-24,24):
            s=ImageStat.Stat(c.crop((x,y,x+24,y+24))).mean[0]; t+=1; n+=s>18
    return n/t
if __name__=='__main__':
    for f in sys.argv[1:]: print(f[-40:],round(met(f),2))
