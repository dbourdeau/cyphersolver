"""T2. usage: python3 -I -B mesure.py KEY_FROZEN.tsv groups.txt clear_runs.txt
groups.txt: line "## folio", then sheet lines; clear words in [ ]; 4-digit groups; marks like 43$ or 25c; ? = doubtful."""
import json,random,re,sys,unicodedata
SEED=19101124; N=200; HEAD=12
SEEN={'SLP':{1156,1172,1268,1333,1395},'GRO':{1856,1901,1917}}
KINDS=('syl','word','plural','state_special')
def norm(s):
    s=unicodedata.normalize('NFD',s.lower().replace('~',''))
    return re.sub('[^a-z]','',s)
def load(p):
    K={};J={}
    for l in open(p,encoding='utf-8'):
        c=l.rstrip('\n').split('\t')
        if c[0].isdigit():
            if c[2] in KINDS: K[int(c[0])]=(norm(c[1]),c[2])
            elif c[2]=='conj': J[int(c[0])]=c[1]
    return K,J
def groups(p):
    F={};M=[];cur=None;new=True
    for l in open(p,encoding='utf-8'):
        l=l.strip()
        if l.startswith('## '): cur=l[3:].strip();F[cur]=[];new=True;continue
        if not l or l[0]=='#': continue
        for t in re.findall(r'\[[^\]]*\]|\S+',l):
            if t[0]=='[': new=True;continue
            u=t.rstrip('?')
            if re.fullmatch(r'\d{4}',u):
                if new: F[cur].append([]);new=False
                F[cur][-1].append(int(u))
            elif re.fullmatch(r'\d{1,2}[$c]',u): M.append((cur,u))
            else: raise SystemExit('bad token '+t)
    return F,M
def clears(p):
    R={}
    for l in open(p,encoding='utf-8'):
        if l[0]=='#' or not l.strip(): continue
        f,_,t=l.rstrip('\n').split('\t'); s='';alt={}
        for w in t.split():
            q=re.split(r'[|=]',w)
            for a in q[1:]: alt.setdefault(len(s),[]).append((a,len(q[0])))
            s+=q[0]
        R.setdefault(f,[]).append((s,alt))
    return R
def chain(vals,run):
    """most groups matched, in order, without overlap; returns the set of matched indices"""
    s,alt=run; best={0:()}
    for i,v in enumerate(vals):
        nb=dict(best)
        if v:
            for pos,got in best.items():
                e=[k+len(v) for k in range(pos,len(s)) if s.startswith(v,k)]
                e+=[k+n for k in alt if k>=pos for a,n in alt[k] if a==v]
                for x in e:
                    if x not in nb or len(nb[x])<len(got)+1: nb[x]=got+(i,)
        best=nb
    return set(max(best.values(),key=len))
def score(K,off,items,skip=frozenset(),lo=0,hi=10**9):
    ok=ev=n=0;j=0;d=[]
    for g,run in items:
        v=[K.get(x-off,('',))[0] for x in g]; m=chain(v,run)
        for i,x in enumerate(g):
            if lo<=j<hi and x not in skip:
                n+=1;ev+=bool(v[i]);ok+=i in m;d.append((x,v[i],i in m))
            j+=1
    return ok,ev,n,d
def fit(K,items,hi=10**9):
    nums=[x for g,_ in items for x in g]; best=(0,0)
    cand=sorted({x-k for x in nums for k in K if 0<=x-k<=9999})
    for o in cand:
        s=score(K,o,items,hi=hi)[0]
        if s>best[0]: best=(s,o)
    return best
def frac(a,b): return round(a/b,4) if b else 0.0
def main():
    K,J=load(sys.argv[1]);F,M=groups(sys.argv[2]);R=clears(sys.argv[3])
    for f in R:
        if len(F[f])!=len(R[f]): raise SystemExit('runs differ '+f)
    it={f:list(zip(F[f],R[f])) for f in R}
    am,ho,gr=it['2790'],it['4976']+it['5087'],it['3887']
    r=random.Random(SEED);T=[]
    for _ in range(N):
        k={}
        for kd in KINDS:
            c=[x for x in K if K[x][1]==kd];v=[K[x] for x in c];r.shuffle(v);k.update(zip(c,v))
        T.append(k)
    def block(k,detail=False):
        a,o=fit(k,am); b,p=fit(k,gr,HEAD)
        q={'heldout_4976_5087':score(k,o,ho),'heldout_unseen':score(k,o,ho,SEEN['SLP']),
           'rest_3887':score(k,p,gr,lo=HEAD),'rest_3887_unseen':score(k,p,gr,SEEN['GRO'],lo=HEAD)}
        return (a,o,b,p,score(k,o,am),score(k,p,gr,hi=HEAD)),q
    fr,q=block(K); W=[block(k)[1] for k in T]
    out={'offset_SLP':fr[1],'primer_2790':fr[4][:3],'offset_GRO':fr[3],'primer_3887':fr[5][:3],'table_rows':len(K)}
    for n,(ok,ev,al,d) in q.items():
        w=[frac(x[n][0],x[n][1]) for x in W]; ws=[frac(x[n][0],x[n][2]) for x in W]
        out[n]={'equal':ok,'valued':ev,'all':al,'S':frac(ok,ev),'best_of_200':max(w),'strict':frac(ok,al),'best_strict_of_200':max(ws),'most_equal_of_200':max(x[n][0] for x in W)}
    d=out['heldout_4976_5087']; out['power']=d['valued']>=10
    out['reached']=out['power'] and d['S']>=.85 and d['S']>=d['best_of_200']+.30
    print(json.dumps(out,indent=1)); print('marks',[(f,m,J.get(int(m[:-1]),'-')) for f,m in M])
    for nm,x in (('2790',fr[4][3]),('4976+5087',q['heldout_4976_5087'][3]),('3887 head',fr[5][3]),('3887 rest',q['rest_3887'][3])):
        print(nm,' '.join(f"{g}={v or '-'}{'+' if m else ''}" for g,v,m in x))
if __name__=='__main__': main()
