"""s99.py : two g99 pages side by side -> sheets/p_<a>.jpg ; skips done ones"""
import os,sys,site,glob
sys.path.append(site.getusersitepackages())
from PIL import Image,ImageFile; ImageFile.LOAD_TRUNCATED_IMAGES=True
d='sheets/done99.txt'; D=set(open(d).read().split()) if os.path.exists(d) else set()
F=[f for f in sorted(glob.glob('g99/*_*.jpg'),reverse=True) if 'max' not in f and os.path.basename(f) not in D and open(f,'rb').read()[-2:]==b'\xff\xd9']
n=4
if 'all' not in sys.argv: F=F[:len(F)//n*n]
for k in range(0,len(F),n):
    try: I=[Image.open(f).convert('RGB') for f in F[k:k+n]]; I=[i.crop((0,0,i.width,int(i.height*.955))).resize((760,int(760*i.height*.955/i.width))) for i in I]
    except Exception as e: print(e); break
    h=max(i.height for i in I)+10; o=Image.new('RGB',(1540,h*((len(I)+1)//2)))
    for j,i in enumerate(I): o.paste(i,(770*(j%2),h*(j//2)))
    nm='p_'+'_'.join(os.path.basename(f)[4:-4] for f in F[k:k+n])+'.jpg'; o.save('sheets/'+nm,quality=88); print(nm)
    open(d,'a').write('\n'.join(os.path.basename(f) for f in F[k:k+n])+'\n')
