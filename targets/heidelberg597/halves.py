"""Cut each page image into two 3x halves (crops/<fol>_a.png, _b.png). Usage: python halves.py 57r 57v ..."""
import sys, glob
from PIL import Image
S=3
for fol in sys.argv[1:]:
    f=glob.glob(f'img/*_f{fol}.jpeg')[0]; im=Image.open(f).convert('RGB'); w,h=im.size
    # recto shows the page on the right, verso on the left
    x0,x1=(60,w-20) if fol.endswith('r') else (20,w-60)
    for n,(a,b) in dict(a=(0,.52),b=(.48,1)).items():
        c=im.crop((x0,int(h*a),x1,int(h*b))); c.resize((c.width*S,c.height*S),Image.LANCZOS).save(f'crops/{fol}_{n}.png')
