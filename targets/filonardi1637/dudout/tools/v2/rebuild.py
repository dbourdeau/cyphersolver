# ré-estime la clé à partir d'un alignement : python3 -I rebuild.py al.json out.json [pairs-prefixes]
import sys,json,math
from collections import defaultdict,Counter
A=json.load(open(sys.argv[1])); only=sys.argv[3].split(',') if len(sys.argv)>3 else None
st=defaultdict(Counter); tokc=Counter(); tot=0
for n,al in A.items():
    if only and not any(n.startswith(o) for o in only): continue
    for t,c in al:
        if c in('#','#END'): continue
        tokc[t]+=1; tot+=1
        st[t][c]+=1
vals={};nom={}
for t,cn in st.items():
    N=sum(cn.values()); top=cn.most_common()
    if len(t)==2:
        v=[c for c,k in top if k>=2 and k>=0.2*N and len(c)<=4]
        if not v and N>=2 and top[0][1]>=1 and len(top[0][0])<=3 and top[0][1]/N>=0.5: v=[top[0][0]]
        if v: vals[t]=v
    else:
        v=[c for c,k in top if k>=2 and k>=0.5*N and len(c)>=3]
        if v: nom[t]=v
lf={t:round(math.log(tokc[t]/tot),3) for t in tokc if (len(t)==2 or t in nom)}
json.dump({'logfreq':lf,'unseen':round(math.log(0.5/tot),3),'unseen3':-99.0,'values':dict(sorted(vals.items())),'nomen':dict(sorted(nom.items()))},open(sys.argv[2],'w'),ensure_ascii=False,indent=0)
print(len(vals),'jetons',len(nom),'codes',sorted(nom.items()))
