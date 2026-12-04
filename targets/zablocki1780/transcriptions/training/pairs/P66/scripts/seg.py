import sys,json,re
from PIL import Image
import numpy as np
PAGES={'5R':('c14_5.jpg',2060,3400,[681+round(i*91.5) for i in range(20)]),
 '6L':('c14_6.jpg',470,1800,[562,650,734,822,911,1003,1085,1170,1257,1348,1440,1529,1618,1713,1803,1902,2001,2095,2194,2278,2378,2465]),
 '6R':('c14_6.jpg',1850,3340,[544,622,708,792,871,954,1040,1129,1215,1296,1383,1467,1550,1637,1725,1815,1901,1992,2079,2170,2257,2339,2425,2500]),
 '7L':('c14_7.jpg',460,1800,[526,600,677,754,823,895,965,1039,1113,1185,1258,1332,1399,1470,1542,1616,1694,1773,1854,1935,2017,2098,2183])}
def segline(a,gap):
    ink=(a<110).sum(axis=0)
    cols=ink>0
    segs=[];i=0;n=len(cols)
    while i<n:
        if cols[i]:
            j=i;last=i
            while j<n and (cols[j] or j-last<gap):
                if cols[j]: last=j
                j+=1
            segs.append((i,last)); i=j
        else: i+=1
    return [s for s in segs if s[1]-s[0]>12]
if __name__=='__main__':
    D='<workdir>/zablocki_pairs/P66/img/'
    exp={}
    for l in open(sys.argv[1]):
        t=l.split(); exp[t[0]]=t[1:]
    out={}
    for pg,(f,x0,x1,ys) in PAGES.items():
        im=np.asarray(Image.open(D+f).convert('L'),dtype=float)
        for i,y in enumerate(ys):
            lab='%s%02d'%(pg,i+1)
            band=im[y-22:y+18,x0:x1]
            best=None
            for gap in (30,26,22,34,38,18):
                s=segline(band,gap)
                if lab in exp and len(s)==len(exp[lab]): best=s;break
            n=len(exp.get(lab,[]))
            if best is None:
                print(lab,'MISMATCH expect',n,'got',[len(segline(band,g)) for g in (30,26,22,34,38,18)])
            else: out[lab]=[(x0+a,x0+b,y) for a,b in best]
    json.dump(out,open(sys.argv[2],'w')); print(len(out),'lines segmented')
