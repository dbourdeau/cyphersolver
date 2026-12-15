# build.py T GDIRS OUTKEY : clé d'entraînement (init = gloses sur un seul nombre ; hard-EM par alignement monotone, 6 itérations)
import sys,os,json,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from align import *
T,gd,out=sys.argv[1],sys.argv[2].split(','),sys.argv[3]
G={}
for d in gd: G.update(read_gloss(d))
pages=set(page(l) for l in G)
cnt=collections.defaultdict(collections.Counter)
for lid,segs in G.items():
    for s in segs:
        if s[0]!='CLEAR' and s[1] and len(s[0])==1: cnt[s[0][0]][norm(s[1])]+=1
init={c:ct.most_common(1)[0][0] for c,ct in cnt.items() if c!='X' and ct.most_common(1)[0][0]}
P=load_passages(T,gd,pages)
key,cnt2,tot=build_key(P,init)
print('pages',len(P),'init',len(init),'cost',round(tot,1),'keysize',len(key))
json.dump(key,open(out,'w'),ensure_ascii=False,indent=0,sort_keys=True)
att={c:{v:n for v,n in cnt2[c].most_common(4)} for c in cnt2}
json.dump(att,open(out.replace('.json','-ATTEST.json'),'w'),ensure_ascii=False,indent=0,sort_keys=True)
