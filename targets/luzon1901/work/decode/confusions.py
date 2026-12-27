import difflib,collections,sys
sys.argv=['x'];exec(open('compare.py').read().split("keys = sorted")[0])
C=collections.Counter(); tot=match=0
for k in set(A)&set(Bb):
    fa=[x[0] for x in A[k][1]]; fb=[x[0] for x in Bb[k][1]]
    sm=difflib.SequenceMatcher(None,fa,fb,autojunk=False)
    for op,i1,i2,j1,j2 in sm.get_opcodes():
        if op=='equal': match+=i2-i1
        else: C[(' '.join(fa[i1:i2]),' '.join(fb[j1:j2]))]+=1
    tot+=max(len(fa),len(fb))
print('signs matched %d of about %d (%.3f)'%(match,tot,match/tot))
for (a,b),n in C.most_common(30): print(n,'T1[%s] T2[%s]'%(a,b))
