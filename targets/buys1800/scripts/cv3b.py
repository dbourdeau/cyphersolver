import pickle,sys,subprocess
from tab import final_table
X=sys.argv[1]; V=sys.argv[2]
P=pickle.load(open(f'run_{X}_prior.pkl','rb')); S=pickle.load(open(f'run_{X}_scratch.pkl','rb'))
F,n,att,ctx,m,nd=final_table(P,[S])
def keep(s,st,k,N):
    if V=='sur': return st=='sûr'
    if V=='k2': return st=='sûr' or (st=='probable' and k>=2)
    if V=='len3': return st in('sûr','probable') and len(s)>=3
    if V=='ratio': return st in('sûr','probable') and k/N>=0.75
with open(f'mes_{X}_{V}.tsv','w') as f:
    f.write('code\tvaleur\n')
    for c,(s,st,k,N,note) in F.items():
        if s and keep(s,st,k,N): f.write(f'{c}\t{s}\n')
cl=f'CLAIR-{X}.txt'
r=subprocess.run(['python3','mesure_mono.py',f'mes_{X}_{V}.tsv',f'CHIFFRE-{X}.txt',cl,'1800'],capture_output=True,text=True).stdout.strip()
print(f'{V}\t{X}\t{r}')
