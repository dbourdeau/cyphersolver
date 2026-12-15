import sys
from PIL import Image, ImageDraw
P='<workdir>/zablocki_pairs/P160/'
# usage: mont.py out scale cols  label:img:x0:x1:yc ...
out=sys.argv[1]; sc=float(sys.argv[2]); cols=int(sys.argv[3])
tiles=[]
for a in sys.argv[4:]:
    lab,img,x0,x1,yc=a.split(':'); x0,x1,yc=int(x0),int(x1),int(yc)
    c=Image.open(P+'img/'+img+'.jpg').crop((x0,yc-42,x1,yc+48))
    c=c.resize((int(c.width*sc),int(c.height*sc)),Image.LANCZOS)
    t=Image.new('RGB',(c.width,c.height+26),'white'); t.paste(c,(0,26)); ImageDraw.Draw(t).text((4,4),lab,fill='black'); tiles.append(t)
W=max(t.width for t in tiles); H=max(t.height for t in tiles)
rows=(len(tiles)+cols-1)//cols
m=Image.new('RGB',(cols*(W+8),rows*(H+8)),'white')
for i,t in enumerate(tiles): m.paste(t,((i%cols)*(W+8),(i//cols)*(H+8)))
m.save(P+'z/'+out,quality=92); print(m.size)
