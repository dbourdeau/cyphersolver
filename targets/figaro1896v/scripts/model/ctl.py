import re
s=open('duel.py',encoding='utf-8').read();exec(s[:s.index('AL=dict(')])
d=dict(BASE,larzo='fou',milo='à toi',mijo='à toi',larvo='heureux',galda='coeur')
PH=["t'adore","t'aime"];ws=[w for w in OCC if len(OCC[w])>=5];P=prior(PH+sorted({d[w] for w in ws if w in d}),'pri2.json')
R=[]
for w in ws:
    v=dict((p,s) for s,p in judge(w,PH+([d[w]] if w in d else []),d,P));n=len(OCC[w]);best=max(v[p] for p in PH);b=max(PH,key=lambda p:v[p])
    R.append((best/n,w,n,b,round(best-v[d[w]],1) if w in d else None,d.get(w)))
for r in sorted(R,reverse=True):print('%-6s n=%2d %s per place %.2f  lead over own reading %s (%s)'%(r[1],r[2],r[3],r[0],r[4],r[5]))
