"""Lot B : témoins à recherche complète. Pour un id et une largeur figés, chaque témoin (flux permuté, mêmes classes de forme)
subit EXACTEMENT la même recherche (scripts/two.sh : étape 1 sa objectif base seul 6x3M T 4->0.2, étape 2 sa2 ordre des paires 3x300k T 3->0.3, graine 1) que l'observé.
usage: witB.py ID WIDTH N [workers]   (verrou : une seule exécution)"""
import sys,os,json,subprocess,random,re
from concurrent.futures import ThreadPoolExecutor
sys.dont_write_bytecode=True
R='/Users/bdudout/Documents/cypher/dechiffrements-europe/swet1921-ext2'
sys.path.insert(0,R+'/scripts')
import digB
from collections import defaultdict
n,w,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); workers=int(sys.argv[4]) if len(sys.argv)>4 else 12
lock=f'{R}/results/witB_{n}.lock'
if os.path.exists(lock): sys.exit('already run')
os.makedirs(R+'/results',exist_ok=True); open(lock,'w').write('run once\n')
a=digB.body(n)
def shuf(a,draw):
    rng=random.Random(f"swet-ext2B/{n}/{draw}")
    classes=defaultdict(list)
    for i in range(1,len(a)-1):
        if a[i] not in (a[i-1],a[i+1]): classes[re.sub("[0-9]","_",a[i])].append(i)
    b=a[:]
    for ids in classes.values():
        for _ in range(50):
            for i,j in zip(ids,rng.sample(ids,len(ids))): b[i]=a[j]
            if all(b[i] not in (b[i-1],b[i+1]) for i in ids): break
        else:
            for i in ids: b[i]=a[i]
    return b
def run(k):
    d="".join(a if k==0 else shuf(a,k)); d=d[:len(d)-digB.FILL[n]]
    o=subprocess.run([R+'/scripts/two.sh',d,str(w),'1'],capture_output=True,text=True).stdout.split()
    return k,float(o[1]),o[2:]
res={}
with ThreadPoolExecutor(workers) as ex:
    for k,s,o in ex.map(run,range(0,N+1)):
        res[k]=(s,o)
obs=res[0][0]; ctrl=[res[k][0] for k in range(1,N+1)]
import statistics
out=dict(id=n,width=w,N=N,obs=obs,obs_order=res[0][1],ctrl_max=max(ctrl),ctrl_mean=statistics.mean(ctrl),ctrl_sd=statistics.pstdev(ctrl),ge=sum(c>=obs for c in ctrl))
out['z']=(obs-out['ctrl_mean'])/out['ctrl_sd']; out['pass_criterion_a']=bool(out['ge']==0 and obs>=out['ctrl_max']+0.30)
print(json.dumps(out,indent=1)); json.dump(out,open(f'{R}/results/witB_{n}.json','w'),indent=1)
json.dump({k:v[0] for k,v in res.items()},open(f'{R}/results/witB_{n}_scores.json','w'))
