"""BL Or. 5707 (Crum BM 528), notes ff. 7b and 10a: does the standard key read the part Crum left unread?
The argument is a folder holding nt.zip, the Sahidic New Testament of Coptic SCRIPTORIUM in TreeTagger (.tt) form; not committed.
Output of 27 Dec 2026 in key_test.txt."""
import sys,re,html,unicodedata,zipfile,random
import numpy as np
import os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
from lang.lm import DenseLM
A='αβγδεϛζηθικλμνξοπϥρστυφχψωϡϣϩϫϭϯ'; IX={c:i for i,c in enumerate(A)}; N=len(A)
COP=dict(zip('ⲁⲃⲅⲇⲉⲋⲍⲏⲑⲓⲕⲗⲙⲛⲝⲟⲡϥⲣⲥⲧⲩⲫⲭⲯⲱⳁϣϩϫϭϯ',A))
def cop(t): return ''.join(COP.get(c,'') for c in unicodedata.normalize('NFD',t.lower()))
def load(z):
    z=zipfile.ZipFile(z); o=[]
    for n in sorted(z.namelist()):
        if n.endswith('.tt'): o.append(cop(''.join(re.findall(r'<norm [^>]*?norm="([^"]*)"',html.unescape(z.read(n).decode('utf8'))))))
    return ''.join(o)
D=sys.argv[1]; tr=load(D+'/nt.zip'); print('Sahidic NT letters',len(tr))
T=DenseLM.build(tr,4,A).lp.reshape((N,)*4)
STD={}
for r in range(3):
    row=A[r*9:r*9+9]
    for i,c in enumerate(row): STD[c]=row[8-i]
for c in A[27:]: STD[c]=c
# Crum's signs, as Greek/Coptic cipher letters: three bars = ε, three strokes = ν, ʹρ = ϡ, cross = ψ (1st, 2nd) and φ (3rd), reversed epsilon = π (inferred)
S7b='θβοενψεξθϡ'+'πλχϡϥ'+'ενψεϡθφβο'; S7b_nopi='θβοενψεξθϡ'+'?λχϡϥ'+'ενψεϡθφβο'
print('standard key, 7b remainder:',''.join(STD.get(c,'_') for c in S7b_nopi))
S10='θβο'+'ϡπλχϡϥ'; print('standard key, 10a clear signs:',''.join(STD[c] for c in S10))
def sc(p):
    a=np.array([IX[c] for c in p]); return T[a[:-3],a[1:-2],a[2:-1],a[3:]].mean()
fixed={'θ','α','ν','π','κ','ϥ','ι','ϡ','ρ','ε','η','β'}   # settled by Crum's own reading of line 1
free=[c for c in A[:27] if c not in fixed]
s0=sc([STD[c] for c in S7b]); print('mean log P, standard key: %.3f'%s0)
random.seed(1); hits=0; n=200000; top=[]; vals=[]
for _ in range(n):
    q=free[:]; random.shuffle(q); k=dict(STD)      # any substitution of the free letters, not only involutions
    for a,b in zip(free,q): k[a]=b
    p=''.join(k[c] for c in S7b); v=sc(p); vals.append(v)
    if v>=s0: hits+=1; top.append((v,p))
vals=np.array(vals); print('random keys >= standard: %d of %d; mean %.3f sd %.3f z=%.2f'%(hits,n,vals.mean(),vals.std(),(s0-vals.mean())/vals.std()))
print(sorted(set(top),reverse=True)[:12])
full=0
for _ in range(n):
    q=list(A[:27]); random.shuffle(q); k=dict(zip(A[:27],q)); full+= sc([k[c] for c in S7b])>=s0
print('wholly random keys >= standard: %d of %d'%(full,n))

# Strict form: the two signs whose values were inferred (reversed epsilon = κ, third cross = φ) are left out, so every
# value scored is the standard key's own. The four-letter windows never cross a gap.
SEG=['θβοενψεξθϡ','λχϡϥενψεϡθ','βο']
def scs(k):
    s=[];w=[]
    for g in SEG[:2]: s.append(sc([k[c] for c in g])*(len(g)-3)); w.append(len(g)-3)
    return sum(s)/sum(w)
s1=scs(STD); random.seed(2); v=[]
for _ in range(n):
    q=free[:]; random.shuffle(q); k=dict(STD)
    for a,b in zip(free,q): k[a]=b
    v.append(scs(k))
v=np.array(v); print('strict: standard key %.3f; random keys that keep the values of line 1: mean %.3f sd %.3f z=%.2f; as good: %d of %d'%(s1,v.mean(),v.std(),(s1-v.mean())/v.std(),(v>=s1).sum(),n))
