"""side by side: pass 1 and pass 2 decodes, aligned by group; differing groups marked |p1/p2|"""
import sys,difflib,os
H=os.path.dirname(os.path.abspath(__file__))
P=sys.argv[1]
def rd(p):
    d={}
    for l in open(os.path.join(H,'..',f'{P}_decryption_p{p}.txt'),encoding='utf-8'):
        if l.startswith('#'): continue
        k,t=l.rstrip('\n').split('\t'); d[k]=t.split()
    return d
a,b=rd(1),rd(2)
for k in a:
    A=a[k]; B=b.get(k,[])
    out=[]
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,A,B,autojunk=False).get_opcodes():
        if op=='equal': out+=A[i1:i2]
        else: out.append('|'+' '.join(A[i1:i2])+'/'+' '.join(B[j1:j2])+'|')
    print(k,' '.join(out))
