"""The last 13 signs under other assumptions.  python variants.py wlm.pkl NAME width"""
import sys
from post import *
L=W(sys.argv[1]); T=tables(2.5,1.); P=R['P1b'][0]; S=R['S'][0]; left,right='de','pourueu'; toks=P; name=sys.argv[2]
if name=='joint': toks=S+P; left='.'
if name=='charge': toks=P+['51']; T['16']['c']=.7          # a last "ge" lost in the print: ...c-ha-r-ge
if name=='leroy': T['44']={'leroi':.3,'roi':.3}; T['16']['le']=.7   # only the value the translation gives
if name=='loosele': T['16']['le']=.7; T['18']['le']=.7
if name=='open44': T['44']={}                              # any letter or syllable
if name=='free51': T['51']={**T['51'],**{x:1.5 for x in ('a','co','fa','ie','na')}}; T['36']={**T['36'],'l':1.5,'i':1.5}
r=search(L,toks,left,right,int(sys.argv[3]),2.5,T,inventory()); b=r[0][0]; Z=sum(math.exp(z-b) for z,_,_ in r)
print('==',name); [print(round(z,1),'%.2f'%(math.exp(z-b)/Z),k,'|',' '.join(n+'='+'/'.join(v) for n,v in a)) for z,k,a in r[:9]]
