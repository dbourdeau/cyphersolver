from gaps2 import R; from gaps import comps; import numpy as np
from scipy.stats import mannwhitneyu as mw
H={'07':[8,9],'09':[4,15],'15':[10,12,17],'16':[3,5,8],'20':[23,25],'21':[7,11,13,24],'25':[17],'r1':[9,17,18],'r2':[6,10,12],'r3':[13,15,20]}
d={k:[] for k in('A>H','x>H','H>A','H>x')}
for k,ix in H.items():
    im,x0,x1,y0,y1=R[k]; c=[q for q in comps(im,x0,y0,x1,y1) if q[3]-q[2]>18 or q[0]-q[1]>25]
    A=lambda r:(r[0]-r[1])<24 and (r[3]-r[2])>40
    for i in ix:
        i-=1
        if i>0:
            v=c[i-1][1]-c[i][0]; d['A>H' if A(c[i-1]) else 'x>H'].append(v)
        if i+1<len(c):
            v=c[i][1]-c[i+1][0]; d['H>A' if A(c[i+1]) else 'H>x'].append(v)
for k,v in d.items():
    v=[x for x in v if -5<=x<=130]; d[k]=v; print(k,len(v),'median',np.median(v),'mean %.1f'%np.mean(v))
print(mw(d['A>H'],d['x>H']).pvalue,mw(d['H>A'],d['H>x']).pvalue)
