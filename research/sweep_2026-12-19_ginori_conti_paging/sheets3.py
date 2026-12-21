import json,os,sys
from PIL import Image,ImageDraw
import numpy as np
S="C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/ginori2"
u={x['idr']:x for x in json.load(open('units.json',encoding='utf8'))}
order=json.load(open('order.json'))
START=336
stream=[]
for i in order:
    if not os.path.exists(os.path.join(S,i,'DONE')): break
    for a,s,n in u[i]['images']: stream.append((i,s,n))
idx=[k for k,(i,sq,n) in enumerate(stream) if i=='BNCF0003828483' and sq==114][0]
stream=stream[idx+1:]
cache=S+'/ink.json'
ink=json.load(open(cache)) if os.path.exists(cache) else {}
W,H=250,330
keep=[];blank=[]
for i,s,n in stream:
    k='%s_%d'%(i,s)
    p=os.path.join(S,i,'%03d.jpg'%s)
    if k not in ink:
        try:
            im=Image.open(p).convert('L');im.thumbnail((300,400));a=np.asarray(im,dtype=float)
            h,w=a.shape;a=a[int(h*.05):int(h*.95),int(w*.05):int(w*.95)]
            ink[k]=float((a<np.median(a)-45).mean())
        except Exception: ink[k]=1
    (keep if ink[k]>0.010 else blank).append((i,s,n))
json.dump(ink,open(cache,'w'))
final='--final' in sys.argv
os.makedirs(S+'/sheets3',exist_ok=True)
k=0
while (k+1)*24<=len(keep) or (final and k*24<len(keep)):
    p=S+'/sheets3/u%04d.jpg'%k
    if not os.path.exists(p):
        items=keep[k*24:(k+1)*24]
        sh=Image.new('RGB',(6*W,4*H),'white');dr=ImageDraw.Draw(sh)
        for j,(i,s,n) in enumerate(items):
            try:
                im=Image.open(os.path.join(S,i,'%03d.jpg'%s)).convert('RGB');im.thumbnail((W-4,H-24))
                sh.paste(im,((j%6)*W+2,(j//6)*H+20))
            except Exception: pass
            dr.text(((j%6)*W+3,(j//6)*H+3),'%s #%d %s'%(i[-6:],s,n.replace('Carta: ','')),fill='red')
        sh.save(p,quality=80)
    k+=1
print('sheets',k,'kept',len(keep),'blank',len(blank),'stream',len(stream))
