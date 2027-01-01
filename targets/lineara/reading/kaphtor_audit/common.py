import sys,math,random,itertools,json
K=sys.argv[1]; sys.path[:0]=[K,K+'/models/language-id-kernel/render',K+'/models/language-id-kernel']
import auto_anchors_j as J, anchors_d as D, c_align as a, c_render as r
T=r.load_tables(); ST=a.load_signs(); SG={k for k in ST.values() if isinstance(k,tuple)}
def parse(anch): return [(tuple(a.keys(J._normalize_doublet(w),ST)),c) for w,c in anch]
P8=list(itertools.permutations(range(8))); C8=J.COMMON8_SERIES
def grid_p(parsed,syn,full=False):
    """exact COMMON8 null. syn: concept->list of words"""
    cache={}
    def sc(w,c):
        k=(w,c)
        if k not in cache: cache[k]=J._score_one_anchor(w,syn[c])
        return cache[k]
    obs=sum(sc(w,c) for w,c in parsed); ge=0
    for p in P8:
        m={C8[i]:C8[p[i]] for i in range(8)}
        s=0
        for w,c in parsed: s+=sc(tuple((m.get(x,x),v) for x,v in w),c)
        ge+= s>=obs-1e-12
    return obs,ge/len(P8)
def concept_p(parsed,syn):
    f={'x':None}; s={c:{'x':syn[c]} for c in syn}
    return J.exact_concept_shuffle(parsed,s,'x')['p_concept']
