"""Optional glyph comparison. Supply the original Colmex PDF. Requires pdftoppm, Pillow, numpy."""
from hashlib import sha256
from pathlib import Path
from io import BytesIO
import subprocess
import sys

from PIL import Image, ImageFilter
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

pdf=Path(sys.argv[1])
if sha256(pdf.read_bytes()).hexdigest()!="bc4eb9f4c33ca83ca1748f20d30073044c0494c15aeb75188c0881f1d1a540aa":
    sys.exit("Use the cited Colmex PDF. These coordinates are specific to that scan.")
data=subprocess.check_output(["pdftoppm","-r","720","-f","1","-l","1","-singlefile",str(pdf)])
img=Image.open(BytesIO(data)).crop((1020,1610,5750,3420))
lines=Path(__file__).with_name("transcription.txt").read_text().splitlines()
cells={}
for i,line in enumerate(lines):
    for j,c in enumerate(line):
        if c.isalpha():
            cells[f"{i+1}.{j+1}"]=(c,round(1178+j*73.67)-1020,round(1814+i*246.85-j*.09)-1610)
ids=list(cells)
focus=sys.argv[2:] or "1.25 1.26 2.1 2.4 2.29 2.35 2.36 2.37 2.46 3.1 3.2 3.4 3.33 3.48 4.46 4.52 6.21 6.41 7.30".split()
for band in "RGB":
    # Local background subtraction, with displacement to accommodate the typewriter baseline.
    small=img.getchannel(band).filter(ImageFilter.GaussianBlur(2.5))
    signal=np.asarray(small.filter(ImageFilter.GaussianBlur(19)),dtype="float32")-np.asarray(small,dtype="float32")
    patches=np.array([signal[y-50:y+50,x-37:x+37] for c,x,y in cells.values()])
    views=sliding_window_view(np.clip(patches,-12,48),(80,64),axis=(1,2))[:,::2,::2,::4,::4]
    v=views-views.mean(axis=(-1,-2),keepdims=True)
    v=(v/np.linalg.norm(v,axis=(-1,-2),keepdims=True)).reshape(len(cells),-1,320)
    corr=(v@v[:,32].T).max(axis=1)
    np.fill_diagonal(corr,-1)
    print(band,"nearest other impressions (correlation, not confidence)")
    for label in focus:
        row=corr[ids.index(label)]
        print(label, cells[label][0], *(f"{ids[i]} {cells[ids[i]][0]} {row[i]:.2f}" for i in np.argsort(-row)[:3]))
