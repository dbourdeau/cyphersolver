import sys,os
from PIL import Image,ImageDraw
S="C:/Users/dbour/AppData/Local/Temp/claude/s/760802111673/scratchpad/ginori2"
idr=sys.argv[1];out=sys.argv[2];seqs=[int(x) for x in sys.argv[3:]]
W,H=520,700
sh=Image.new('RGB',(3*W,((len(seqs)+2)//3)*H),'white');dr=ImageDraw.Draw(sh)
for j,s in enumerate(seqs):
    im=Image.open('%s/%s/%03d.jpg'%(S,idr,s)).convert('RGB');im.thumbnail((W-4,H-20))
    sh.paste(im,((j%3)*W+2,(j//3)*H+16));dr.text(((j%3)*W+3,(j//3)*H+2),'#%d'%s,fill='red')
os.makedirs(S+'/big',exist_ok=True);sh.save(S+'/big/'+out+'.jpg',quality=85)
