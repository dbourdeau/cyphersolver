# pour chaque mot fréquent du clair : sous-chaînes de chiffres (sans 6) communes aux fenêtres alignées
import sys,json,re,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from data import pairs_construction
from collections import Counter,defaultdict
AL=json.load(open(sys.argv[1])); words=sys.argv[2].split(',')
W=int(sys.argv[3]) if len(sys.argv)>3 else 14
data=[]
for name,C,P,mode in pairs_construction():
    al=AL[name]; s=''; j=0; m=[]  # map plain pos -> digit pos
    for t,c in al:
        L=len(c) if c not in('#','#END') else 0
        for k in range(L): m.append(len(s))
        s+=t; j+=L
    m.append(len(s)); data.append((name,s,P,m))
for w in words:
    wins=[]
    for name,s,P,m in data:
        for mm in re.finditer(w,P):
            a=m[mm.start()]; b=m[min(mm.end(),len(m)-1)]
            wins.append((name,s[max(0,a-W):b+W]))
    cnt=Counter()
    for _,x in wins:
        subs=set(x[i:i+L] for L in range(3,8) for i in range(len(x)-L+1))
        cnt.update(subs)
    n=len(wins)
    best=[(k,v) for k,v in cnt.items() if v>=max(2,n*0.5)]
    best.sort(key=lambda x:(-x[1],-len(x[0])))
    # garder les plus longues non incluses
    keep=[]
    for k,v in best:
        if any(k in kk and vv>=v for kk,vv in keep): continue
        keep.append((k,v))
    print(w,n,keep[:8])
