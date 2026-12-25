"""control.py: mechanical count (no hand judgements) under the frozen run rule, with or without the rules declared after decoding
(clarifications 3, 6, 9: Berghman's g/q and curled-capital alternatives; 10: the {f} before Elmina as cipher), for any key.
Word test as in the count: lexicon (tiers.LEX) or equal to the clerk's word. Split second halves (X in the judgements) are skipped.
usage: python3 control.py real            -> counts per group for BEST/AMEN, with and without the rules
       python3 control.py random N SEED   -> N random 4-shift keys (shifts 1..24, not the real one), counts per group, both modes"""
import sys,re,os,glob,random,json
sys.path.insert(0,'code')
import decode
from tiers import alts,prep,LEX,nlet
from decode import runs,A
def simp(x): return re.sub(r'[^a-z]','',x.lower().replace('ij','y').replace('j','i'))
def dec(w,ph,K):
    o='';k=ph
    for c in decode.norm(w):
        if c in A: o+=A[(A.index(c)-K[k%4])%25]; k+=1
        elif c=='?': o+='?'; k+=1
        else: o+=c
    return o
def bh(t):
    def f(m):
        w=m.group(1)
        w=re.sub(r'(^|\(|\|)([ITFSJCEGKLZ])(?![\]|])',lambda m:m.group(1)+'[itfscegklz]',w)
        w=re.sub(r'\[[^\]]*\]|[gq]',lambda n: n.group(0) if (n.group(0)[0]=='[' and not set(n.group(0))&set('gq')) else ('[gq]' if len(n.group(0))==1 else '['+''.join(dict.fromkeys(n.group(0).strip('[]')+'gq'))+']'),w)
        return '{'+w+'}'
    return re.sub(r'\{([^}]*)\}',f,t)
def load(rules):
    docs={}
    X={}
    for l in open('reading/JUDGEMENTS.tsv'):
        c=l.rstrip('\n').split('\t')
        if len(c)>2 and c[2]=='X': X.setdefault(c[0],set()).add(int(c[1]))
    for f in glob.glob('reading/R_*.tsv'):
        id=f[10:-4]
        src=[p for p in (f'settled/M3_{id}.txt',f'settled/M_{id}.txt',f'settled/S_{id}.txt') if os.path.exists(p)][0]
        if id=='S1803': src='settled/M3_S1803f.txt'
        t=prep(open(src).read()); gl=[]
        for l in open(src):
            if l.startswith('^ glosses: '): gl+=l[11:].rstrip('\n').split(' | ')
        if id.startswith(('98A','B0')):
            if rules: t=bh(t)
            else: t=t.replace('{f}',' f ')   # rule 10 off: the f is clear text again
        R=runs(t)
        docs[id]=(R,gl,X.get(id,set()))
    return docs
def count(docs,K,KA):
    res={}
    for id,(R,gl,X) in docs.items():
        key=KA if id=='S1803' else K
        n=read=0; i=0
        for r in R:
            paths=[(0,0,[])]
            for w in r:
                As=alts(w); nxt=[]
                for sc,ph,ch in paths:
                    for a in As:
                        o=dec(a,ph,key); nxt.append((sc+(o in LEX and len(o)>1)+0.5*(o in LEX and len(o)==1),ph+nlet(a),ch+[o]))
                nxt.sort(key=lambda x:-x[0]); seen=set(); paths=[]
                for p in nxt:
                    k=(p[1]%4,tuple(p[2][-2:]))
                    if k in seen: continue
                    seen.add(k); paths.append(p)
                    if len(paths)>=60: break
            for o in paths[0][2]:
                i+=1
                if i in X: continue
                g=gl[i-1] if i-1<len(gl) and id.startswith('98A') else ''
                n+=1; read+= (o in LEX) or (bool(g) and g!='=' and len(simp(g))>1 and simp(o)==simp(g))
        res[id]=(n,read)
    return res
def groups(res):
    G={'council':[0,0],'Berghman':[0,0],'Berranger':[0,0]}
    for id,(n,r) in res.items():
        g='council' if id.startswith('C') else ('Berranger' if id=='S1803' else 'Berghman'); G[g][0]+=n; G[g][1]+=r
    G['all']=[sum(v[0] for v in G.values()),sum(v[1] for v in list(G.values())[:3])]
    return G
if __name__=='__main__':
    BEST=(2,5,18,19); AMEN=(1,12,5,13)
    if sys.argv[1]=='real':
        for rules in (True,False):
            print('rules on' if rules else 'rules off', groups(count(load(rules),BEST,AMEN)))
    else:
        N,seed=int(sys.argv[2]),int(sys.argv[3]); rnd=random.Random(seed); D={r:load(r) for r in (True,False)}
        for _ in range(N):
            K=tuple(rnd.randint(1,24) for _ in range(4))
            if K in (BEST,AMEN): continue
            out={('on' if r else 'off'):groups(count(D[r],K,K)) for r in (True,False)}
            print(json.dumps({'key':K,**out}),flush=True)
