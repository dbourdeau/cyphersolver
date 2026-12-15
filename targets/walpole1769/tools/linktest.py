import re,random,itertools,sys
rows=[l.rstrip('\n').split('\t') for l in open(__import__('pathlib').Path(__file__).resolve().parent.parent/'transcription.tsv',encoding='utf-8') if not l.startswith('#')]
data={}
for n,p,g in rows:
    n=int(n); ws=[w.lower() for w in re.findall(r"[A-Za-z']+|&",p)]; gs=g.split()
    if n in(8,32,44): gs=gs[1:]
    data[n]=(ws,gs)
W=int(sys.argv[1]) if len(sys.argv)>1 else 2
def stat(assign):
    occ={}
    for n,(ws,gs) in data.items():
        ws2=data[assign[n]][0]
        for i,x in enumerate(gs):
            c=i*(len(ws2)-1)/max(1,len(gs)-1)
            win=set(ws2[max(0,round(c)-W):round(c)+W+1])
            occ.setdefault(x,[]).append(win)
    s=0
    for x,wins in occ.items():
        for a,b in itertools.combinations(wins,2): s+=bool(a&b)
    return s
ks=list(data); real=stat({k:k for k in ks})
null=[]
for _ in range(500):
    p=ks[:]; random.shuffle(p); null.append(stat(dict(zip(ks,p))))
null.sort(); print('window',W,'real',real,'null median',null[250],'95%',null[475],'p~',sum(v>=real for v in null)/500)
