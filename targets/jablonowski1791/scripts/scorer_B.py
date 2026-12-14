"""scorer_B: agreement of a key with a period decipherment (gloss) for System B (Zablocki earlier code as used by Jablonowski).
Written 3 Dec 2026 BEFORE the held-out pages were transcribed. Run: python3 -I scorer_B.py KEY.tsv TX.txt OUTPREFIX [--controls]
TX.txt in tx/ format (P/G/C/X lines); the clear text is the G lines of the file joined; the cipher is the C lines (X lines ignored).
Scored groups: every C group except punctuation codes 70, 75, 78 and the null range 776-999. A group with '?' has no value.
Classes: SP (status S or P) and SPT (S, P or T). Variants: all values; long values only (value >= 3 letters; shorter ones left out of numerator and denominator).
Alignment: monotone; a group is a HIT when its value equals the clear stream at its aligned place; the alignment maximises matched letters, then hits.
R = hits / scored groups. Controls (--controls): 5000 key shuffles (values permuted among codes of the same status) and 5000 ciphertext
shuffles (order of the scored groups permuted), each at seeds 20261112 and 7; rank = 1 + number of shuffles scoring >= the real figure."""
import sys, re, unicodedata, random, json
import numpy as np
def norm(t):
    t=unicodedata.normalize('NFD',t.lower()); t=''.join(c for c in t if not unicodedata.combining(c))
    return re.sub(r'[^a-z]','',t.replace('œ','oe'))
def load_key(p):
    k={}
    for l in open(p,encoding='utf-8'):
        r=l.rstrip('\n').split('\t')
        if r[0]=='code' or len(r)<3: continue
        k[r[0]]=(norm(r[1]),r[2])
    return k
def load_tx(p):
    g=[];c=[]
    for l in open(p,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('G ') and not l.startswith('G (no gloss'): g.append(l[2:])
        elif l.startswith('C '): c+= [x for x in l[2:].split() if x not in ('-','--')]
    return norm(' '.join(g)), c
def scored(c):
    out=[]
    for t in c:
        b=int(re.sub(r'[^0-9].*','',t))
        if b in (70,75,78) or 776<=b<=999: continue
        out.append(t)
    return out
def values(groups,key,cls,minlen):
    v=[]
    for t in groups:
        if '?' in t: v.append(None); continue
        e=key.get(t)
        if e and e[0] and e[1] in cls: v.append(e[0])
        else: v.append(None)
    if minlen>1: return [x for x in v if x is None or len(x)>=minlen]
    return v
def dp(vals,clear):
    m=len(clear); f=np.zeros(m+1,dtype=np.int64); hits=0
    occ={}
    for v in set(x for x in vals if x):
        e=[];i=clear.find(v)
        while i!=-1: e.append(i+len(v)); i=clear.find(v,i+1)
        occ[v]=np.array(e,dtype=np.int64)
    for v in vals:
        if not v: continue
        e=occ[v]
        if len(e):
            g=f.copy(); cand=f[e-len(v)]+len(v)*1000+1
            np.maximum.at(g,e,cand); f=np.maximum.accumulate(g)
    best=int(f[-1]); return best%1000, best//1000
def figure(key,groups,clear,cls,minlen):
    v=values(groups,key,cls,minlen); h,ch=dp(v,clear); n=len(v)
    return h,n,ch
def main():
    kp,tp,outp=sys.argv[1:4]; ctrl='--controls' in sys.argv
    key=load_key(kp); clear,c=load_tx(tp); g=scored(c)
    res={'key':kp,'tx':tp,'clear_letters':len(clear),'groups_all':len(c),'groups_scored':len(g)}
    for cls in ('SP','SPT'):
        for ml in (1,3):
            h,n,ch=figure(key,g,clear,cls,ml); res[f'{cls}_min{ml}']={'hits':h,'scored':n,'R':round(h/n,4) if n else None,'matched_letters':ch}
    # ledger
    v=values(g,key,'SPT',1)
    res['valued_SP']=sum(1 for t in g if key.get(t) and key[t][1] in 'SP' and key[t][0] and '?' not in t)
    if ctrl:
        stat={};
        for st in 'SPTN': stat[st]=[c_ for c_,(vv,s) in key.items() if s==st]
        for seed in (20261112,7):
            rk=random.Random(seed); kr=[];cr=[]
            real=res['SP_min1']['hits']
            for _ in range(5000):
                k2=dict(key)
                for st in 'SPT':
                    codes=stat[st]; vals=[key[x][0] for x in codes]; rk.shuffle(vals)
                    for x,vv in zip(codes,vals): k2[x]=(vv,st)
                kr.append(figure(k2,g,clear,'SP',1)[0])
            rc=random.Random(seed)
            for _ in range(5000):
                g2=list(g); rc.shuffle(g2); cr.append(figure(key,g2,clear,'SP',1)[0])
            res[f'controls_seed{seed}']={'real_hits':real,'key_shuffle_max':max(kr),'key_shuffle_mean':round(sum(kr)/len(kr),2),
               'key_rank':1+sum(1 for x in kr if x>=real),'cipher_shuffle_max':max(cr),'cipher_shuffle_mean':round(sum(cr)/len(cr),2),'cipher_rank':1+sum(1 for x in cr if x>=real)}
    json.dump(res,open(outp+'_score.json','w'),indent=1); print(json.dumps(res,indent=1))
main()
