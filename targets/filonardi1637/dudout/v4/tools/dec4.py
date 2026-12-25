# Clé v4 + décodeur. Construction : 92, 87, 174 seulement (188 jamais ouvert ici).
import sys,json,math
from al import *; from al2 import SEED,pp
sys.path.insert(0,MS+'/tools/v3')
from m3 import score,dd
from m4 import LM
V=dict(SEED); V.update({'78':'gli','83':'dal','225':'fatto','258':'tutto','344':'cardinaledietristain','750':'principessadimantoua','845':'regina','62':'men'})
for i in range(10): V['1%d'%i]=''
def build(by,excl=None):
    """compte les jetons ; code à 3 chiffres absent des lettres retenues -> exclu"""
    cnt=Counter()
    for L,d in by.items():
        if L==excl: continue
        for t,vs in d.items(): cnt[t]+=sum(vs.values())
    N=sum(cnt.values()); vals={t:v for t,v in V.items() if len(t)==2 or cnt[t]>0}
    return {'values':vals,'logfreq':{t:math.log((cnt[t]+.5)/N) for t in vals}}
def decode(raw,KEY,lm,lam=1.0,sk=9.0,sk1=6.0,unk=14.0,beam=60,pc=0.0):
    # pc : pénalité d'un code à 3 chiffres qui ne suit ni nul, ni code, ni petit mot entier
    OKP={'al','la','il','del','di','per','non','con','et','nel','dal','da','de','se','si','che','ne','in','a','e','o','l','d','','i'}
    K=KEY['values'];W=KEY['logfreq']; s='';p6=[];pv=False
    for c in raw:
        if c=='6': pv=True; continue
        s+=c;p6.append(pv);pv=False
    n=len(s); st=[dict() for _ in range(n+1)]; st[0]['^^',1]=(0.0,None)
    for i in range(n):
        for ctx,(sc,_) in sorted(st[i].items(),key=lambda x:-x[1][0])[:beam]:
            c=[(1,'?','',-(sk1 if s[i]=='1' else sk))]
            t=s[i:i+2]
            if len(t)==2: c.append((2,t,K.get(t,''),W[t] if t in K else -8.5))
            t=s[i:i+3]
            if len(t)==3:
                if t in K: c.append((3,t,K[t],W[t]))
                elif t[0]!='1': c.append((3,t+'!','',-unk))
            if s[i]=='2' and p6[i]: c.append((1,'62',K['62'],W['62']))
            for L,t,v,w in c:
                q,b=ctx;x=sc+w-(pc if (len(t)==3 and t in K and not b) else 0)
                nb=1 if (v=='' and L==2 and t[0]=='1') or (len(t)==3 and t in K) else (2 if b==1 and v in OKP else 0)
                for ch in v: x+=lam*lm.lp(q,ch); q=(q+ch)[-2:]
                q=(q,nb)
                if x>st[i+L].get(q,(-1e18,))[0]: st[i+L][q]=(x,(i,ctx,t,v))
    j=n;ctx=max(st[n],key=lambda c:st[n][c][0]);out=[]
    while st[j][ctx][1]:
        i,p,t,v=st[j][ctx][1]; out.append((t,v)); j,ctx=i,p
    return out[::-1]
def text(o): return ''.join(v for _,v in o)
if __name__=='__main__':
    by=json.load(open('alignement-v4.json')); P=list(pp()); L=['92','87','174']
    lms={x:LM([nw(p)[0] for n,_,p in P if n.split('.')[0]!=x]) for x in L}; keys={x:build(by,x) for x in L}
    for lam in (0.3,0.6):
      for sk in (9.,):
        for pc in (0.,2.,4.,6.):
            r=[]
            for x in L:
                S=T=0
                for n,c,p in P:
                    if n.split('.')[0]!=x: continue
                    ref=nw(p)[0]; r_=score(text(decode(c,keys[x],lms[x],lam,sk,6.,14.,60,pc)),ref); S+=r_*len(ref);T+=len(ref)
                r.append(S/T)
            print(lam,sk,pc,[round(z,3) for z in r],round(sum(r)/3,3),flush=True)
