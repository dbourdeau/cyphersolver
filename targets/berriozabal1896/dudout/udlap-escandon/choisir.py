"""usage: choisir.py tables_dir 3729.txt notice3729.txt 2284.txt notice2284.txt
Ranks every published table (>= 20 letter values) on what is NOT reserved: all of 3729 and the first half of 2284, by strict agreement."""
import glob,os,sys
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib import *
d,s1,n1,s2,n2=sys.argv[1:6]; A,B=sheet(s1),sheet(s2); NA,NB=notice(n1),notice(n2); H=(sum(k=='g' for k,_ in B)+1)//2; R=[]
# the reserved groups are cut from the sheet before any table is tried
c=0; B1=[]
for x in B:
    c+=x[0]=='g'
    if c>H: break
    B1.append(x)
for p in glob.glob(d+'/*.tsv'):
    t=table(p)
    if len(t)<20: continue
    a=score(align(A,NA,t),t); b=score(align(B1,NB,t),t)
    R.append(((a[0]+b[0])/(a[2]+b[2]),a[0]+b[0],a[1]+b[1],a[2]+b[2],os.path.basename(p)[:-4]))
R.sort(reverse=True); print(len(R),'tables'); [print(f'{s:.4f} strict; {o} agree / {v} valued / {n} groups  {k}') for s,o,v,n,k in R[:8]]
