import sys,random
tab,cibles,seed=sys.argv[1],sys.argv[2],int(sys.argv[3])
T={}
for i,l in enumerate(open(tab,encoding='utf-8')):
    if i==0: continue
    f=l.rstrip('\n').split('\t')
    if len(f)>1 and f[0].isdigit() and len(f[0])==4: T[f[0]]=f[1]
print('table',tab.split('/')[-1],len(T),'groupes nets')
rnd=random.Random(seed)
for l in open(cibles,encoding='utf-8'):
    p=l.split();n,g=p[0],p[1:]
    cov=sum(1 for x in g if x in T)/len(g)
    ws=[]
    for _ in range(200):
        S=set('%04d'%v for v in rnd.sample(range(10000),len(T)))
        ws.append(sum(1 for x in g if x in S)/len(g))
    comm=[(x,T[x]) for x in g if x in T]
    print(n,len(g),'couverture %.3f'%cov,'témoin max %.3f moy %.3f'%(max(ws),sum(ws)/len(ws)),'PASSE' if cov>=0.85 and cov>=max(ws)+0.30 else 'ECHEC',comm)
