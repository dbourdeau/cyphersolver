import json,os,sys
from PIL import Image,ImageDraw
import numpy as np
S="C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/ginori2"
u={x['idr']:x for x in json.load(open('units.json',encoding='utf8'))}
order=json.load(open('order.json'))
a,b,tag=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]
thr=float(sys.argv[4]) if len(sys.argv)>4 else 0.0
W,H=250,330
items=[]
for i in order[a:b]:
    for _,s,n in u[i]['images']:
        p=os.path.join(S,i,'%03d.jpg'%s)
        if not os.path.exists(p): continue
        try:
            im=Image.open(p).convert('L');im.thumbnail((300,400));ar=np.asarray(im,dtype=float)
            h,w=ar.shape;ar=ar[int(h*.05):int(h*.95),int(w*.05):int(w*.95)]
            ink=float((ar<np.median(ar)-45).mean())
        except Exception: ink=1
        if ink>thr: items.append((i,s,n))
os.makedirs(S+'/sheets4',exist_ok=True)
k=0
while k*24<len(items):
    sh=Image.new('RGB',(6*W,4*H),'white');dr=ImageDraw.Draw(sh)
    for j,(i,s,n) in enumerate(items[k*24:(k+1)*24]):
        try:
            im=Image.open(os.path.join(S,i,'%03d.jpg'%s)).convert('RGB');im.thumbnail((W-4,H-24))
            sh.paste(im,((j%6)*W+2,(j//6)*H+20))
        except Exception: pass
        dr.text(((j%6)*W+3,(j//6)*H+3),'%s #%d %s'%(i[-6:],s,n.replace('Carta: ','')),fill='red')
    sh.save(S+'/sheets4/%s%02d.jpg'%(tag,k),quality=80);k+=1
print(k,len(items))
