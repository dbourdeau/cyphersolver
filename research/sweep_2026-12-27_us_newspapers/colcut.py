import sys
from PIL import Image
import numpy as np
def cut(d):
    """first column of the front page: find the first column rule (a tall dark vertical line) and cut there"""
    im=Image.open(f'img/new-york-herald-{d}.jpg').convert('L'); W,H=im.size; a=np.asarray(im)[int(H*.45):int(H*.9)]
    dark=(a<np.percentile(a,50)-60).mean(0); lo,hi=int(W*.38),int(W*.62); x=lo+int(np.argmax(np.convolve(dark,np.ones(3)/3,'same')[lo:hi]))
    c=im.crop((0,0,x+4,H)); s=560/c.width*1.0
    c=c.resize((int(c.width*s*1.35),int(c.height*s*1.35)),Image.LANCZOS); c.save(f'img/{d}_c1.png'); return x/W,dark[x],c.size
if __name__=='__main__':
    for d in sys.argv[1:]: print(d,cut(d))
