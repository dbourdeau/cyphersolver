from dbl import *
random.seed(9)
tx=[open(f'corpus/{n}.let',encoding='utf8').read() for n in ['jaldaki','jawbari','mansuri','biruni','baytar']]
S=seqs('unit');Ls=[len(s) for s in S]
o1=lag(S,1)[0];o2=sum(a==b and a not in('H','AH') for s in S for a,b in zip(s,s[1:]))
r=[]
for _ in range(50000):
    t=random.choice(tx);i=random.randrange(len(t)-300);d=0
    for l in Ls:d+=sum(a==b for a,b in zip(t[i:i+l],t[i+1:i+l]));i+=l
    r.append(d)
r=np.array(r);print('all',o1,'P',(r>=o1).mean(),'| without H pairs',o2,'P',(r>=o2).mean(),'mean',r.mean())
