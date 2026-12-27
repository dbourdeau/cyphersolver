"""Recurring signs among the Taiping jing doubled characters, by image correlation. python -I fuwen_repeats.py <dir> <threshold>
Writes <dir>/clusters.json and contact sheets <dir>/clus_*.png of the clusters."""
import sys,site,os,json; sys.path.append(site.getusersitepackages())
from PIL import Image,ImageFilter,ImageDraw
import numpy as np
d=sys.argv[1]; th=float(sys.argv[2]); names=json.load(open(os.path.join(d,'cells2.json')))
V=[]; size=[]
for n in names:
    im=Image.open(os.path.join(d,'cells2',n+'.png')).convert('L'); a=np.array(im)<128
    r=np.where(a.any(1))[0]; c=np.where(a.any(0))[0]
    im=im.crop((c[0],r[0],c[-1]+1,r[-1]+1)); size.append(im.size)
    b=255-np.array(im.resize((56,56),Image.LANCZOS).filter(ImageFilter.GaussianBlur(1.6)),float)
    b=b-b.mean(); V.append((b/np.linalg.norm(b)).ravel())
V=np.array(V); 
best=np.full((len(V),len(V)),-1.0)
# allow small shifts
for dx in (-2,0,2):
    for dy in (-2,0,2):
        S=np.roll(np.roll(V.reshape(-1,56,56),dx,2),dy,1).reshape(len(V),-1); best=np.maximum(best,V@S.T)
best=np.maximum(best,best.T); np.fill_diagonal(best,-1)
par=list(range(len(V)))
def f(x):
    while par[x]!=x: par[x]=par[par[x]]; x=par[x]
    return x
# average-link style: join only when mutual high
I,J=np.where(np.triu(best)>th)
for k in np.argsort(-best[I,J]):
    a,b=f(I[k]),f(J[k])
    if a==b: continue
    A=[i for i in range(len(V)) if f(i)==a]; B=[i for i in range(len(V)) if f(i)==b]
    if best[np.ix_(A,B)].mean()>th-0.04: par[b]=a
cl={}
for i in range(len(V)): cl.setdefault(f(i),[]).append(i)
C=sorted([c for c in cl.values() if len(c)>1],key=lambda c:-len(c))
print('signs',len(V),'clusters>1:',len(C),'signs in clusters',sum(map(len,C)),'sizes',[len(c) for c in C][:60])
lab=[None]*len(V)
for k,c in enumerate(C):
    for i in c: lab[i]=k
json.dump({'names':names,'lab':lab,'clusters':[[names[i] for i in c] for c in C]},open(os.path.join(d,'clusters.json'),'w'))
rows=C[:60]
for s in range(0,len(rows),15):
    sh=Image.new('L',(1500,15*92),255); dr=ImageDraw.Draw(sh)
    for r,c in enumerate(rows[s:s+15]):
        dr.text((2,r*92+30),str(s+r)+' n'+str(len(c)),fill=0)
        for q,i in enumerate(c[:16]):
            im=Image.open(os.path.join(d,'cells2',names[i]+'.png')).convert('L').resize((80,80)); sh.paste(im,(60+q*89,r*92+4))
    sh.save(os.path.join(d,'clus_%d.png'%(s//15)))
# repeated runs of clustered signs
from collections import defaultdict
for L in (2,3,4):
    g=defaultdict(list)
    for i in range(len(lab)-L+1):
        t=tuple(lab[i:i+L])
        if None not in t: g[t].append(names[i])
    print(L,[(t,v) for t,v in g.items() if len(v)>1][:20])
