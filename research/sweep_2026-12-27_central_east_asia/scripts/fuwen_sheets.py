"""Number the real signs in reading order (frame scraps and thin columns of ordinary text dropped by width) and lay them out for transcription.
python -I fuwen_sheets.py <dir> -> <dir>/signs.json, <dir>/sheet_NN.png (12 x 10 signs, numbered)"""
import sys,site,os,json; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
import numpy as np
d=sys.argv[1]; names=json.load(open(os.path.join(d,'cells2.json'))); keep=[]; drop=[]
for n in names:
    im=Image.open(os.path.join(d,'cells2',n+'.png')).convert('L'); a=np.array(im)<128
    w=a.any(0).nonzero()[0]; h=a.any(1).nonzero()[0]; w=w[-1]-w[0]+1; h=h[-1]-h[0]+1
    plain=n[:7] in ('524b_01','529a_01','529b_01','533b_01','537c_01','533a_08')
    (keep if 60<=w<=205 and h>=45 and a.mean()<0.6 and not plain else drop).append(n)
print('kept',len(keep),'dropped',len(drop),drop)
json.dump(keep,open(os.path.join(d,'signs.json'),'w'))
for s in range(0,len(keep),120):
    sh=Image.new('L',(12*122,10*124),255); dr=ImageDraw.Draw(sh)
    for k,n in enumerate(keep[s:s+120]):
        im=Image.open(os.path.join(d,'cells2',n+'.png')).convert('L'); r,c=divmod(k,12)
        f=min(108/im.width,106/im.height); im=im.resize((int(im.width*f),int(im.height*f)),Image.LANCZOS)
        sh.paste(im,(c*122+12,r*124+16)); dr.text((c*122+2,r*124+2),str(s+k),fill=0)
    sh.save(os.path.join(d,'sheet_%02d.png'%(s//120)))
