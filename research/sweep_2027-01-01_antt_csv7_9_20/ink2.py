"""Ink share in the page's inner area (skips the scanner's header bar and black bed). Prints image number and share."""
import sys,glob
from PIL import Image
import numpy as np
for p in sorted(glob.glob(sys.argv[1]+'/*.jpg')):
    im=np.asarray(Image.open(p).convert('L').resize((400,560)),dtype=float)
    c=im[130:-60,50:-50]; bright=c[c>140]
    if bright.size<1000: print(p.split('/')[-1][:4],99); continue
    bg=np.median(bright); cc=c[c>60]  # ignore black bed
    print(p.split('/')[-1][:4], round(float(((cc<bg-70)).mean())*100,3))
