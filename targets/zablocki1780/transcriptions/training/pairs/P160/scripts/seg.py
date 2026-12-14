# segment each line into groups by column gaps; make contact sheets of selected groups
import sys,re,json
from PIL import Image, ImageDraw
import numpy as np
P='<workdir>/zablocki_pairs/P160/'
pages={'173R':('img/c173.jpg',2165,3345,[707,789,874,962,1049,1139,1229,1324,1416,1506,1600,1695,1793,1887,1979,2074,2175,2273]),
 '174L':('img/c174.jpg',530,1810,[584,676,763,856,946,1037,1126,1220,1311,1410,1505,1598,1690,1783,1877,1971,2065,2162,2257,2348]),
 '174R':('img/c174.jpg',1990,3310,[580,670,760,849,944,1034,1125,1215,1308,1398,1492,1587,1686,1779,1871,1966,2059,2146,2233,2319])}
def segs(pg,li):
    f,x0,x1,rows=pages[pg]; yc=rows[li-1]
    im=Image.open(P+f).convert('L'); a=np.asarray(im.crop((x0,yc-30,x1,yc+30))).astype(float)
    bg=np.median(a); col=(a<bg-45).sum(axis=0)
    ink=col>0; out=[];st=None;gap=0
    for i,v in enumerate(ink):
        if v:
            if st is None: st=i
            gap=0;last=i
        else:
            if st is not None:
                gap+=1
                if gap>=GAP: out.append((st+x0,last+x0));st=None
    if st is not None: out.append((st+x0,last+x0))
    out=[s for s in out if s[1]-s[0]>12]
    return out,yc
GAP=int(sys.argv[1]) if len(sys.argv)>1 else 18
if __name__=='__main__':
    res={}
    for l in open(P+'raw_pass1.txt'):
        p=l.split(); pg,li=p[0][:4],int(p[0][4:])
        if li>len(pages[pg][3]): continue
        s,yc=segs(pg,li)
        flag='' if len(s)==len(p)-1 else '  <<<< MISMATCH'
        print(p[0],len(p)-1,len(s),flag)
        res[p[0]]=(s,yc)
    json.dump(res,open(P+'segs.json','w'))
