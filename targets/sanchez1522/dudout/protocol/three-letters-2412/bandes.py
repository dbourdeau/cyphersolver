"""bandes.py [LETTRE...] : bandes de 3 lignes numérotées, agrandies 1,6 fois ; + vue de contrôle des lignes détectées."""
import sys,os,glob
from PIL import Image,ImageDraw,ImageFont
import numpy as np
W='sanchez-3/'
# page:(image,x0,x1,y premiere ligne,y derniere ligne,nb lignes physiques)
P={'R9638':{'107r':(3,1800,3240,312,2048,29),'107v':(4,420,1750,328,2064,28),'108r':(4,1800,3240,328,1788,24)},
'R9643':{'189r':(1,1830,3280,272,2048,29),'189v':(2,450,1800,272,2020,28),'190r':(2,1840,3300,288,2072,29),'190v':(3,430,1800,292,2076,30),'191r':(3,1760,3240,340,1624,20)},
'R9655':{'303r':(1,1740,3260,388,1680,19)}}
F=ImageFont.load_default(34); FS=ImageFont.load_default(26)
for r in (sys.argv[1:] or P):
    tiles=[]
    for pg,(i,x0,x1,y0,y1,n) in P[r].items():
        im=Image.open(glob.glob(W+'img/IMG_%s_*_P%d.jpg'%(r,i))[0]).convert('L'); full=np.asarray(im).astype(float); m=70
        a=full[y0-m:y1+m,x0:x1]
        # encre fine : écart au fond local
        bg=np.asarray(im.resize((im.width//16,im.height//16),Image.BOX).resize(im.size,Image.BILINEAR)).astype(float)[y0-m:y1+m,x0:x1]
        d=((bg-a)>45).astype(float); best=None
        for sl in np.linspace(-0.04,0.04,41):
            pr=np.zeros(d.shape[0])
            for k in range(0,d.shape[1],40): pr+=np.roll(d[:,k:k+40].sum(1),int(round(-sl*k)))
            pr=np.convolve(pr,np.ones(9)/9,'same'); s=pr.var()
            if best is None or s>best[0]: best=(s,sl,pr)
        _,sl,pr=best; pr=np.convolve(pr,np.ones(21)/21,'same'); pitch=(y1-y0)/max(1,n-1); L=len(pr)
        # programmation dynamique : n lignes, pas proche de pitch
        q=pr/pr.max(); D=np.full((n,L),-1e9); B=np.zeros((n,L),int); t0=max(0,m-45); D[0,t0:m+55]=q[t0:m+55]
        lo,hi=int(pitch*0.72),int(pitch*1.35)
        for k in range(1,n):
            for y in range(lo,L):
                a0,b0=max(0,y-hi),y-lo+1; g=y-np.arange(a0,b0); v=D[k-1,a0:b0]-0.6*((g-pitch)/pitch)**2*4; j=int(v.argmax()); D[k,y]=v[j]+q[y]; B[k,y]=a0+j
        y=int(D[n-1].argmax()); pk=[y]
        for k in range(n-1,0,-1): y=B[k,y]; pk.append(int(y))
        pk=pk[::-1]; print(r,pg,'pente %.3f'%sl,n,'pas %.0f'%pitch,np.diff(pk).tolist())
        A=im.transform(im.size,Image.AFFINE,(1,0,0,sl,1,-sl*x0),Image.BICUBIC); o=W+'bandes2/%s/%s'%(r,pg); os.makedirs(o,exist_ok=True); H=int(pitch)
        v=A.crop((x0-90,y0-m,x1,y1+m+30)).convert('RGB'); dr=ImageDraw.Draw(v)
        for k,y in enumerate(pk): dr.line((0,y,90,y),fill=(255,0,0),width=3); dr.text((0,y-28),'%02d'%(k+1),fill=(0,0,255),font=F)
        tiles.append((pg,v.resize((v.width//2,v.height//2))))
        for b in range(0,n,3):
            l=pk[b:b+3]; t=y0-m+l[0]-H; u=y0-m+l[-1]+H; c=A.crop((x0,t,x1,u)); z=1.6; c=c.resize((int(c.width*z),int(c.height*z)),Image.LANCZOS)
            g=Image.new('L',(c.width+110,c.height),255); g.paste(c,(110,0)); dd=ImageDraw.Draw(g)
            for j,y in enumerate(l): dd.text((4,int((y0-m+y-t)*z)-20),'%02d'%(b+j+1),fill=0,font=F)
            g.save(o+'/PAGE_%02d.png'%(b//3+1))
    for k in range(0,len(tiles),2):
        T=tiles[k:k+2]; g=Image.new('RGB',(sum(t.width for _,t in T),max(t.height for _,t in T)),'white'); x=0
        for pg,t in T: g.paste(t,(x,0)); ImageDraw.Draw(g).text((x+300,0),r+' '+pg,fill=(255,0,0),font=FS); x+=t.width
        g.save(W+'vue/c2_%s_%d.png'%(r,k//2+1))
