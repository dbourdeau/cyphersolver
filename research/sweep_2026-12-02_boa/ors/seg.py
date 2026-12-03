"""Segment a scroll plate into lines and sign tokens. python seg.py <plate png> <x0 y0 x1 y1> <tag>"""
import sys, json
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
png,(x0,y0,x1,y1),tag=sys.argv[1],map(int,sys.argv[2:6]),sys.argv[6]
im=Image.open(png).convert('L').crop((x0,y0,x1,y1)); A=np.array(im).astype(float)
bg=ndi.uniform_filter(A,61); B=(A<bg-30)&(A<150)
B=ndi.binary_opening(B,structure=np.ones((2,2)))
marg=int(sys.argv[7]) if len(sys.argv)>7 else 0
r=B[:,marg:].sum(1)
L=[];inl=False
for y,v in enumerate(r):
    if v>6 and not inl: s=y;inl=True
    if v<=6 and inl:
        inl=False
        if y-s>12: L.append((s,y))
out=[]
vis=im.convert('RGB'); d=ImageDraw.Draw(vis)
for li,(a,b) in enumerate(L):
    sub=B[max(0,a-4):b+4,marg:]
    lab,n=ndi.label(sub,structure=np.ones((3,3)))
    boxes=[]
    for k,o in enumerate(ndi.find_objects(lab)):
        w=o[1].stop-o[1].start; h=o[0].stop-o[0].start
        if w*h<60: continue
        boxes.append([o[1].start+marg,o[1].stop+marg,o[0].start+max(0,a-4),o[0].stop+max(0,a-4)])
    boxes.sort(key=lambda t:-t[1])   # right to left
    out.append({'line':li,'y':(a,b),'boxes':boxes})
    for bx in boxes: d.rectangle([bx[0],bx[2],bx[1],bx[3]],outline=(255,0,0))
json.dump(out,open(f'seg/{tag}.json','w'))
vis.save(f'seg/{tag}_boxes.png')
print(tag,len(L),'lines; tokens/line:',[len(l['boxes']) for l in out])
