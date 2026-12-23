import json,random,re,sys
sys.path.insert(0,".")
from compare import load,ga
O='../bayhsta-wien1705-1864/';K=json.load(open(O+'table.json'));tab={**K['S'],**K['P']}
X=json.load(open(O+'extension-apres-v602.json'));ext={**X['communes_v546_et_reponse'],**X['v546_seul'],**X['reponse_seule']}
C=json.load(open('test1-clairs.json'));A=load(['passeA-lot1.txt'])
n=lambda s:re.sub('[^a-z]','',s.lower())
def place(vals,clear):
    INF=10**9;best=[0]
    for v in vals:
        new=best+[INF]
        for k,e in enumerate(best):
            if e<INF:
                i=clear.find(v,e)
                if i>=0:new[k+1]=min(new[k+1],i+len(v))
        best=new
    return max(k for k,e in enumerate(best) if e<INF)
def tot(t):
    a=b=0;d={}
    for v in('303','304','284'):
        x=[n(t[g]) for g in ga(A[v]) if g in t];p=place(x,n(C[v]));a+=p;b+=len(x);d[v]=(p,len(x))
    return a,b,d
for nom,t in(('148',tab),('148+23',{**ext,**tab})):
    a,b,d=tot(t);r=random.Random(17081);ks=sorted(t);w=[]
    for _ in range(2000):
        vs=[t[k] for k in ks];r.shuffle(vs);p=tot(dict(zip(ks,vs)));w.append(p[0]/p[1])
    print(nom,'places',a,'/ couverts',b,'= %.3f'%(a/b),d,'temoins max %.3f moy %.3f'%(max(w),sum(w)/2000),'>=obs',sum(x>=a/b for x in w),'/2000')
for v in('303','304','284'):print(v,' '.join(tab.get(g,'<'+g+'>') for g in ga(A[v])))
