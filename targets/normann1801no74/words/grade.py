"""usage: grade.py words.txt copyA.tsv copyB.tsv ; checks that every non-null group of both copies stands in one word, in order, and grades each word.
S: both copies give all the groups the word needs. D: spelled word; at least one copy gives them, or all but one group with one digit off. H: the rest."""
import sys,re,pathlib
K={l.split('\t')[0]:l.split('\t')[2] for l in open(pathlib.Path(__file__).resolve().parent.parent/'frozen'/'key_batz.tsv',encoding='utf8').read().splitlines()[1:]}
def rd(f):
    P={}
    for l in open(f,encoding='utf8'):
        if l[0]=='#' or '\t' not in l: continue
        p,t=l.rstrip('\n').split('\t',1)
        P[p]=re.findall(r'\{[^}]*\}|\S+',t)
    return P
def g(L): return [x.strip('.?').lower() for x in L if x[0]!='{']
W=[l.rstrip('\n').split('|') for l in open(sys.argv[1],encoding='utf8') if l.strip() and l[0]!='#']
def st(f): return [x for L in rd(f).values() for x in g(L) if x]
nul=lambda x: K.get(x,'?')==''
def take(S,i,w,name,word):
    for x in w:
        while i<len(S) and S[i]!=x and nul(S[i]): i+=1
        if i>=len(S) or S[i]!=x: sys.exit(f'{name} mismatch at {word}, wants {x}: {S[i:i+12]}')
        i+=1
    return i
def near(a,n):
    d=[(x,y) for x,y in zip(a,n) if x!=y]
    return len(a)==len(n) and len(d)<2 and all(x.isdigit() and y.isdigit() and len(x)==len(y) and sum(p!=q for p,q in zip(x,y))==1 for x,y in d)
A,B=st(sys.argv[2]),st(sys.argv[3]); ia=ib=0; out=[]
for w in W:
    w+=['']*(4-len(w)); n=[] if w[1]=='-' else w[1].split()
    a,b=[[] if c=='-' else (c.split() or n) for c in w[2:4]]
    ia=take(A,ia,a,'A',w[0]); ib=take(B,ib,b,'B',w[0])
    num=[x for x in n if x.isdigit()]; cod=[x for x in n if not x.isdigit()]
    codok=all(x in a and x in b for x in cod)
    gr='H' if not n else 'S' if a==b==n else 'D' if num and codok and (near(a,n) or near(b,n)) else 'H'
    out.append((gr,w[0],'-'.join(K[x] for x in n) if n else '',' '.join(n),' '.join(a),' '.join(b)))
if any(not nul(x) for x in A[ia:]+B[ib:]): sys.exit(f'left over: {A[ia:ia+9]} / {B[ib:ib+9]}')
print('grade\tword\tvalues of the table\tgroups needed\tcopy A\tcopy B')
for o in out: print('\t'.join(o))
c={k:sum(o[0]==k for o in out) for k in 'SDH'}; t=len(out)
print(f"# words {t}: S {c['S']} ({c['S']/t:.1%}), D {c['D']}, H {c['H']}; S+D {(c['S']+c['D'])/t:.1%}")
