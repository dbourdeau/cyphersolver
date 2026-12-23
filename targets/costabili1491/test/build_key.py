import collections,sys
K=collections.defaultdict(collections.Counter);n=w=0
for i,l in enumerate(open('train_v3005_r.txt')):
    l=l.strip()
    if not l or l[0]=='#': continue
    c,p=l.split(' = ');c=c.split();p=p.split();q='?' in p
    p=[x for x in p if x not in '*?']
    assert len(c)==len(p),(i+1,l)
    w+=1;n+=len(c)
    if q: continue
    for a,b in zip(c,p): K[a][b]+=1
print('words',w,'signs',n,'types',len(K),file=sys.stderr)
print('sign\tvalue\tn\tother')
for s in sorted(K,key=lambda s:-sum(K[s].values())):
    m=K[s].most_common(); print(s,m[0][0],m[0][1],' '.join(f'{a}:{b}' for a,b in m[1:]),sep='\t')
