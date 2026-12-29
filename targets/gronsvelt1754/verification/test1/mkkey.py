import collections,re
from score import S,vals,n
K=collections.defaultdict(collections.Counter)
for g,c in S:
    for a,v in zip(g,vals(g,c)): K[a][v or '(sans valeur)']+=1
rep={a:x for a,x in K.items() if sum(x.values())>1}
print('valeurs',len(K),'dont repetees',len(rep),'avec une seule valeur',sum(len(x)==1 for x in rep.values()),'conflits',{a:dict(x) for a,x in rep.items() if len(x)>1})
with open('key.tsv','w') as f:
    f.write('group\tvalue\tplaces\n')
    for a,x in sorted(K.items(),key=lambda t:(re.match(r'\D*',t[0])[0],int(re.search(r'\d+',t[0])[0]))): f.write(f"{a}\t{' / '.join(x)}\t{sum(x.values())}\n")
c=[]
for l in open('cipher.txt'):
    if l[0]!='#': c+=[t.rstrip('?') for t in l.split()[1:] if re.search(r'\d',t)]
r=c[235:]; o=[f"{x}={list(K[x])[0]}" if x in K else f"{x}=[?]" for x in r]
print(len(r),'groupes sans clair, valeur connue pour',sum(x in K for x in r)); print(' '.join(o)); open('reste_decode.txt','w').write(' '.join(o)+'\n')
