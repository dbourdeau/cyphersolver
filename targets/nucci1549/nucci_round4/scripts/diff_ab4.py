"""List disagreements between blind transcriptions A and B, line by line (character alignment)."""
import re,sys,difflib
sys.path.insert(0,__file__.rsplit('/',1)[0])
def norm(l):
    s=l.split(':',1)[1].strip()
    s=re.sub(r'\{[^}]*\}','|',s); s=s.replace('~','').replace(',','').replace(' ','')
    return s
def lines(p): return [norm(l) for l in open(p) if re.match(r'^[LV]\d+:',l)]
def labs(p): return [l.split(':')[0] for l in open(p) if re.match(r'^[LV]\d+:',l)]
pg=sys.argv[1]; T='transcripts/'
A=lines(T+'A_'+pg+'.txt'); lab=labs(T+'A_'+pg+'.txt'); B=lines(T+'B_'+pg+'.txt')
n=0;tot=0
out=[]
for i in range(max(len(A),len(B))):
    a=A[i] if i<len(A) else ''; b=B[i] if i<len(B) else ''
    sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
    tot+=len(re.findall('[0-9]',a))
    for op,a0,a1,b0,b1 in sm.get_opcodes():
        if op=='equal': continue
        n+=1
        ctx_l=a[max(0,a0-8):a0]; ctx_r=a[a1:a1+8]
        out.append(f'{pg} {lab[i]} #{n}: ...{ctx_l} [A: {a[a0:a1] or "-"} | B: {b[b0:b1] or "-"}] {ctx_r}...  (A char {a0} of {len(a)})')
print('\n'.join(out)); print(f'# {pg}: {n} disagreements over {tot} figures (A)',file=sys.stderr)
