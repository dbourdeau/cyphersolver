"""Mesure unique d'un id : ordre de banque prédit par l'indicateur, fill = chiffres - taille indiquée.
Usage: measure.py ID   (refuse de rejouer : crée results/ID.lock)"""
import sys,os; sys.path.insert(0,'/Users/bdudout/Documents/cypher/dechiffrements-europe/swet1921-ext2/scripts')
from lib import *
n=sys.argv[1]; N=1999
lock=f'{ROOT}/results/{n}.lock'
os.makedirs(f'{ROOT}/results',exist_ok=True)
if os.path.exists(lock): sys.exit('already measured: no replay')
open(lock,'w').write('measured once\n')
c=CFG[n]; order=BANK[c['code']]; fill=c['fill']
a=body(n); d="".join(a)
obs=score(tape(d,order,fill))
ctrl=np.array([score(tape("".join(shuf(a,k,n)),order,fill)) for k in range(1,N+1)])
res=dict(id=n,code=c['code'],width=len(order),fill=fill,digits=len(d),pairs=(len(d)-fill)//2,obs=obs,ctrl_max=float(ctrl.max()),ctrl_mean=float(ctrl.mean()),ctrl_sd=float(ctrl.std()),ge=int((ctrl>=obs).sum()),N=N,z=float((obs-ctrl.mean())/ctrl.std()),margin_obs_minus_max=float(obs-ctrl.max()))
res['pass_criterion_a']=bool(res['ge']==0 and obs>=ctrl.max()+0.30)
print(json.dumps(res,indent=1))
json.dump(res,open(f'{ROOT}/results/{n}.json','w'),indent=1)
open(f'{ROOT}/results/{n}.txt','w').write(text(tape(d,order,fill))+"\n")
