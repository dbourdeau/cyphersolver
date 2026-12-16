"""Language tables for an exploratory mixed letter/number reading.
All natural-language statistics are from lang/ in Cyphersolver.
0=start or boundary, 1..26 letters, 27=number, 28=separator symbol.
"""
from pathlib import Path
import numpy as np
import sys
sys.path.insert(0,str(Path('../../../..').resolve()))
from lang import lm
for lang in ['fr','en','de']:
 for use in [0,1]:
    A=26+use
    V=[np.exp(lm.load(lang+'-modern',order=k,spaces=bool(use)).lp.astype(float)) for k in range(1,5)]
    V[3]=0.79*V[3]+0.15*np.tile(V[2],A)+0.05*np.tile(V[1],A**2)+0.01*np.tile(V[0],A**3)
    V[2]=0.87*V[2]+0.11*np.tile(V[1],A)+0.02*np.tile(V[0],A**2)
    a,b,c,d=np.indices([29]*4,dtype=np.int32).reshape(4,-1)
    def ix(t):
        return np.where((t==0)|(t>26),0,t-1+use)
    i,j,k,l=[ix(z) for z in [a,b,c,d]]
    # score a letter, back off at boundaries. With spaces, use explicit spaces.
    s=(a>0)&(a<27);t=(b>0)&(b<27);u=(c>0)&(c<27)
    q=V[3][((i*A+j)*A+k)*A+l]
    q=np.where(s|use,q,V[2][(j*A+k)*A+l])
    q=np.where(t|use,q,V[1][k*A+l])
    q=np.where(u|use,q,V[0][l])
    if use:
        q=np.where((b==0)|(b>=27),V[2][k*A+l],q)
        q=np.where((c==0)|(c>=27),V[1][l],q)
    res=np.log(q)+0.10*np.log(V[0][l])
    res+=np.log(np.where(c==27,.28,np.where(c==28,.78,.96)))
    # An arbitrary digit costs roughly log(10) within runs. A separator can
    # occur between two runs. Never award points for deleting a field.
    res=np.where(d==27,np.log(np.where(c==27,.72,np.where((c==28)|(c==0),.26,.045))*.10)-.22,res)
    if use:
        res=np.where(d==28,np.where(c==27,-1.7,np.where((c==28)|(c==0),-5.8,np.log(q)-.18)),res)
    else:
        res=np.where(d==28,np.where(c==27,-1.9,np.where((c==28)|(c==0),-5.8,-3.3)),res)
    res.astype('f').tofile(lang+str(use)+'.ng')
    (V[0][-26:]/V[0][-26:].sum()).astype('f').tofile(lang+str(use)+'.one')
    print(lang,use,flush=True)
