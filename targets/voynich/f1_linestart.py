"""First glyphs of words that stand under each other at the left margin (issue #5595, finding 1, bryceadams).

python f1_linestart.py     (data/ZL3b-n.words.tsv, about a minute)
Written for the review from the description in the issue, not from its script. Paragraph lines, the first line of each
paragraph left out. Control: the line-start words of each paragraph shuffled inside that paragraph, 2,000 times.
"""
import csv, re, random, collections, math, pathlib
rows=list(csv.reader(open(pathlib.Path(__file__).parent/'data/ZL3b-n.words.tsv',encoding='utf-8'),delimiter='\t'))
h=rows[0]; R=[dict(zip(h,r)) for r in rows[1:]]
def cls(w):
    if not re.fullmatch('[a-z]+',w): return None
    for p in('qo','ch','sh'):
        if w.startswith(p): return p
    if re.match('c[ptkf]h',w): return 'cGh'
    if w[0] in 'ptkf': return 'G'
    return w[0] if w[0] in 'oyds' else 'oth'
paras=[];cur=None;fol=None
K=h
for r in R:
    if r[K[2]]!='P': continue
    w=r[K[9]].split()
    if not w: continue
    if r[K[0]]!=fol or r[K[7]]=='1' or cur is None:
        cur=[];paras.append(cur);fol=r[K[0]]
    cur.append((r,w))
paras=[p for p in paras if len(p)>=2]
def seqs(sel,col=0):
    out=[]
    for p in paras:
        if not sel(p[0][0]): continue
        out.append([cls(w[col]) if -len(w)<=col<len(w) else None for r,w in p[1:]])
    return out
def pairs(S,lag=1): return [(a,b) for s in S for a,b in zip(s,s[lag:]) if a and b]
def stat(P):
    cs=lambda x:x in('ch','sh')
    q=[b for a,b in P if a=='qo'];n=[b for a,b in P if a!='qo']
    a,b=sum(map(cs,q)),sum(map(cs,n))
    return dict(N=len(P),qocs=a,cs=a+b,p1=round(100*a/max(1,len(q)),1),p2=round(100*b/max(1,len(n)),1),qoqo=sum(x==y=='qo' for x,y in P),oo=sum(x==y=='o' for x,y in P),oqo=sum((x,y)==('o','qo') for x,y in P),cscs=sum(cs(x) and cs(y) for x,y in P))
def perm(S,n=2000,seed=7):
    rng=random.Random(seed);obs=stat(pairs(S));acc=collections.defaultdict(list)
    for _ in range(n):
        T=[]
        for s in S:
            v=[x for x in s if x];rng.shuffle(v);it=iter(v);T.append([next(it) if x else None for x in s])
        t=stat(pairs(T))
        for k in('qocs','qoqo','oo','oqo','cscs'):acc[k].append(t[k])
    print(obs)
    for k,v in acc.items():
        m=sum(v)/n;sd=math.sqrt(sum((x-m)**2 for x in v)/n)
        hi=(1+sum(x>=obs[k] for x in v))/(n+1); lo=(1+sum(x<=obs[k] for x in v))/(n+1)
        print('  ',k,obs[k],'null %.1f sd %.1f z %.2f p %.4f'%(m,sd,(obs[k]-m)/sd,min(hi,lo)))
H=K[4]
for name,sel in(('all hands 1235',lambda r:r[H] in'1235' and r[H]),('hand1',lambda r:r[H]=='1'),('hand2',lambda r:r[H]=='2'),('hand3',lambda r:r[H]=='3')):
    print('==',name);perm(seqs(sel))
print('hands',collections.Counter(p[0][0][H] for p in paras))
A=lambda r:r[H] in'1235' and r[H]
for c in(1,2,-1): print('col',c,stat(pairs(seqs(A,c))))
print('lag2',stat(pairs(seqs(A),2)))
