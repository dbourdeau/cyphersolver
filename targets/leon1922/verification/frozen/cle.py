import sys,collections
ev=collections.defaultdict(collections.Counter)
for l in open(sys.argv[1],encoding='utf8'):
    if l.startswith('#') or not l.strip(): continue
    f=l.rstrip('\n').split('\t'); g=f[1].split('-'); p=f[3].split()
    assert len(g)==len(p),f
    for a,b in zip(g,p):
        if b!='-': ev[a][b]+=1
conf=[(k,dict(v)) for k,v in ev.items() if len(v)>1]
print('conflits:',conf,file=sys.stderr)
print('valeurs observees',len(ev),'paires',sum(sum(v.values()) for v in ev.values()),file=sys.stderr)
cell={}
for k,v in ev.items():
    c=((int(k[0])-1)//3,k[1]); L=v.most_common(1)[0][0]
    assert cell.setdefault(c,L)==L,(k,L,cell[c])
print('cellules',len(cell),file=sys.stderr)
print('# groupe\tvaleur\tstatut (observe = dans une glose, n fois ; deduit = meme unite, meme bande de dizaines)')
for t in range(1,10):
    for u in '0123456789':
        k=f'{t}{u}'; c=((t-1)//3,u)
        if c in cell: print(k,cell[c],f'observe {sum(ev[k].values())}' if k in ev else 'deduit',sep='\t')
        else: print(k,'?','inconnu',sep='\t')
