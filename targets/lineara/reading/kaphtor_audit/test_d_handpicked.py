from common import *
# Same freedom in Greek/Sumerian: per concept pick up to n dictionary words (no cap) that best fit the Linear A anchors
pats={'TOTAL':J.CONCEPT_PATTERNS['TOTAL'],'DEFICIT':J.CONCEPT_PATTERNS['DEFICIT'],'VESSEL_CUP':J.HARDENED_CONCEPT_PATTERNS['VESSEL'],'GRAIN':J.CONCEPT_PATTERNS['WHEAT']}
syn,cnt=J.extract_auto_synsets(T,SG,None,patterns=pats,unpooled_semitic=True,include_ba_semitic=True)
A=[(tuple(a.keys(w,ST)),c) for w,c in D.LINEAR_A_ANCHORS_STRICT]; size={'TOTAL':4,'DEFICIT':4,'VESSEL_CUP':6,'GRAIN':5}
sp=D.spell_synsets(T,SG)
def inv(w):return '-'.join(c+v.upper() for c,v in w)
class F: pass
def dscore(parsed,ent):
    cache={}
    def sc(w,c):
        if (w,c) not in cache:
            d=[min(D.cv_distance(w,f) for f in fs) for fs in ent[c]]
            m=max(-6*x for x in d); cache[w,c]=m+math.log(sum(math.exp(-6*x-m) for x in d)/len(d))
        return cache[w,c]
    obs=sum(sc(w,c) for w,c in parsed); rng=random.Random(1); null=[]
    S=list(D.CONSONANT_SERIES)
    for _ in range(10000):
        q=S[:]; rng.shuffle(q); m=dict(zip(S,q)); null.append(sum(sc(tuple((m.get(x,x),v) for x,v in w),c) for w,c in parsed))
    mu=sum(null)/1e4; sd=(sum((x-mu)**2 for x in null)/1e4)**.5
    return round(obs,2),round((obs-mu)/sd,2),(1+sum(x>=obs-1e-12 for x in null))/10001
for l in('semitic','greek','anatolian','hurrian'): print('their list ',l,dscore(A,{c:[f for _,f in sp[c][l]] for c in size}))
def curate(l,targets):
    ent={}
    for c,n in size.items():
        t=[w for w,k in targets if k==c]; per=max(1,n//len(t)); pick=[]
        for w in t:
            for x in sorted(syn[c][l],key=lambda x:(D.cv_distance(w,x),x))[:per]:
                if x not in pick: pick.append(x)
        # pad with arbitrary dictionary words, as honest synonyms
        for x in syn[c][l]:
            if len(pick)>=n: break
            if x not in pick: pick.append(x)
        ent[c]=[[x] for x in pick[:n]]
    return ent
for l in('greek','sumerian','akkadian','hebrew'):
    e=curate(l,A); print('hand-picked',l,dscore(A,e),{c:cnt[c][l] for c in size},{c:[inv(x[0]) for x in e[c]] for c in e})
