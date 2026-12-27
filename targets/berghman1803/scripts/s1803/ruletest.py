"""ruletest.py: does one simple rule explain the writer's key slips? Exact DP over key phase, word by word, per line.
Rules: R0 single run; R3 restart at key letter 1 at each line start; R1 running key, may restart at key letter 1 at any word start (penalty lam);
R2 any phase at any word start (penalty lam). Score = lexicon words of 2+ letters (berghman1803 lexicon policy, clarification 7); 1-letter words 0.
Lines are decoded independently with a free starting phase (except R3), so true and random keys are treated alike.
usage: ruletest.py SOURCE_FILE [NRANDOM] [SEED]"""
import sys,re,itertools,random,json
B=''
A='abcdefghiklmnopqrstuvwxyz'
_F={l.split('\t')[0]:int(l.split('\t')[1]) for l in open('scripts/lexicon.txt')}
_SHORT=set(open('scripts/short_words.txt').read().split())
_EXTRA=set(open('scripts/lexicon_extra.txt').read().split())
LEX={w for w,f in _F.items() if (len(w)<=3 and w in _SHORT) or (4<=len(w)<=5 and f>=5) or (len(w)>=6 and f>=3)}|_EXTRA|_SHORT
import os
if os.environ.get('NAMES','1')=='1': LEX|=set([w for l in open('scripts/s1803_names_forms.txt') if not l.startswith('#') for w in l.split()])
def expand(tok):
    tok=tok.strip('{}'); outs=[]
    for a in (tok[1:-1].split('|') if tok.startswith('(') else [tok]):
        parts=re.findall(r'\[[^\]]+\]|.',a)
        for c in itertools.product(*[list(p[1:-1]) if p.startswith('[') else [p] for p in parts]): outs.append(''.join(c).lower().replace('j','i'))
    return sorted(set(outs))
def dec(w,ph,K):
    return ''.join(A[(A.index(c)-K[(ph+i)%4])%25] for i,c in enumerate(w))
def load(path):
    L=[]
    for l in open(path):
        if l.startswith('#') or not l.strip(): continue
        L.append([expand(t) for t in re.findall(r'\{[^}]*\}',l)])
    return L
def line_best(words,K,rule,lam,start=None):
    # dp over phase at word start; returns (score, restarts, path)
    INF=-1e9
    st={p:(0.0,0,[]) for p in range(4)} if start is None else {start:(0.0,0,[])}
    if rule=='R3': st={0:(0.0,0,[])}
    for wi,alts in enumerate(words):
        cand={}
        for p,(sc,nr,path) in st.items():
            opts=[(p,0)]
            if rule=='R1' and wi>0 and p!=0: opts.append((0,1))
            if rule=='R2' and wi>0: opts+= [(q,1) for q in range(4) if q!=p]
            for q,r in opts:
                for a in alts:
                    o=dec(a,q,K); g=1 if (len(o)>=2 and o in LEX) else 0
                    np=(q+len(a))%4; s=sc+g-lam*r
                    if np not in cand or s>cand[np][0]: cand[np]=(s,nr+r,path+[(a,q,o,g,r)])
        st=cand
    return max(st.values(),key=lambda x:x[0])
def words_read(L,lines,K,rule,lam):
    tot=0;paths={}
    for i in lines:
        sc,nr,path=line_best(L[i-1],K,rule,lam); tot+=sum(x[3] for x in path); paths[i]=path
    return tot,paths
AMEN=(1,12,5,13)
if __name__=='__main__':
    L=load(sys.argv[1]); N=int(sys.argv[2]) if len(sys.argv)>2 else 300; seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
    rng=random.Random(seed); keys=[]
    while len(keys)<N:
        k=tuple(rng.randrange(25) for _ in range(4))
        if k!=AMEN: keys.append(k)
    halves={'odd':[i for i in range(1,len(L)+1) if i%2],'even':[i for i in range(1,len(L)+1) if i%2==0]}
    configs=[('R0',0)]+[('R3',0)]+[('R1',l) for l in (0.5,1.0,1.5)]+[('R2',l) for l in (0.5,1.0,1.5)]
    res={}
    for h,lines in halves.items():
        for rule,lam in configs:
            t,_=words_read(L,lines,AMEN,rule,lam)
            rs=sorted(words_read(L,lines,k,rule,lam)[0] for k in keys)
            res[(h,rule,lam)]=(t,sum(rs)/N,rs[int(.95*N)],rs[-1],sum(r>=t for r in rs)/N)
            print(h,rule,lam,'true',t,'random mean %.1f p95 %d max %d  p=%.3f'%res[(h,rule,lam)][1:],flush=True)
    json.dump({'|'.join(map(str,k)):v for k,v in res.items()},open('words/S1803_slips/ruletest_'+sys.argv[1].split('/')[-1]+'.json','w'),indent=1)
