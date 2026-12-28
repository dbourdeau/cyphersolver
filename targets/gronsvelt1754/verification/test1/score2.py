import collections,re,random
exec(open('score.py').read().split("if __name__")[0])
d=collections.defaultdict(dict)
for l in open('src/berkenrode1755/key.tsv'):
    r=l.rstrip('\n').split('\t')
    if l[0]=='#' or r[0]=='group': continue
    g=r[0]; m,x=('n',g) if False else (g[0],g[1:])
    # notation du dossier : premier caractere = marque (n,1,2,3,b,t,c,v,d,s)
    if x.isdigit(): d[m][x]=r[1].split('/')[0]
print({s:len(x) for s,x in d.items()})
marks={"":'n',"'":'1',"''":'2',"'''":'3','^':'c','v':'v','=':'b',':':'d'}
k={}
for g,c in S:
    for x in g:
        y=re.match(r'\D*',x)[0]; num=x[len(y):].rstrip('~')
        if num in d[marks[y]]: k[x]=d[marks[y]][num]
R=random.Random(4430)
print('berkenrode1755, marques identiques : groupes couverts',len(k),k,'accord %.3f temoin %.3f'%(acc(S,k),wit(S,k,R)))
tot={}
for y in marks:
    best=(0,{})
    for s,tb in d.items():
        q={x:tb[x[len(y):].rstrip('~')] for g,c in S for x in g if re.match(r'\D*',x)[0]==y and x[len(y):].rstrip('~') in tb}
        a=sum(len(n(c))-min(len(n(c)),ed(n(''.join(q.get(x,'') for x in g)),n(c))) for g,c in S)
        if a>best[0]: best=(a,q)
    tot.update(best[1])
print('marques libres (favorable) : %d groupes, accord %.3f temoin %.3f'%(len(tot),acc(S,tot),wit(S,tot,R)))
