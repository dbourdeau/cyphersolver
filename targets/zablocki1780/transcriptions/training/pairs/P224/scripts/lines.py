# find text line rows in a page region by horizontal ink projection. usage: lines.py img x0 x1 y0 y1
import sys
from PIL import Image
f,x0,x1,y0,y1=sys.argv[1],*map(int,sys.argv[2:6])
im=Image.open(f).convert('L').crop((x0,y0,x1,y1))
w,h=im.size; px=im.load()
import statistics
rows=[]
for y in range(h):
    r=[px[x,y] for x in range(0,w,2)]
    med=sorted(r)[len(r)//2]
    rows.append(sum(1 for v in r if v<med-45))
# smooth
sm=[sum(rows[max(0,i-6):i+7])/13 for i in range(h)]
thr=max(sm)*0.25
segs=[];on=False
for i,v in enumerate(sm):
    if v>thr and not on: on=True;s=i
    if v<=thr and on: on=False;segs.append((s+y0,i+y0))
print(len(segs),segs)
# column extent
cols=[]
for x in range(w):
    c=[px[x,y] for y in range(0,h,3)]
    med=sorted(c)[len(c)//2]
    cols.append(sum(1 for v in c if v<med-45))
xs=[i for i,v in enumerate(cols) if v>2]
print('x',xs[0]+x0,xs[-1]+x0)
