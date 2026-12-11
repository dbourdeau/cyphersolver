"""Compare two blind readings (B: transcription_B/T<cat>.tsv, D: transcription_D/T<cat>.tsv). Struck groups excluded from both.
Writes data/settled_<cat>.tsv: B, B_alt, D, D_alt, status (agree / compatible / DIFF), settled."""
import sys, difflib
cat=sys.argv[1]
def load(p):
    R=[l.rstrip('\n').split('\t') for l in open(p,encoding='utf8') if not l.startswith('#') and not l.startswith('part')]
    return [r for r in R if 'struck' not in (r[6] if len(r)>6 else '') or 'possibly' in (r[6] if len(r)>6 else '') or 'may' in (r[6] if len(r)>6 else '')]
B=load(f'transcription_B/T{cat}.tsv'); D=load(f'transcription_D/T{cat}.tsv')
b=[r[4] for r in B]; d=[r[4] for r in D]
sm=difflib.SequenceMatcher(a=b,b=d,autojunk=False)
def alts(r): return [r[4]]+[x for x in (r[5].split('/') if len(r)>5 else []) if x]
def compat(x,y):
    for p in alts(x):
        for q in alts(y):
            if p==q: return p
            if len(p)==4 and len(q)==4 and all(c1==c2 or '?' in (c1,c2) for c1,c2 in zip(p,q)):
                return p if '?' not in p else q
    return None
out=[];ag=cp=df=0
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op=='equal':
        for k in range(i2-i1): out.append((B[i1+k],D[j1+k],'agree',b[i1+k])); ag+=1
    else:
        for k in range(max(i2-i1,j2-j1)):
            x=B[i1+k] if i1+k<i2 else None; y=D[j1+k] if j1+k<j2 else None
            c=compat(x,y) if x and y else None
            if c and '?' not in c: out.append((x,y,'compatible',c)); cp+=1
            else: out.append((x,y,'DIFF','')); df+=1
with open(f'data/settled_{cat}.tsv','w',encoding='utf8') as f:
    f.write('part\tpage\tB_row\tB_col\tB\tB_alt\tD_row\tD_col\tD\tD_alt\tstatus\tsettled\n')
    for x,y,s,v in out:
        xx=x or ['','','','','','']; yy=y or ['','','','','','']
        part=xx[0] or yy[0]; page=xx[1] or yy[1]
        f.write(f"{part}\t{page}\t{xx[2]}\t{xx[3]}\t{xx[4]}\t{xx[5] if len(xx)>5 else ''}\t{yy[2]}\t{yy[3]}\t{yy[4]}\t{yy[5] if len(yy)>5 else ''}\t{s}\t{v}\n")
print(cat,'B',len(B),'D',len(D),'agree',ag,'compatible',cp,'DIFF',df)
