# usage: python3 -I rows.py image x0 x1 y0 y1  -> prints candidate text-row centres (dark-ink bands)
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('L')
x0,x1,y0,y1=map(int,sys.argv[2:6])
crop=im.crop((x0,y0,x1,y1)); W,H=crop.size
px=crop.load()
prof=[]
for y in range(H):
    s=0
    for x in range(0,W,2):
        if px[x,y]<110: s+=1
    prof.append(s)
# smooth
k=9; sm=[sum(prof[max(0,i-k):i+k+1])/(2*k+1) for i in range(H)]
thr=max(sm)*0.25
rows=[];inrow=False
for y,v in enumerate(sm):
    if v>thr and not inrow: start=y; inrow=True
    if v<=thr and inrow:
        inrow=False; seg=sm[start:y]; rows.append((start+y0,y+y0,round(max(seg),1)))
for r in rows: print(*r)
