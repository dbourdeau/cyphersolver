# Clave "Damasco" — tentative 3 : polyalphabétique additif (Vigenère/Beaufort numérique mod 27), période choisie par IC. Python pur. Usage : python3 -I damasco3.py run
import sys,json,random
sys.path.insert(0,'/Users/bdudout/Documents/cypher/dechiffrements-europe/clave-damasco-10815')
import damasco as d
from collections import Counter
SP27=[ord(c)-97 for c in 'abcdefghijklmnnopqrstuvwxyz']  # 27 positions a..n, ñ(=n), o..z
SEED_HOLD=20261218; N_WIT=200; RESTARTS=5
def ic_cols(segs,p):
    cols=[[] for _ in range(p)]
    for s in segs:
        for i,v in enumerate(s): cols[i%p].append(v)
    tot=0;n=0
    for c in cols:
        if len(c)>1:
            k=Counter(c); tot+=sum(x*(x-1) for x in k.values()); n+=len(c)*(len(c)-1)
    return tot/n
def best_period(segs): return max(range(2,13),key=lambda p:ic_cols(segs,p))
def tables():
    # variante 0 : lettre=(s-k) mod 27 ; variante 1 (Beaufort) : lettre=(k-s) mod 27
    return [[[SP27[(si-k)%27] for k in range(27)] for si in range(27)],[[SP27[(k-si)%27] for k in range(27)] for si in range(27)]]
def wins(segs,p):
    W=[]
    for s in segs:
        idx=[v-10 for v in s]
        for j in range(3,len(idx)): W.append((idx[j-3],idx[j-2],idx[j-1],idx[j],(j-3)%p,(j-2)%p,(j-1)%p,j%p))
    return W
def score(L,W,tb,k):
    t=0.0
    for a,b,c,e,pa,pb,pc,pe in W:
        t+=L[((tb[a][k[pa]]*26+tb[b][k[pb]])*26+tb[c][k[pc]])*26+tb[e][k[pe]]]
    return t
def search(L,segs,p,rng):
    W=wins(segs,p); best=(-1e18,None,None)
    for var,tb in enumerate(tables()):
        for r in range(RESTARTS):
            k=[rng.randrange(27) for _ in range(p)]; cur=score(L,W,tb,k); imp=True
            while imp:
                imp=False
                for col in range(p):
                    old=k[col]
                    for sh in range(27):
                        if sh==old: continue
                        k[col]=sh; sc=score(L,W,tb,k)
                        if sc>cur+1e-9: cur=sc; old=sh; imp=True
                        else: k[col]=old
            if cur>best[0]: best=(cur,var,k[:])
    return best
def evaluate(L,segs,p,var,k):
    tb=tables()[var]; W=wins(segs,p); return score(L,W,tb,k)/len(W)
if __name__=='__main__':
    L,nq=d.build_lm(); segs,_=d.parse()
    p=best_period(segs); print('periode retenue par IC (2..12, redemarrage par segment) :',p,'IC %.4f'%ic_cols(segs,p),flush=True)
    ids=list(range(len(segs))); rng=random.Random(SEED_HOLD); held=sorted(rng.sample(ids,round(len(ids)/3))); train=[i for i in ids if i not in held]
    json.dump({'held':held,'train':train,'p':p},open(d.HERE+'tirage3.json','w'))
    T=[segs[i] for i in train]; H=[segs[i] for i in held]
    sc,var,k=search(L,T,p,random.Random(1))
    real=evaluate(L,H,p,var,k); trs=evaluate(L,T,p,var,k)
    print('REEL : variante',var,'cle',k,'train %.3f held %.3f'%(trs,real),flush=True)
    wit=[]
    for w in range(N_WIT):
        r=random.Random(9000+w); allv=[v for sg in segs for v in sg]; r.shuffle(allv); S=[];i=0
        for sg in segs: S.append(allv[i:i+len(sg)]); i+=len(sg)
        pw=best_period(S); Ts=[S[i] for i in train]; Hs=[S[i] for i in held]
        s2,v2,k2=search(L,Ts,pw,r); wit.append(evaluate(L,Hs,pw,v2,k2))
        if w%20==19: print('temoins',w+1,'max',round(max(wit),3),flush=True)
    print('TEMOINS : max %.3f moyenne %.3f min %.3f ; >= reel : %d/200'%(max(wit),sum(wit)/200,min(wit),sum(1 for x in wit if x>=real)))
    ok= real>=-3.2 and real>max(wit)+0.5
    print('RESULTAT:','SUCCES' if ok else 'ECHEC')
    json.dump({'p':p,'var':var,'key':k,'real_held':real,'witnesses':wit,'ok':ok},open(d.HERE+'resultat-mesure3.json','w'))
