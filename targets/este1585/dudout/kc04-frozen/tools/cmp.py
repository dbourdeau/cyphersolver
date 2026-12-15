# cmp.py A B : compare deux passes ligne à ligne (séparateurs « | » ignorés), liste les divergences (difflib)
import sys,difflib
def rd(p):
    d={}
    for l in open(p):
        if l.startswith('L'):
            t=l.split(); d[t[0]]=[x for x in t[1:] if x!='|']
    return d
A,B=rd(sys.argv[1]),rd(sys.argv[2]); n=0;same=0
for k in sorted(set(A)|set(B)):
    a,b=A.get(k,[]),B.get(k,[])
    sm=difflib.SequenceMatcher(a=a,b=b,autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': same+=i2-i1; continue
        n+=1; print(k,'A%d-%d'%(i1+1,i2),' '.join(a[i1:i2]) or '∅','|| B:',' '.join(b[j1:j2]) or '∅','|| ctx:',' '.join(a[max(0,i1-3):i1]))
print('divergences',n,'jetons égaux',same)
