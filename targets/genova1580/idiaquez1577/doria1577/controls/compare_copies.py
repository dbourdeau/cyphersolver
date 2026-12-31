#!/usr/bin/env python3
"""python compare_copies.py -> sets the blind second copy of 1410,138 beside the first and writes COPIES.txt.
Each line: place, sign and [value] in the first copy (A) | the same in the second (B). ERR = the marks are written in an order that the key file does not have."""
import re,difflib,pathlib,sys
H=pathlib.Path(__file__).resolve().parent; sys.path.insert(0,str(H.parent))
from decode import dec
def L(f):
    d={}
    for l in open(f,encoding='utf-8'):
        if l.strip() and l[0]!='#':
            n,_,b=l.partition(' '); t=re.sub(r'\{[^}]*\}','',b).split()
            if t: d[n]=t
    return d
A,B=L(H.parent/'transcription_138.txt'),L(H/'second_copy_138.txt')
# declared by the second copyist: the shape over a sign is written ² throughout where the first copy has v
nb=lambda t:t.replace('?','').replace('²','v')
na=lambda t:t.replace('?','')
base=lambda t:re.match(r"\.?\d+|[A-Za-z]+|.",t).group()
def val(t):
    try: return dec(t)[0]
    except KeyError: return 'ERR:'+t
fa=[(n,t) for n in A for t in A[n]]; fb=[(n,t) for n in B for t in B[n]]
sm=difflib.SequenceMatcher(None,[base(na(t)) for _,t in fa],[base(nb(t)) for _,t in fb],autojunk=False)
pairs=[]; only=[]
for op,a,b,c,d in sm.get_opcodes():
    k=min(b-a,d-c)
    pairs+=[(fa[a+i],fb[c+i]) for i in range(k)]
    only+=[('A',)+fa[i] for i in range(a+k,b)]+[('B',)+fb[i] for i in range(c+k,d)]
sb=sum(base(na(x[1]))==base(nb(y[1])) for x,y in pairs); 
def same(x,y): return na(x)==nb(y) or val(na(x))==val(nb(y))
sv=sum(same(x[1],y[1]) for x,y in pairs)
o=[f'signs A {len(fa)}, B {len(fb)}, paired {len(pairs)}, unpaired {len(only)}',f'same base {sb}/{len(fa)} = {100*sb/len(fa):.1f} %',f'same sign or same value {sv}/{len(fa)} = {100*sv/len(fa):.1f} %']
o+=[f'{x[0]} {x[1]} [{val(na(x[1]))}]  |  {y[0]} {y[1]} [{val(nb(y[1]))}]' for x,y in pairs if not same(x[1],y[1])]+[' '.join(z) for z in only]
open(H/'COPIES.txt','w',encoding='utf-8',newline='\n').write('\n'.join(o)+'\n'); print('\n'.join(o))
