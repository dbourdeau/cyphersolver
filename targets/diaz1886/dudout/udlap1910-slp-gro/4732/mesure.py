"""One measurement. usage: python3 -I -B mesure.py MODE table_slp.tsv groups.txt clear_runs.txt
MODE = recouvrement : how many groups have a value, folio by folio (no comparison with the clear)
MODE = pouvoir      : adds the 200 shuffled tables ONLY; the true score is not computed
MODE = mesure       : the measurement
groups.txt: "## folio", sheet lines; clear words in [ ]; 4-digit groups, ? = doubtful but counted; "x" = a group with an unreadable digit;
  every other number is a mark, written m:..., copied and never counted.
The groups between two passages in clear form one run. clear_runs.txt: folio<TAB>run<TAB>words; a|b = other accepted form of the same word."""
import json,random,re,sys,unicodedata
SEED=19101121; N=200; DECISIVE='2877'; MIN=12
def norm(s):
    s=unicodedata.normalize('NFD',s.lower()); return re.sub('[^a-z]','',s)
def table(p):
    T={}
    for l in list(open(p,encoding='utf-8'))[1:]:
        c=l.rstrip('\n').split('\t'); T[int(c[0])]=(c[1],c[2],c[5]=='yes')
    return T
def groups(p):
    F={};cur=None;new=True
    for l in open(p,encoding='utf-8'):
        l=l.strip()
        if l.startswith('## '): cur=l[3:].strip();F[cur]=[];new=True;continue
        if not l or l[0]=='#': continue
        for t in re.findall(r'\[[^\]]*\]|\S+',l):
            if t[0]=='[': new=True;continue
            if t.startswith('m:'): continue
            if t!='x' and not re.fullmatch(r'\d{4}\??',t): raise SystemExit('bad token '+t)
            if new: F[cur].append([]);new=False
            F[cur][-1].append(None if t=='x' else int(t.rstrip('?')))
    return F
def clears(p):
    R={}
    for l in open(p,encoding='utf-8'):
        if l[0]=='#' or not l.strip(): continue
        f,_,t=l.rstrip('\n').split('\t'); s='';alt={}
        for w in t.split():
            q=[norm(x) for x in w.split('|')]
            for a in q[1:]: alt.setdefault(len(s),[]).append((a,len(q[0])))
            s+=q[0]
        R.setdefault(f,[]).append((s,alt))
    return R
def chain(vals,run):
    """most groups matched, in order, without overlap (as in PR #5680)"""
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
def score(T,F,R):
    ok=ev=n=0;d=[]
    for g,run in zip(F,R):
        v=[T[x][0] if x in T else '' for x in g]; m=chain(v,run)
        for i,x in enumerate(g): n+=1;ev+=bool(v[i]);ok+=i in m;d.append((x,v[i],i in m))
    return ok,ev,n,d
def main():
    mode=sys.argv[1];T=table(sys.argv[2]);F=groups(sys.argv[3])
    cov={f:{'groups':sum(map(len,g)),'with_value':sum(x in T for r in g for x in r),'of_which_seen_in_1910_pairs':sum(x in T and T[x][2] for r in g for x in r),
            'different_with_value':len({x for r in g for x in r if x in T})} for f,g in F.items()}
    print(json.dumps(cov,indent=1))
    if mode=='recouvrement': return
    R=clears(sys.argv[4])
    for f in R:
        if len(F[f])!=len(R[f]): raise SystemExit(f'runs differ {f}: {len(F[f])} {len(R[f])}')
    r=random.Random(SEED);W=[]
    for _ in range(N):
        k={}
        for kd in sorted({v[1] for v in T.values()}):
            c=sorted(x for x in T if T[x][1]==kd);v=[T[x] for x in c];r.shuffle(v);k.update(zip(c,v))
        W.append(k)
    for f in R:
        w=[score(k,F[f],R[f]) for k in W]; ev=w[0][1]; best=max(x[0] for x in w); S0=best/ev if ev else 0
        o={'folio':f,'with_value':ev,'best_of_200':round(S0,4),'mean_of_200':round(sum(x[0] for x in w)/N/ev,4) if ev else 0,'power':ev>=MIN and S0+.30<=1}
        if mode=='mesure':
            ok,_,n,d=score(T,F[f],R[f]); S=ok/ev if ev else 0
            o.update(equal=ok,groups=n,S=round(S,4),strict=round(ok/n,4),met=bool(o['power'] and S>=.85 and S>=S0+.30) if f==DECISIVE else 'no verdict (control)')
            sn=[(m) for x,v,m in d if v and T[x][2]]; o['seen_numbers']=f'{sum(sn)}/{len(sn)}'; nw=[m for x,v,m in d if v and not T[x][2]]; o['numbers_new_in_1910']=f'{sum(nw)}/{len(nw)}'
        print(json.dumps(o))
        if mode=='mesure': print(' '.join(f"{x or 'x'}={v or '-'}{'+' if m else ''}" for x,v,m in d))
if __name__=='__main__': main()
