"""Post-hoc (not registered): which K5 values make the hits of k5_test.py, and the score without K2-held values."""
import runpy, sys, os
H=os.path.dirname(os.path.abspath(__file__))
g=runpy.run_path(os.path.join(H,'k5_test.py'))
K4,K1,bodies,BG,nv=g['K4'],g['K1'],g['bodies'],g['BG'],g['nv']
K2ALL={'0356','1593','1970','5059','3871','4922','4991','6449','6335','7036','7364','3695'}
hits=[]
for b in bodies:
    for i in range(len(b)-1):
        a,c=b[i],b[i+1]
        if a not in K4 and c not in K4: continue
        x=K4.get(a) or K1.get(a); y=K4.get(c) or K1.get(c)
        if x and y and nv(x)+nv(y) in BG: hits.append((a,c,x+y))
print('hits',hits)
k=dict((c,ch) for c,ch in K4.items() if c not in K2ALL)
print('without all K2 codes:', g['score'](k), 'values', len(k))
