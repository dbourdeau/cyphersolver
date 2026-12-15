import sys,os,json,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from metric import *
T=sys.argv[1]; pages=open(sys.argv[2]).read().strip().split(',')
p17=[p for p in pages if p.startswith('v4')]; p00=[p for p in pages if p not in p17]
cnt=collections.defaultdict(collections.Counter)
for d in ('gA','gB'):
    for lid,segs in read_gloss(d).items():
        if page(lid) not in p00: continue
        for s in segs:
            if s[0]!='CLEAR' and s[1] and len(s[0])==1: cnt[s[0][0]][norm(s[1])]+=1
init={c:ct.most_common(1)[0][0] for c,ct in cnt.items() if c!='X'}
P=load_passages(T,['gA','gB'],set(p00)); key,_,_=build_key(P,init)
Pp=load_passages(T,['gC'],set(p17)); a,M=score_align(Pp,key)
ws=[score_align(Pp,w)[0] for w in witnesses(key,20)]
print('cle 1700 seule -> pages 1702 :',round(a,3),'M',M,'wmax',round(max(ws),3))
# concordance codes communs
P2=load_passages(T,['gC'],set(p17)); k2,_,_=build_key(P2,{c:v for c,v in json.load(open(sys.argv[3])).items()})
com=[c for c in key if c in k2]; same=[c for c in com if key[c]==k2[c]]
print('codes communs',len(com),'valeur identique',len(same)); print([ (c,key[c],k2[c]) for c in com if key[c]!=k2[c]][:40])
