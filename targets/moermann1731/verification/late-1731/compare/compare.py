"""Compare our copy of the numbers with the blind second copy, image by image."""
import re,glob,os,difflib,collections
def toks(s):
    s=re.sub(r'\([^)]*\)',' ',s)  # editorial remarks such as (4 lignes en clair)
    s=re.sub(r'\[x:[^\]]*\]',' ',s); s=re.sub(r'«[^»]*»',' ',s); s=re.sub(r'\[ins:|\]',' ',s)
    s=re.sub(r'\b([oOeEabuU])\. +(?=\d)',r'\1.',s)
    out=[]
    for t in s.split():
        q='?' in t; t=t.replace('?','').strip('.,;:()')
        m=re.fullmatch(r'(Q|[oOeEabuU]\.)?(\d*)(?:=(\d))?(?:_(\w+))?',t)
        if m and (m[2] or m[1]=='Q'): out.append(((m[1] or '').lower().replace('q','Q')+m[2],(m[4] or m[3] or ''),q))
    return out
ours=collections.defaultdict(list)
for f in sorted(glob.glob('copies/*.txt')):
    b=os.path.basename(f); vol='w196-2' if b.startswith('w1962') else 'w197'
    m=re.search(r'image(\d+)([LR]?)',b); img=int(m[1]) if m else None; side=m[2] if m else ''
    for l in open(f,encoding='utf-8'):
        h=re.match(r'# image (\d+)',l)
        if h: img=int(h[1]); side=''; continue
        h=re.match(r'# ([LR])\b',l)
        if h: side=h[1]; continue
        if l.startswith('#'): continue
        ours[(vol,img)].append((side,b,toks(l)))
T=collections.Counter()
for f in sorted(glob.glob('blind-copy/w*.txt')):
    b=os.path.basename(f)[:-4]; vol,r=b.rsplit('-image',1); m=re.match(r'(\d+)([LR]?)',r); k=(vol,int(m[1]))
    B=[t for l in open(f,encoding='utf-8') if not l.startswith('#') for t in toks(l)]
    rows=ours[k]; fs=sorted({x[1] for x in rows if x[2]})
    # one of our files per image: take the one closest to the blind copy
    best=None
    for g in fs:
        for sides in ('','LR','L','R'):
            A=[t for s,n,ts in rows if n==g and (not sides or s in sides) for t in ts]
            sm=difflib.SequenceMatcher(None,[a[0] for a in A],[x[0] for x in B],autojunk=False); q=sm.ratio()
            if best is None or q>best[0]: best=(q,g+' '+sides,A,sm)
    if not best: print(b,'NO COPY'); continue
    q,g,A,sm=best; eq=0; marks=0; d=[]
    for o,i,j,x,y in sm.get_opcodes():
        if o=='equal':
            eq+=j-i; marks+=sum(A[i+n][1]!=B[x+n][1] for n in range(j-i))
        else: d.append(' '.join(a[0] for a in A[i:j])+' > '+' '.join(a[0] for a in B[x:y]))
    T['ours']+=len(A);T['blind']+=len(B);T['same']+=eq;T['marks']+=marks
    print(f'{b}: ours {len(A)} blind {len(B)} same {eq}, other stroke mark {marks} [{g}]'); 
    if d: print('    '+' | '.join(d))
print(dict(T))
