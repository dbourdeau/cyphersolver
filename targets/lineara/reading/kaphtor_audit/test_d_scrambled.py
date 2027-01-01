from common import *
# How often does a hand-picked Greek list beat the grid null at the Semitic list's Z, for FAKE anchors (random real-looking words)?
pats={'TOTAL':J.CONCEPT_PATTERNS['TOTAL'],'DEFICIT':J.CONCEPT_PATTERNS['DEFICIT'],'VESSEL_CUP':J.HARDENED_CONCEPT_PATTERNS['VESSEL'],'GRAIN':J.CONCEPT_PATTERNS['WHEAT']}
syn,_=J.extract_auto_synsets(T,SG,None,patterns=pats,unpooled_semitic=True)
A=[(tuple(a.keys(w,ST)),c) for w,c in D.LINEAR_A_ANCHORS_STRICT]; size={'TOTAL':4,'DEFICIT':4,'VESSEL_CUP':6,'GRAIN':5}
def run(A,l,rng):
    ent={}
    for c,n in size.items():
        t=[w for w,k in A if k==c]; per=max(1,n//len(t)); pick=[]
        for w in t:
            for x in sorted(syn[c][l],key=lambda x:(D.cv_distance(w,x),x))[:per]:
                if x not in pick: pick.append(x)
        ent[c]=pick
    ca={}
    def sc(w,c):
        if (w,c) not in ca: ca[w,c]=J._score_one_anchor(w,ent[c])
        return ca[w,c]
    obs=sum(sc(w,c) for w,c in A); S=list(D.CONSONANT_SERIES); N=[]
    for _ in range(1000):
        q=S[:]; rng.shuffle(q); m=dict(zip(S,q)); N.append(sum(sc(tuple((m.get(x,x),v) for x,v in w),c) for w,c in A))
    mu=sum(N)/1000; sd=(sum((x-mu)**2 for x in N)/1000)**.5
    return obs,(obs-mu)/sd
rng=random.Random(7); out=[]
for i in range(40):
    S=list(D.CONSONANT_SERIES); q=S[:]; rng.shuffle(q); m=dict(zip(S,q))
    out.append(run([(tuple((m.get(x,x),v) for x,v in w),c) for w,c in A],'greek',rng))
z=sorted(o[1] for o in out); print('fake scrambled anchors, hand-picked Greek, n=40: Z min/median/max',[round(z[i],2) for i in(0,20,39)],'Z>=4:',sum(x>=4 for x in z),' LL median',round(sorted(o[0] for o in out)[20],1))
