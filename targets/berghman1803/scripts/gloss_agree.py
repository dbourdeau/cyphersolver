"""gloss_agree.py: for 98A letters, compare each read word (tiers R, B) with the receiving clerk's interlinear word (gloss).
same = equal after spelling normalisation (ij=y, ae/aa etc. not normalised); close = edit distance <= 2; differ = more; none = no gloss."""
import glob,re,os,collections
def simp(s): return re.sub(r'[^a-z]','',s.lower().replace('ij','y').replace('ÿ','y').replace('j','i'))
def ed(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]
T=collections.Counter(); dif=[]
for f in sorted(glob.glob('reading/R_98A*.tsv')):
    id=f[10:-4]
    B='work/settled_before_fresh/'; src=[p for p in (B+f'M3_{id}.txt',B+f'M_{id}.txt',B+f'S_{id}.txt') if os.path.exists(p)][0]  # gloss alignment as before the fresh round (word order unchanged)
    gl=[]; ws=[]
    for l in open(src):
        if l.startswith('^ glosses: '): gl+=l[11:].rstrip('\n').split(' | ')
        elif not l.lstrip().startswith(('#','^')): ws+=re.findall(r'\{([^}]*)\}',l.split('#')[0])
    fidx=[i for i,w in enumerate(ws) if w=='f' or w.startswith('(f|')]
    for i in fidx: gl.insert(i,'')
    if len(ws)==len(gl):
        g2=[]
        for w,g in zip(ws,gl):
            if w.startswith('=') and g2: g2[-1]=g2[-1] or g; continue
            g2.append(g)
        gl=g2
    rows=[l.rstrip('\n').split('\t') for l in open(f)][1:]
    if len(gl)!=len(rows): print(id,'gloss/word count differ',len(gl),len(rows)); 
    c=collections.Counter()
    for r,g in zip(rows,gl):
        if r[3] not in 'RB': continue
        if not g or g=='=': c['none']+=1; continue
        a,b=simp(r[4]),simp(g)
        k='same' if a==b else ('close' if ed(a,b)<=2 else 'differ'); c[k]+=1
        if k=='differ': dif.append(f'{id} {r[0]} key={r[4]} clerk={g}')
    T+=c; print(id,dict(c))
print('TOTAL',dict(T)); print('\n'.join(dif))
