# arb.py A B REGLES OUT : part de la passe A, applique les décisions de REGLES aux divergences (difflib, séparateurs ignorés), garde les « | » de A ; journal sur stdout
import sys,difflib
def rd(p):
    d={}
    for l in open(p):
        if l.startswith('L'): t=l.split(); d[t[0]]=t[1:]
    return d
A,B=rd(sys.argv[1]),rd(sys.argv[2]); R={}
for l in open(sys.argv[3]):
    if l.startswith('#') or not l.strip(): continue
    k,i,dec=l.rstrip('\n').split('\t')[:3]; R[(k,int(i))]=dec
out=[]
for k in sorted(A):
    an=[];sep=[];c=0
    for x in A[k]:
        if x=='|': c+=1
        else: an.append(x); sep.append(c); c=0
    tail=c; bn=[x for x in B[k] if x!='|']; res=[]; n=0
    for op,i1,i2,j1,j2 in difflib.SequenceMatcher(a=an,b=bn,autojunk=False).get_opcodes():
        if op=='equal':
            for p in range(i1,i2): res+=['|']*sep[p]+[an[p]]
            continue
        n+=1; dec=R.get((k,n))
        if dec is None: sys.exit('pas de décision %s #%d'%(k,n))
        new=an[i1:i2] if dec=='A' else bn[j1:j2] if dec=='B' else ([] if dec=='∅' else dec.split())
        for p in range(i1,i2): res+=['|']*sep[p]
        res+=new
        print('%s\t#%d\tA: %s\tB: %s\t-> %s'%(k,n,' '.join(an[i1:i2]) or '∅',' '.join(bn[j1:j2]) or '∅',' '.join(new) or '∅'))
    res+=['|']*tail; out.append(k+' '+' '.join(res))
open(sys.argv[4],'w').write('# B = BnF fr. 16041 f. 272 r (Gallica v552), transcription par formes ARBITRÉE, 17/11/2026 : passes A (195f1adf…) et B (80a6862d…), sous-agents aveugles ; règles ARB-REGLES.tsv ; aucun décodage avant le gel.\n'+'\n'.join(out)+'\n')
