import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tok
A,B=tok.A,tok.B
out=[]
for n in A:
    a,b=A[n],B[n]
    if len(a)!=len(b): raise SystemExit("len "+n)
    row=[]
    for x,y in zip(a,b):
        if x==y: row.append(x)
        elif {x,y}=={'[HOOK]','[DASHC]'}: row.append('[DASHC]')
        elif {x,y}=={'[NEW1]','[NEW2]'}: row.append('[LBAR]')
        elif {x,y}=={'dx','dv'}: row.append('dx')
        elif {x,y}=={'ll','lb'}: row.append('lb')
        elif {x,y}=={'xx','xa'}: row.append('xx')
        elif {x,y}=={'br','lr'}: row.append('lr')
        else: raise SystemExit((n,x,y))
    out.append(n+" "+" ".join(row))
open("CONS_18.txt","w").write("\n".join(out)+"\n")
