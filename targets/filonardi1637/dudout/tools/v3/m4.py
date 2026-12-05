# Décodeur v3 : flux continu, 6 nuls retirés sauf jeton spécial 62 (= men), jetons de 2 chiffres, codes à 3 chiffres,
# modèle de langue trigramme (λ = 1) appris sur les déchiffrements d'époque des pages de CONSTRUCTION seulement.
# decode4(digits,KEY,LM) -> liste de (lettre, provenance) ; provenance 'O' = valeur Opus (clé v2), 'F' = valeur Fable seule.
import os,sys,math,json
from collections import Counter
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','v2'))
from data import plain
LAMBDA=1.0; BEAM=40; SKIP=-8.0
RATIO=True  # 03/12 : log P(trigramme) − log P(unigramme) ; la forme brute poussait vers les nuls (voir LISEZMOI-v3)
class LM:
    def __init__(self,texts):
        self.u=Counter();self.b=Counter();self.t=Counter();self.c1=Counter();self.c2=Counter()
        for x in texts:
            x='^^'+x
            for i in range(2,len(x)):
                self.u[x[i]]+=1; self.b[x[i-1:i+1]]+=1; self.t[x[i-2:i+1]]+=1
                self.c1[x[i-1]]+=1; self.c2[x[i-2:i]]+=1
        self.N=sum(self.u.values()); self.V=27
    def lp(self,ctx,ch):
        pu=(self.u[ch]+0.5)/(self.N+0.5*self.V)
        pb=(self.b[ctx[-1:]+ch]+0.5*pu*self.V)/(self.c1[ctx[-1:]]+0.5*self.V)
        pt=(self.t[ctx[-2:]+ch]+0.5*pb*self.V)/(self.c2[ctx[-2:]]+0.5*self.V)
        return math.log(0.6*pt+0.3*pb+0.1*pu)-(math.log(pu) if RATIO else 0.0)
def construction_lm(B):
    T=[plain(os.path.join(B,'transcription','CLAIR-f93r-v1.txt'),'93r'),
       plain(os.path.join(B,'test-f87','CLAIR-f88r-v1.txt'),'88r'),
       plain(os.path.join(B,'construction-f174','CLAIR-f174v-v1.txt'),'174v')]
    return LM(T)
def prov(KEY,t,val):
    F=KEY['_meta'].get('fable',{}); toks=set(F.get('tokens',[])); old=F.get('v2_avant',{})
    if t not in toks: return ['O']*len(val)
    o=old.get(t)
    if o and val.startswith(o): return ['O']*len(o)+['F']*(len(val)-len(o))
    return ['F']*len(val)
def decode4(digits,KEY,lm,lam=LAMBDA):
    K=KEY['values'];N=KEY.get('nomen',{});SP=KEY.get('special',{});W=KEY['logfreq'];U=KEY['unseen'];U3=KEY.get('unseen3',-99.0)
    s=[];p6=[]; prev=False
    for c in digits:
        if c=='6': prev=True; continue
        s.append(c); p6.append(prev); prev=False
    s=''.join(s); n=len(s)
    # états : position -> {ctx: (score, backptr)}
    st=[dict() for _ in range(n+1)]; st[0]['^^']=(0.0,None)
    def push(j,ctx,sc,bp):
        if sc>st[j].get(ctx,(-1e18,))[0]: st[j][ctx]=(sc,bp)
    def emit(ctx,val,sc):
        for ch in val:
            sc+=lam*lm.lp(ctx,ch); ctx=(ctx+ch)[-2:]
        return ctx,sc
    for i in range(n):
        if not st[i]: continue
        items=sorted(st[i].items(),key=lambda x:-x[1][0])[:BEAM]
        for ctx,(sc,_) in items:
            push(i+1,ctx,sc+SKIP,(i,ctx,None,''))
            cand=[]
            if i+2<=n:
                t=s[i:i+2]; cand.append((2,t,K[t][0] if t in K else '',W.get(t,U)))
            if i+3<=n and s[i:i+3] in N:
                t=s[i:i+3]; cand.append((3,t,N[t][0],W.get(t,U3)))
            if s[i]=='2' and p6[i] and '62' in SP:
                cand.append((1,'62',SP['62'][0],W.get('62',U)))
            for L,t,val,w in cand:
                c2,sc2=emit(ctx,val,sc+w)
                push(i+L,c2,sc2,(i,ctx,t,val))
    j=n; ctx=max(st[n],key=lambda c:st[n][c][0]); out=[]
    while st[j][ctx][1] is not None:
        i,pc,t,val=st[j][ctx][1]
        if t: out.append((t,val))
        j,ctx=i,pc
    out.reverse()
    res=[]
    for t,val in out:
        for ch,pv in zip(val,prov(KEY,t,val)): res.append((ch,pv))
    return res,out
