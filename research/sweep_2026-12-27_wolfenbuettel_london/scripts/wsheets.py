# wsheets.py <whole-folder> <prefix> : contact sheets 6x2 of a whole book, only pages not yet put on a sheet
import sys,os,site,glob,re; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
d0,pre=sys.argv[1:3]; S=f'seen_{pre}.txt'; seen=set(open(S).read().split('\n')) if os.path.exists(S) else set()
F=[f.replace('\\','/') for f in sorted(glob.glob(f'whole/{d0}/*.jpg'))]; F=[f for f in F if f not in seen]
k=len(glob.glob(f'sheets/{pre}_*.jpg')); W=330
for a in range(0,len(F)-len(F)%12 if '-a' not in sys.argv else len(F),12):
    s=Image.new('RGB',(W*6,1100),'white'); d=ImageDraw.Draw(s)
    for j,f in enumerate(F[a:a+12]):
        i=Image.open(f).convert('RGB'); i=i.resize((W,min(536,int(i.height*W/i.width)))); s.paste(i,(j%6*W,j//6*550+14)); d.text((j%6*W+3,j//6*550+1),os.path.basename(f),fill='red'); seen.add(f)
    s.save(f'sheets/{pre}_{k:03d}.jpg',quality=84); k+=1
open(S,'w').write('\n'.join(sorted(seen))); print('sheets',k)
