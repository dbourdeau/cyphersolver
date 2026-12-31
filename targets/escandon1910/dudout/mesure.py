"""usage: mesure.py table.tsv 2284.txt notice2284.txt   single measurement on the second half of 2284"""
import random,sys
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
def tab(p): return table(p)
def measure(t,sh,no,seed=22843729,n=200):
    N=sum(k=='g' for k,_ in sh); H=(N+1)//2; ks=sorted(t); vs=[t[k] for k in ks]; r=random.Random(seed); W=[]
    for _ in range(n): x=vs[:]; r.shuffle(x); w=dict(zip(ks,x)); W.append((w,align(sh,no,w)))
    al=align(sh,no,t); res=[]
    for name,a in (('DECISIVE, second half',H),('secondary, whole sheet',0)):
        ok,v,k=score(al,t,a); ws=[]
        for w,x in W: o,q,_=score(x,w,a); ws.append((o/q if q else 0,o/k))
        S=ok/v if v else 0; b=max(x[0] for x in ws)
        line=f'{name}: S={S:.4f} ({ok}/{v}); all groups {k}, strict {ok/k:.4f}, best shuffled strict {max(x[1] for x in ws):.4f}; best shuffled S {b:.4f}, mean {sum(x[0] for x in ws)/n:.4f}'
        if not a==0 or name[0]=='D': line+=f'; at least 30 valued: {v>=30}; criterion met: {v>=30 and S>=.85 and S-b>=.30}'
        res.append(line)
    return res
if __name__=='__main__':
    print('\n'.join(measure(tab(sys.argv[1]),sheet(sys.argv[2]),notice(sys.argv[3]))))
