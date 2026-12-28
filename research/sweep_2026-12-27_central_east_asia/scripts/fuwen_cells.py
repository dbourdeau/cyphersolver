"""Taiping jing doubled characters: cut each register image (1500 px wide) into signs on the printed grid (up to 10 columns of 6), number them in reading order,
and look for signs that recur. python -I fuwen_cells.py <dir>  (needs <dir>/reg/<page><a|b|c>.png) -> <dir>/cells2/*.png, <dir>/cells2.json"""
import sys,site,os,json; sys.path.append(site.getusersitepackages())
from PIL import Image
import numpy as np
d=sys.argv[1]; o=os.path.join(d,'cells2'); os.makedirs(o,exist_ok=True)
for f in os.listdir(o): os.remove(os.path.join(o,f))
def runs(v,gap,minlen):
    out=[]; s=None; last=None
    for i,x in enumerate(v):
        if x:
            if s is None: s=i
            last=i
        elif s is not None and i-last>gap:
            if last-s+1>=minlen: out.append((s,last+1))
            s=None
    if s is not None and last-s+1>=minlen: out.append((s,last+1))
    return out
cells=[]; per={}
for p in range(524,542):
    for g in 'abc':
        if (p,g)==(524,'a'): continue
        im=Image.open(os.path.join(d,'reg','%d%s.png'%(p,g))).convert('L'); A=np.array(im)<110; H,W=A.shape
        # wipe frame and register rules: rows or columns mostly dark, and the outer margin
        for y in range(H):
            if A[y].sum()>0.35*W: A[max(0,y-3):y+4]=False
        for x in range(W):
            if A[:,x].sum()>0.6*H: A[:,max(0,x-3):x+4]=False
        A[:,:22]=False; A[:,-22:]=False
        cs=[c for c in runs(A[14:H-12].sum(0)>1,12,62)]
        cnt=[]
        for ci,(x0,x1) in enumerate(reversed(cs)):
            sub=A[:,x0:x1]; prof=sub.sum(1)>1
            rs=runs(prof,3,5)
            # merge pieces into signs: a sign is about 80-105 px high, pitch about 115
            signs=[]
            for (a,b) in rs:
                if signs and b-signs[-1][0]<=112: signs[-1][1]=b
                else: signs.append([a,b])
            fin=[]
            for a,b in signs:
                if b-a>170:
                    k=round((b-a)/115); 
                    for j in range(k): fin.append((int(a+j*(b-a)/k),int(a+(j+1)*(b-a)/k)))
                elif b-a>=45 or sub[a:b].sum()>350: fin.append((a,b))
            cnt.append(len(fin))
            for ri,(a,b) in enumerate(fin):
                name='%d%s_%02d_%d'%(p,g,ci+1,ri+1)
                im.crop((max(0,x0-3),max(0,a-3),x1+3,b+3)).save(os.path.join(o,name+'.png')); cells.append(name)
        per['%d%s'%(p,g)]=cnt
        print(p,g,sum(cnt),cnt)
json.dump(cells,open(os.path.join(d,'cells2.json'),'w')); print('signs',len(cells))
