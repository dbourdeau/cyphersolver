"""check.py: agreement of the two copies, masked words of the two solvers, numbers changed in D/0086, word count. Standard library only."""
import re,difflib,pathlib
H=pathlib.Path(__file__).resolve().parent; T=H.parent
def rd(f):
    d={}
    for l in f.read_text(encoding='utf-8').splitlines():
        if l[:1]=='#' or '\t' not in l: continue
        a,b=l.split('\t'); p,n=a.split('_L')
        d.setdefault(p.lower(),[]).append([m.group(1) for m in (re.match(r'(\d+)',t) for t in b.split()) if m])
    return d
A,B=rd(H/'copy_A.txt'),rd(H/'copy_B.txt'); tot=dif=0
for p in A:
    for x,y in zip(A[p],B[p],strict=True):
        tot+=max(len(x),len(y)); dif+=sum(max(j-i,l-k) for o,i,j,k,l in difflib.SequenceMatcher(None,x,y,False).get_opcodes() if o!='equal')
print('copies agree on %.4f of %d numbers'%(1-dif/tot,tot))
S=[{r.split('\t')[0]:r.split('\t')[1:3] for r in (H/f'solver_{i}.tsv').read_text(encoding='utf-8').splitlines() if r[0].isdigit()} for i in (1,2)]
known={'152':'casale','155':'duca','170':'francia','184':'imperatrice','194':'marchese','197':'mantova','201':'ministr','212':'quando','216':'re','228':'vostra eccellenza','230':'signor'}
n=lambda w:w.lower().split(' (')[0]
both=[k for k in S[0] if S[0][k][1]==S[1][k][1]=='sure' and n(S[0][k][0])[:6]==n(S[1][k][0])[:6]]
m=[k for k in both if k in known]; print('masked words, sure and alike in both:',len(m),'right:',sum(n(S[0][k][0]).startswith(known[k]) for k in m),m)
print('open numbers, sure and alike in both:',{k:S[0][k][0] for k in both if k not in known})
P=rd(T/'transcription.txt')
for p,q in (('p1','p6'),('p2','p7')):
    for i,(x,a,b) in enumerate(zip(P[p],A[q],B[q],strict=True),1):
        for o,s,e,k,l in difflib.SequenceMatcher(None,x,a,False).get_opcodes():
            if o!='equal': print('D/0086 %s L%02d: transcription'%(p,i),x[s:e],'copy A',a[k:l])
t=[l for l in (T/'texts/letter_reading.md').read_text(encoding='utf-8').split('\n\n') if l.startswith('Pare')][0]
N=h=0; o=False
for w in t.split():
    if w.strip('.,;')=='C': continue
    o=o or '{' in w; N+=1; h+=o or '[' in w; o=o and '}' not in w
sense=len(re.findall('⟨(?:Italia|Milano|Guastalla|questo)⟩',t))
print('words read %d of %d = %.4f; without the values from the sense of other letters %d = %.4f'%(N-h,N,(N-h)/N,N-h-sense,(N-h-sense)/N))
