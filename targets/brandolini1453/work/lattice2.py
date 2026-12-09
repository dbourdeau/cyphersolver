# Lattice decode: ambiguous tokens take one of a small set of letters; beam search with a 5-gram LM.
import sys,json,random,re
sys.path.insert(0,'<repo>')
from lang import lm
M=lm.load('it-cinquecento',order=5,spaces=False)
A=M.alpha; IDX={c:i for i,c in enumerate(A)}; NA=len(A)
def _logp(ctx,ch):
    if len(ctx)<4 or ch not in IDX: return -3.0
    i=0
    for c in ctx[-4:]+ch: i=i*NA+IDX.get(c,0)
    return float(M.lp[i])
M.logp=_logp
K=json.load(open(sys.argv[1] if sys.argv[1].endswith('.json') else 'key_h8.json'))
AMB={'t':['o','i','a'],'+':['a','o','i'],'p':['l','u'],'E':['f','t'],'e':['t','f'],'q':['e','i','m'],'o':['a','u'],'4':['i','m'],'h':['m','i'],'1':['c','h'],'r':['b','a'],'L':['r','h'],'D1':['a','t',''],'3':['g','m'],'y':['u','q'],'d':['e','o']}
def opts(x):
    if x in AMB: return AMB[x]
    v=K.get(x,'?')
    return [v] if v not in ('?',) else ['']
def norm(s): return s.replace('v','u').replace('j','i')
def lp(ctx,s):
    t=0.0
    for ch in s:
        t+=M.logp(ctx[-(M.order-1):],ch) if hasattr(M,'logp') else 0; ctx+=ch
    return t,ctx
def decode(toks,beam=60):
    B=[(0.0,'')]
    for x in toks:
        nb={}
        for sc,s in B:
            for o in opts(x):
                o=norm(o); ctx=s[-4:]; t=0.0
                for ch in o:
                    t+=M.logp(ctx,ch); ctx=(ctx+ch)[-4:]
                ns=s+o; v=sc+t
                if ns[-6:] not in nb or nb[ns[-6:]][0]<v: nb[ns[-6:]]=(v,ns)
        B=sorted(nb.values(),reverse=True)[:beam]
    return B[0][1]
if __name__=='__main__':
    out=[]
    for f in [a for a in sys.argv[1:] if not a.endswith('.json')]:
        L=[[x for x in l.split() if not x.startswith('%') and x!='|'] for l in open(f)]
        out=[decode(t) for t in L if t]
        open('lat2_'+f,'w').write('\n'.join(out)+'\n')
