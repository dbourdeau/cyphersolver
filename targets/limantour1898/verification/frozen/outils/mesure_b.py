import sys,random,re
K={}
for l in open(sys.argv[1]).read().split('\n')[1:]:
    if l: a,b=l.split('\t')[:2]; K[a]=b
rows=[]
for l in open(sys.argv[2]):
    if l.startswith('#') or '|' not in l: continue
    p,g,c=[x.strip() for x in l.split('|')]; rows.append((p,g.split(),c.replace(' ','')))
def best(gs,c,K):
    # max de groupes couverts places dans l'ordre ; un groupe non couvert prend 1 a 9 lettres ; un groupe couvert faux idem
    n=len(c); cur={0:0}
    for g in gs:
        nx={}
        for pos,s in cur.items():
            v=K.get(g)
            if v and c.startswith(v,pos):
                q=pos+len(v); nx[q]=max(nx.get(q,-1),s+1)
            for d in range(0,11):
                q=pos+d
                if q<=n: nx[q]=max(nx.get(q,-1),s)
        cur=nx
    return cur.get(n,-1)
def score(K,ps): 
    ok=tot=0
    for p,g,c in rows:
        if p in ps:
            tot+=sum(x in K for x in g); ok+=max(0,best(g,c,K))
    return ok,tot
for name,ps in (('test annonce',{'11379','11381','11382'}),('pieces trouvees ensuite',{'11375','11383'})):
    ok,tot=score(K,ps); r=random.Random(1898); ks=list(K); W=[]
    for _ in range(2000):
        v=[K[k] for k in ks]; r.shuffle(v); W.append(score(dict(zip(ks,v)),ps)[0]/tot)
    print(name,f'{ok}/{tot} = {ok/tot:.3f}  meilleur temoin {max(W):.3f}  moyenne {sum(W)/len(W):.3f}')
    for p,g,c in rows:
        if p in ps:
            b=best(g,c,K); t=sum(x in K for x in g)
            if b<t: print('  ecart',p,' '.join(g),'|',c,b,t)
