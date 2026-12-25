"""Settled numbers = copy C, with the differences C/D decided on the image before the key was applied."""
FIX={'v24':{('L12',4):'15',('L12',11):'26',('L12',13):'30'},'v13':{('L5',4):'4'}}
import re
from decode import lines
def toks(v):
    out=[]
    for lab,t in lines(f'copies/C_{v}.txt'):
        i=0
        for x in t:
            if x[0] in '{[': out.append((lab,0,x)); continue
            m=re.findall(r'\d+',x)
            if m: i+=1; out.append((lab,i,FIX.get(v,{}).get((lab,i),m[0])))
    return out
