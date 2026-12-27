# parch.py seenfile file... : print the images not in seenfile that look like brown parchment, not white paper (centre colour)
import site,sys; sys.path.append(site.getusersitepackages())
from PIL import Image
S=set(l.strip() for l in open(sys.argv[1])) if __import__('os').path.exists(sys.argv[1]) else set()
for f in sys.argv[2:]:
    if f in S: continue
    im=Image.open(f).convert('RGB'); w,h=im.size
    r,g,b=im.crop((int(w*.15),int(h*.2),int(w*.6),int(h*.8))).resize((1,1)).getpixel((0,0))
    print(f,r,g,b,'PARCH' if (g<165 and r-b>=33 and b<115) else 'paper')
