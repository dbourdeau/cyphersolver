import json,os,sys
from PIL import Image,ImageDraw
S="C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/ginori2"
u={x['idr']:x for x in json.load(open('units.json',encoding='utf8'))}
order=json.load(open('order.json'))
stream=[]
for i in order:
    if not os.path.exists(os.path.join(S,i,'DONE')): break
    for a,s,n in u[i]['images']: stream.append((i,s,n))
final='--final' in sys.argv
os.makedirs(S+'/sheets',exist_ok=True)
W,H=250,330
k=0
while (k+1)*24<=len(stream) or (final and k*24<len(stream)):
    p=S+'/sheets/s%04d.jpg'%k
    if not os.path.exists(p):
        items=stream[k*24:(k+1)*24]
        sh=Image.new('RGB',(6*W,4*H),'white');dr=ImageDraw.Draw(sh)
        for j,(i,s,n) in enumerate(items):
            try:
                im=Image.open(os.path.join(S,i,'%03d.jpg'%s)).convert('RGB');im.thumbnail((W-4,H-24))
                sh.paste(im,((j%6)*W+2,(j//6)*H+20))
            except Exception as e: pass
            dr.text(((j%6)*W+3,(j//6)*H+3),'%s #%d %s'%(i[-6:],s,n.replace('Carta: ','')),fill='red')
        sh.save(p,quality=80)
    k+=1
print(k,len(stream))
json.dump(stream,open(S+'/stream.json','w'))
