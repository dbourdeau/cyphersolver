"""Exploratory (not a test): every single swap of two cells of the YAPOCK square, scored on parts 1+2 together; lists swaps
that raise the score, to see which cells the decode depends on."""
import sys,os;sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import w2_kw
from w2_decode import square
base=square('YAPOCK');res=[]
def tot(sq):
    a,b,d2,d1=w2_kw.score(sq);return a+b,d1,d2
b0=tot(base);print('base',round(b0[0],3),b0[1],b0[2])
for i in range(25):
    for j in range(i+1,25):
        s=list(base);s[i],s[j]=s[j],s[i];s=''.join(s);t=tot(s)
        if t[0]>b0[0]: res.append((t[0],base[i]+base[j],t[1],t[2]))
for r in sorted(res,reverse=True)[:10]: print(round(r[0],3),r[1],r[2],r[3])
