"""One measurement. usage: python3 -I -B mesure.py MODE table_slp.tsv groups.txt clear_runs.txt
MODE = recouvrement | pouvoir (shuffled tables ONLY) | mesure      (after mesure.py of PR #5705)
groups.txt: "## folio", sheet lines; clear words in [ ]; 4-digit groups, ? = doubtful but counted; x = a group with an unreadable digit;
  any other number is a mark, written m:..., copied and never counted.
All groups of the folio form ONE run. Words of the extract that the sheet gives in clear are dropped by the script.
The clear at hand is an extract with a gap: COMPLETE is False, so no verdict is possible, whatever the numbers."""
import json,random,re,sys,unicodedata
SEED=19100620; N=200; MIN=12; COMPLETE=False
def norm(s): return re.sub('[^a-z]','',unicodedata.normalize('NFD',s.lower()))
def table(p):
    T={}
    for l in list(open(p,encoding='utf-8'))[1:]:
        c=l.rstrip('\n').split('\t'); T[int(c[0])]=(c[1],c[2],c[5]=='yes')
    return T
def groups(p):
    F={};C={};cur=None
    for l in open(p,encoding='utf-8'):
        l=l.strip()
        if l.startswith('## '): cur=l[3:].strip();F[cur]=[];C[cur]=set();continue
        if not l or l[0]=='#': continue
        for t in re.findall(r'\[[^\]]*\]|\S+',l):
            if t[0]=='[': C[cur]|={norm(w) for w in t[1:-1].split()};continue
            if t.startswith('m:'): continue
            if t!='x' and not re.fullmatch(r'\d{4}\??',t): raise SystemExit('bad token '+t)
            F[cur].append(None if t=='x' else int(t.rstrip('?')))
    return F,C
def clears(p,C):
    R={}
    for l in open(p,encoding='utf-8'):
        if l[0]=='#' or not l.strip(): continue
        f,t=l.rstrip('\n').split('\t'); s='';alt={}
        for w in t.split():
            if w=='...': s+='#';continue
            q=[norm(x) for x in w.split('|')]
            if set(q)&C[f]: s+='#';continue
            for a in q[1:]: alt.setdefault(len(s),[]).append((a,len(q[0])))
            s+=q[0]
        R[f]=(s,alt)
    return R
def chain(vals,run):
    """most groups matched, in order, without overlap (as in PR #5680); '#' never matches"""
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
    return max(best.values(),key=len)
def main():
    mode=sys.argv[1];T=table(sys.argv[2]);F,C=groups(sys.argv[3])
    for f,g in F.items(): print(json.dumps({'folio':f,'groups':len(g),'with_value':sum(x in T for x in g),'of_which_seen_in_1910_pairs':sum(x in T and T[x][2] for x in g),'different_with_value':len({x for x in g if x in T})}))
    if mode=='recouvrement': return
    R=clears(sys.argv[4],C); r=random.Random(SEED);W=[]
    for _ in range(N):
        k={}
        for kd in sorted({v[1] for v in T.values()}):
            c=sorted(x for x in T if T[x][1]==kd);v=[T[x] for x in c];r.shuffle(v);k.update(zip(c,v))
        W.append(k)
    for f in R:
        g=F[f]; ev=sum(x in T for x in g); val=lambda K:[K[x][0] if x in K else '' for x in g]
        w=[len(chain(val(k),R[f])) for k in W]
        o={'folio':f,'clear_used':R[f][0],'with_value':ev,'best_of_200':max(w),'mean_of_200':round(sum(w)/N,3),'complete_clear':COMPLETE,'enough':ev>=MIN}
        if mode=='mesure':
            v=val(T);m=chain(v,R[f]);S=len(m)/ev if ev else 0;S0=max(w)/ev if ev else 0
            o.update(found_in_extract=len(m),share_of_with_value=round(S,4),shuffles_as_good=sum(x>=len(m) for x in w),
                verdict='no verdict' if not COMPLETE or ev<MIN or S0+.30>1 else 'met' if S>=.85 and S>=S0+.30 else 'not met')
        print(json.dumps(o))
        if mode=='mesure': print(' '.join(f"{x or 'x'}={v[i] or '-'}{'+' if i in m else ''}" for i,x in enumerate(g)))
if __name__=='__main__': main()
