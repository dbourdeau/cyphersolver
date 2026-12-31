"""Share of dark pixels inside the margins of each image; prints image number and share."""
import sys,glob
from PIL import Image
import numpy as np
for p in sorted(glob.glob(sys.argv[1]+'/*.jpg')):
    im=np.asarray(Image.open(p).convert('L').resize((400,560)),dtype=float)
    c=im[50:-50,40:-40]; bg=np.median(c)
    print(p.split('/')[-1][:4], round(float((c<bg-60).mean())*100,3))
