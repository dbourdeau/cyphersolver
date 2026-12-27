"""Contact sheets, four pages each, from im/. Remembers what is done in sheets/done.txt. Usage: python sheets.py [min_pages]"""
import os,sys,site
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageDraw
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..'))
D='sheets/done.txt'; done=set(open(D).read().split()) if os.path.exists(D) else set()
import time
F=[f for f in sorted(os.listdir('im')) if f not in done and time.time()-os.path.getmtime('im/'+f)>3 and os.path.getsize('im/'+f)>5000]
n=len([x for x in os.listdir('sheets') if x.endswith('.jpg')])
partial='all' in sys.argv
while len(F)>=4 or (partial and F):
    g,F=F[:4],F[4:]; ims=[]
    for f in g:
        try: i=Image.open('im/'+f).convert('RGB')
        except Exception as e: print('bad',f,e); continue
        w=750; i=i.resize((w,int(i.height*w/i.width)),Image.LANCZOS); ims.append((f,i))
    H=max(i.height for _,i in ims)+22; S=Image.new('RGB',(1510,H*((len(ims)+1)//2)),'white'); d=ImageDraw.Draw(S)
    for k,(f,i) in enumerate(ims):
        x,y=(k%2)*760,(k//2)*H; d.text((x+4,y+4),f,fill='black'); S.paste(i,(x,y+20))
    S.save(f'sheets/s{n:03d}.jpg',quality=88); print(n,S.size,g); n+=1
    open(D,'a').write('\n'.join(g)+'\n')
