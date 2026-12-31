"""The single run (PROTOCOL.md). Refuses to run twice. `calib` = same statistics on the published copy of 1416,153 only."""
import sys,datetime,difflib,pathlib; sys.path.insert(0,__file__.rsplit('/',1)[0])
from lib import *
import lib
SEED=20261231
def seven(t):
    if t is None: return None
    m=re.match(r"^[yj]([*:'^,;=~]*)$",t); return '7'+m[1] if m else t
def rows7(f): return [(a,[seven(t) for t in ts]) for a,ts in rows(f)]
LEX=None
def lexicon():
    """words of 3+ letters seen 3+ times in the Quijote, same normalisation as the letter model"""
    global LEX
    import unicodedata as u
    txt=(H/'depot/quijote.txt').read_text(encoding='utf-8',errors='replace')
    c=Counter(norm(w) for w in re.findall(r"[^\W\d_]+",txt)); LEX={w for w,n in c.items() if n>=3 and len(w)>=3}
def W(segs_):
    """share of the letters covered by words of 4+ letters, 3-letter words allowed as filler but not counted, best cut"""
    tot=cov=0
    for s in segs_:
        s=norm(s); n=len(s); b=[0]*(n+1)
        for i in range(1,n+1):
            b[i]=b[i-1]
            for l in range(4,min(i,16)+1):
                if s[i-l:i] in LEX and b[i-l]+l>b[i]: b[i]=b[i-l]+l
        tot+=n; cov+=b[n]
    return cov/max(tot,1)
nz=lambda x: norm(x).replace('z','c')
def pairs(A,B):
    """places where the two letters have different signs between equal neighbours; alignment on the signs only, no key"""
    a=[t for _,ts in A for t in ts if t]; b=[t for _,ts in B for t in ts if t]
    sm=difflib.SequenceMatcher(None,a,b,False); o=sm.get_opcodes()
    eq=sum(j-i for op,i,j,k,l in o if op=='equal')
    return [(a[i:j],b[k:l]) for op,i,j,k,l in o if op=='replace' and j-i<=4 and l-k<=4],eq,len(a),len(b)
def M2(P,K):
    n=e=0
    for x,y in P:
        X=[dec(t,K) for t in x]; Y=[dec(t,K) for t in y]
        if None in X or None in Y: continue
        n+=1; e+=nz(''.join(X))==nz(''.join(Y))
    return e,n
tr=lambda x,k:int(x*10**k)/10**k
def one(nm,R,K,seed,N_=200):
    n,v=cover(R,K); s,l,d=stat(R,K,'CV',N_,seed); w=W(segs(R,K)); rng=random.Random(seed+1)
    cw=[W(segs(R,ctrl(K,k,rng))) for k in 'CV' for _ in range(N_)]
    return dict(n=n,v=v/max(n,1),s=s,l=l,d=d,w=w,cw=max(cw),abw=sum(x>=w for x in cw))
def show_(nm,r):
    o=[f"{nm}: signs {r['n']} valued {tr(100*r['v'],1)} % letters {r['l']} score {r['s']:.3f} word cover {tr(100*r['w'],1)} % (best control {tr(100*r['cw'],1)} %, at or above {r['abw']})"]
    for k in 'CV': d=r['d'][k]; o.append(f"    {k}: best control {d['max']:.3f} gap {d['gap']:.3f} z {tr(d['z'],2)} at or above the key {d['above']}")
    return o
def ok(r): c,w=r['d']['C'],r['d']['V']; return r['n']>=300 and r['v']>=.8 and c['above']==0 and w['above']==0 and c['z']>=4 and w['gap']>=.3 and r['abw']==0 and r['w']-r['cw']>=.10
def main():
    P=H/'MEASURE.txt'; assert not P.exists(),'already measured'
    model(); lexicon(); out=[f'run {datetime.datetime.now():%Y-%m-%d %H:%M:%S}']; RR={}
    for L in ('171','172'):
        R=RR[L]=[r for q in 'abc' for r in rows7(H/f'copies/final/{L}{q}.txt')]
        r=one(L,R,K0,SEED); out+=show_(f'{L} K0 (decides)',r); out.append(f"    => {'PASS' if ok(r) else 'FAIL'}")
        out+=show_(f'{L} K1 (descriptive)',one(L,R,K1,SEED))
    P_,eq,na,nb=pairs(RR['171'],RR['172']); e,n=M2(P_,K1); rng=random.Random(SEED+2)
    c=[]
    for k in 'CLV':
        for _ in range(200): a,b=M2(P_,ctrl(K1,k,rng)); c.append((k,a/max(b,1)))
    out.append(f"M2: signs {na} / {nb}, same sign {eq}; places with different signs {len(P_)}, both sides valued {n}, same value {e} ({tr(100*e/max(n,1),1)} %)")
    for k in 'CLV': x=[b for a,b in c if a==k]; out.append(f"    {k}: best control {tr(100*max(x),1)} % mean {tr(100*st.mean(x),1)} % at or above {sum(q>=e/max(n,1) for q in x)}")
    cl=[b for a,b in c if a in 'CL']; good=n>=20 and e/n>=.6 and max(cl)<e/n
    out.append(f"    => {'PASS' if good else 'FAIL'}")
    P.write_text('\n'.join(out)+'\n'); print('\n'.join(out))
if __name__=='__main__':
    if sys.argv[1:2]==['calib']:
        model(); lexicon(); R=[r for q in sys.argv[2:] for r in rows7(q)]
        print('\n'.join(show_('153 K0',one('153',R,K0,SEED))+show_('153 K1',one('153',R,K1,SEED))))
    else: main()
