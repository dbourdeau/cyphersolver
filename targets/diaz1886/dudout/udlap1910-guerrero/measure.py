"""usage: python3 -I -B measure.py count|control|measure values_1910.tsv KEY_FROZEN.tsv groups.txt clear_runs.txt
groups.txt: "## piece", then the sheet in order: 4-digit groups; [clear words]; marks (1-3 digits, then letters or $); "." = lost digit; ? = doubtful.
clear_runs.txt: piece<TAB>run<TAB>clear. word|lemma = accepted base form; word=alt = accepted other writing."""
import json,random,re,sys,unicodedata
SEED=19101119; N=200; WMAX=14; TOL=3
KINDS=('syl','word','plural','state_special')
BANDS=((1856,2068,1706),(2151,2157,1716),(7272,7891,1835))
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('~',''))
    return re.sub('[^a-z]','',s)
def direct(p):
    T={}
    for l in open(p,encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if c[0]=='GRO': T[int(c[1].rstrip('?'))]=tuple(sorted({norm(x) for x in (c[2],c[4]) if norm(x)}))
    return T
def steps(p):
    T={}
    for l in open(p,encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if c[0].isdigit() and c[2] in KINDS:
            for a,b,k in BANDS:
                if a<=int(c[0])+k<=b: T[int(c[0])+k]=(norm(c[1]),)
    return T
def groups(p):
    F={};cur=None;new=True
    for l in open(p,encoding='utf-8'):
        l=l.strip()
        if l.startswith('## '): cur=l[3:].strip();F[cur]=[];new=True;continue
        if not l or l[0]=='#': continue
        for t in re.findall(r'\[[^\]]*\]|\S+',l):
            if t[0]=='[': new=True;continue
            u=t.rstrip('?')
            if re.fullmatch(r'[\d.]{4}',u):
                if new: F[cur].append([]);new=False
                F[cur][-1].append(int(u) if u.isdigit() else -1)
            elif not re.fullmatch(r'\d{1,3}[a-z$]*',u): raise SystemExit('bad token '+t)
    return F
def clears(p):
    R={}
    for l in open(p,encoding='utf-8'):
        if l[0]=='#' or not l.strip(): continue
        f,_,t=l.rstrip('\n').split('\t'); s='';alt={}
        for w in t.split():
            q=[norm(x) for x in re.split(r'[|=]',w)]
            for a in q[1:]: alt.setdefault(len(s),[]).append((a,len(q[0])))
            s+=q[0]
        R.setdefault(f,[]).append((s,alt))
    return R
def spots(v,run):
    s,alt=run
    e={(k,k+len(a)) for a in v for k in range(len(s)) if s.startswith(a,k)}
    return sorted(e|{(k,k+n) for k in alt for a,n in alt[k] if a in v})
def chain(vals,run):
    """matched groups minus jumps, best chain. Between two matched groups with k groups between them the clear has k-TOL to WMAX*k+TOL letters; any other gap is a jump (cost 1)."""
    M=[(-1,0,0,())]  # index, end, net, matched
    for i,v in enumerate(vals):
        new=[]
        for a,b in spots(v,run) if v else ():
            best=None
            for j,e,n,got in M:
                if a<e: continue
                k=i-j-1; x=n+1-(not k-TOL<=a-e<=WMAX*k+TOL if k else a-e>TOL)
                if best is None or x>best[0]: best=(x,got+(i,))
            if best: new.append((i,b,*best))
        M+=new
    return max(M,key=lambda m:m[2])[2:]
def score(T,runs,clear):
    net=ev=0;d=[]
    for g,c in zip(runs,clear):
        v=[T.get(x) for x in g]; n,got=chain(v,c); net+=n; ev+=sum(map(bool,v))
        d+=[(x,'/'.join(v[i]) if v[i] else '-',i in got) for i,x in enumerate(g)]
    return net,ev,d
def shuffled(runs,r):
    x=[a for g in runs for a in g]; r.shuffle(x); it=iter(x)
    return [[next(it) for _ in g] for g in runs]
def main():
    mode=sys.argv[1]; TT={'direct':direct(sys.argv[2]),'steps':steps(sys.argv[3])}; F=groups(sys.argv[4])
    if mode!='count':
        R=clears(sys.argv[5])
        for f in R:
            if len(R[f])!=len(F[f]): raise SystemExit(f'runs differ {f} {len(F[f])} {len(R[f])}')
    for name,T in TT.items():
        for f,runs in F.items():
            al=[x for g in runs for x in g]; ev=[x for x in al if x in T]
            o={'table':name,'piece':f,'groups':len(al),'runs':len(runs),'valued':len(ev),'distinct_valued':len(set(ev))}
            if mode!='count' and ev and f in R:
                r=random.Random(SEED); w=sorted(score(T,shuffled(runs,r),R[f])[0]/len(ev) for _ in range(N))
                o.update(best_of_200=round(w[-1],4),median_of_200=round(w[N//2],4))
                if mode=='measure':
                    n,e,d=score(T,runs,R[f]); S=n/e
                    o.update(net=n,S=round(S,4),power=e>=12,reached=e>=12 and S>=.85 and S>=w[-1]+.30)
            print(json.dumps(o))
            if mode=='measure' and ev and f in R: print('  ',' '.join(f"{g}={v}{'+' if m else ''}" for g,v,m in d))
if __name__=='__main__': main()
