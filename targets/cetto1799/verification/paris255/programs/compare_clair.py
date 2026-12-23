"""Desaccords de mots entre la copie du clair faite sans regarder les chiffres (L2) et les copies A et B."""
import re,sys,os,difflib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from accord import lire,D
from apprendre import norm
L2=sys.argv[1]
def cro(m):
    s=m.group(1)
    if re.search(r'biff|tache|petit|lettres|mot |signe|trait',s) : return ' '
    m2=re.match(r'\s*([^,?\]]+?)\s*,\s*(ajout|au-dessus|en interl|sur)',s)
    if m2:return ' '+m2.group(1)+' '
    return ' '
def l2(v):
    P={};pg=None
    for l in open(f'{L2}/clair_{v}.txt',encoding='utf8'):
        if l.startswith('##'):pg='L' if 'gauche' in l else 'R';P[pg]=[];continue
        if l[:2]=='I ' and pg:P[pg]+=re.findall(r'[a-z0-9]+',norm(re.sub(r'\[([^]]*)\]',cro,l[2:])))
    return P
def ab(L,v):
    P={}
    for p,c,_ in lire(L,v):P.setdefault(p[-1],[]);P[p[-1]]+=re.findall(r'[a-z0-9]+',norm(re.sub(r'\[[^]]*\]',' ',c)))
    return P
n=0;tot=0;eg=0
for v in '076 077 081 082 087 088 092 100 101 102 106 107 121 125 042 070 071 138 154 211'.split():
    Z=l2(v);A=ab('A',v);B=ab('B',v)
    for p in 'LR':
        z=Z.get(p,[]);a=A.get(p,[]);b=B.get(p,[]);tot+=len(a)
        sb=difflib.SequenceMatcher(None,a,b,False).get_opcodes()
        def bb(i,j):
            o=[]
            for t,i1,i2,j1,j2 in sb:
                if i2<i or i1>j or (i2==i and i1<i) or (i1==j and i2>j):continue
                if t=='equal':o+=b[j1+max(i,i1)-i1:j1+min(j,i2)-i1]
                else:o+=b[j1:j2]
            return o
        for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,a,z,False).get_opcodes():
            if t=='equal':eg+=i2-i1;continue
            x=''.join(a[i1:i2]);y=''.join(z[j1:j2])
            if x==y:eg+=i2-i1;continue
            n+=1;print(v+p,' '.join(a[max(0,i1-2):i1]),'<',' '.join(a[i1:i2]) or '-','|',' '.join(bb(i1,i2)) or '-','|',' '.join(z[j1:j2]) or '-','>',' '.join(a[i2:i2+2]),sep='\t')
print('desaccords',n,'mots A',tot,'egaux',eg,file=sys.stderr)
