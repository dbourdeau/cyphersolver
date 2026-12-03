import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,numpy as np,cv2
import seg2
from faces import L
B=json.load(open('boxes.json'))
LEFTPAGES={'v125a','v129a','v157a','v161a','v169a','v177a'}
os.makedirs('work/masks',exist_ok=True)
todo=[]
for l in L:
    if l.get('board'): continue
    for k in ('front','back'): todo.append(l[k])
todo.sort(key=lambda f:f['canvas'])
only=set(sys.argv[1:])
meta={}
if os.path.exists('work/masks/meta.json'): meta=json.load(open('work/masks/meta.json'))
for f in todo:
    fid=f['id']
    if only and fid not in only: continue
    b=B[fid]; c=f['canvas']; box=b['box']
    import re
    gut='R' if (re.search(r'\d+v',f['label']) or 'verso' in f['label']) else 'L'
    sm=seg2.load_small(c)
    lim=None
    if f.get('xr'):
        lim=[box[0],box[2]]
        if fid in LEFTPAGES: lim=[0,box[2]]
    # yr crops: keep inflated rows inside canvas
    m=seg2.grab(sm,box,lim,gut)
    m=seg2.clean(m); m=seg2.fill_holes(m,sm)
    # gutter edge: straight, at the median extreme of the central rows
    ys=np.nonzero(m.any(axis=1))[0]; ya,yb=ys.min(),ys.max(); r0,r1=ya+int(.25*(yb-ya)),yb-int(.25*(yb-ya))
    ext=[]
    for y in range(r0,r1):
        xs=np.nonzero(m[y])[0]
        if len(xs): ext.append(xs.min() if gut=='L' else xs.max())
    xg=int(np.median(ext))
    if gut=='L': m[:,:xg]=0
    else: m[:,xg+1:]=0
    np.savez_compressed(f'work/masks/{fid}.npz',m=m)
    meta[fid]=dict(canvas=c,gutter=gut,xg=xg,S=seg2.S,shape=list(m.shape))
    print(fid,gut,xg,int(m.sum()),flush=True)
json.dump(meta,open('work/masks/meta.json','w'))
