"""Compare agent A (transcription_A/T*.txt) with agent B (transcription_B/T*.tsv) position by position.
Output data/settled_<cat>.tsv with A, B, B-alt, agreement flag."""
import sys
cat=sys.argv[1]
A=[]
for l in open(f'transcription_A/T{cat}.txt',encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    loc,grp=l.split('|',1)
    part,page=loc.split()
    for g in grp.split():
        A.append((part,page,g))
B=[l.rstrip('\n').split('\t') for l in open(sys.argv[2] if len(sys.argv)>2 else f'transcription_B/T{cat}.tsv',encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
B=[r for r in B if 'struck' not in (r[6] if len(r)>6 else '') or 'possibly' in (r[6] if len(r)>6 else '')]
import difflib
a=[x[2].split('|')[0] for x in A]; b=[r[4] for r in B]
sm=difflib.SequenceMatcher(a=a,b=b,autojunk=False)
out=[]; agree=0; dis=0
def compat(x,r):
    xs=x.split('|'); bs=[r[4]]+[y for y in r[5].split('/') if y]
    return any(p==q for p in xs for q in bs) or any(len(p)==4 and len(q)==4 and all(c1==c2 or '?' in (c1,c2) for c1,c2 in zip(p,q)) for p in xs for q in bs)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal':
        for k in range(i2-i1):
            out.append((A[i1+k],B[j1+k],'agree')); agree+=1
    else:
        n=max(i2-i1,j2-j1)
        for k in range(n):
            ax=A[i1+k] if i1+k<i2 else None; bx=B[j1+k] if j1+k<j2 else None
            if ax and bx and compat(ax[2],bx): st='compatible'
            else: st='DIFF'; dis+=1
            out.append((ax,bx,st))
with open(f'data/settled_{cat}.tsv','w',encoding='utf8') as f:
    f.write('part\tpage\tA\tB\tB_alt\tB_note\tstatus\tsettled\tB_row\tB_col\n')
    for ax,bx,st in out:
        part=(ax or bx)[0] if ax else bx[0]; page=ax[1] if ax else bx[1]
        settled=(ax[2].split('|')[0] if ax else '') if st in('agree','compatible') else ''
        if st=='compatible' and '?' in settled and bx: settled=bx[4] if '?' not in bx[4] else settled
        f.write(f"{part}\t{page}\t{ax[2] if ax else ''}\t{bx[4] if bx else ''}\t{bx[5] if bx else ''}\t{bx[6] if bx and len(bx)>6 else ''}\t{st}\t{settled}\t{bx[2] if bx else ''}\t{bx[3] if bx else ''}\n")
print(cat,'A',len(A),'B',len(B),'agree',agree,'DIFF',dis)
