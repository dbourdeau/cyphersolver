from gaps import comps
import numpy as np
f='img/0294_0123.tif';g='img/0294_0124.tif'
# (img,x0,x1,y0,y1) sign-only stretches, px in master
R={'06':(f,280,1060,1450,1570),'07':(f,880,2480,1590,1710),'09':(f,300,2050,1880,2000),'14':(f,560,2480,2560,2650),
'15':(f,280,2480,2720,2850),'16':(f,1420,2480,2870,2990),'19':(f,280,2480,3310,3430),'20':(f,280,2480,3440,3560),'21':(f,340,2480,3570,3690),'22':(f,300,2480,3710,3820),'25':(f,340,1990,4150,4270),
'r1':(g,1380,3560,690,830),'r2':(g,1380,3560,850,950),'r3':(g,1380,3560,1000,1110)}
a1=[];a2=[];oo=[]
for k,(im,x0,x1,y0,y1) in R.items():
    c=[q for q in comps(im,x0,y0,x1,y1) if q[3]-q[2]>18 or q[0]-q[1]>25]
    t=['A' if (r[0]-r[1])<24 and (r[3]-r[2])>40 else 'x' for r in c]
    gp=[c[i][1]-c[i+1][0] for i in range(len(c)-1)]
    print(k,' '.join(t[i]+(str(gp[i]) if i<len(gp) else '') for i in range(len(c))))
    for i,v in enumerate(gp):
        if v>130 or v<-5: continue
        if t[i]=='A' and t[i+1]=='x': a1.append(v)
        elif t[i]=='x' and t[i+1]=='A': a2.append(v)
        elif t[i]=='x': oo.append(v)
for n,a in (('A->x',a1),('x->A',a2),('x->x',oo)): print(n,len(a),np.mean(a).round(1),np.median(a),np.std(a).round(1))
from scipy.stats import mannwhitneyu as m
print(m(a1,a2),m(a2,oo),m(a1,oo))
