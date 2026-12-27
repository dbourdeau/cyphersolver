import numpy as np,glob,re,os
from PIL import Image
log={l.split()[0]:int(l.split('face ')[1].split()[0]) for l in open('ttface.log') if 'face ' in l and 'None' not in l.split('face ')[1][:5]}
log.update({'d30d67':2,'cde77c':2,'17bc82':1,'62d3e8':1,'e62ae2':1,'06b8fb':1,'273417':1})
files=[(k,n) for k,n in log.items()]+[('m29',2),('m30',2),('m31',2),('m38',2)]
bad=[]
for k,n in sorted(set(files)):
    p=f'tt/{k}_{n}.jpg'
    if not os.path.exists(p): print('missing',p);continue
    im=Image.open(p).convert('L');im.draft('L',(1200,1200));h=round(400*im.height/im.width);a=np.asarray(im.resize((400,h)))
    m=a>70;c=m.mean(0)>.45;r=m.mean(1)>.3
    L=0;run=None;best=(0,400)
    for x in range(401):
        v=x<400 and c[x]
        if v and run is None: run=x
        if not v and run is not None:
            if x-run>L:L=x-run;best=(run,x)
            run=None
    ys=np.where(r)[0];y0,y1=(ys[0],ys[-1]+1) if len(ys) else (0,h)
    if L<150: best=(0,400)
    # looser parchment box: brighter than the dark background
    bg=np.percentile(a,2);t=max(28,bg+18);mm=a>t;cc=np.where(mm.mean(0)>.12)[0];rr=np.where(mm.mean(1)>.12)[0]
    l=max(0,best[0]-6-cc[0]);rt=max(0,cc[-1]-best[1]-6);tp=max(0,y0-4-rr[0]);bt=max(0,rr[-1]-y1-4)
    if max(l,rt)>12 or max(tp,bt)>.03*h: bad.append((k,n));print(k,n,'lost L/R/T/B % ',*(round(100*v/d) for v,d in((l,400),(rt,400),(tp,h),(bt,h))))
print(len(files),'checked;',len(bad),'cut:',' '.join(f'{k}:{n}' for k,n in bad))
