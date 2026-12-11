import os,sys,pickle
import al
from al import Unit,groups,words,norm,train
B=int(os.environ.get('BAND','250'))
d=list(al.viterbi.__defaults__); d[0]=B; al.viterbi.__defaults__=tuple(d)
I=al.I
UN=os.environ.get('UNITS','A B J29 U248 U500 U510a U518 U523').split()
def loadu(n):
    return Unit(n,groups(I+f'CHIFFRE-{n}.txt'),words(I+('CLAIR-B-complet.txt' if n=='B' else f'CLAIR-{n}.txt')))
def loadprior():
    P={}
    for l in open(I+'TABLE-v2.tsv',encoding='utf-8'):
        p=l.rstrip('\n').split('\t')
        if p[0]=='code' or len(p)<3 or not p[1]: continue
        P[p[0]]={norm(p[1]):{'sûr':3,'probable':1.5,'douteux':0.3}[p[2]]}
    return P
excl=sys.argv[1]; pr=sys.argv[2]
units=[loadu(n) for n in UN if n!=excl]
print('units',[(u.name,len(u.G),len(u.C)) for u in units],file=sys.stderr)
train(units,loadprior() if pr=='prior' else {},iters=int(os.environ.get('IT','10')),verbose=True)
pickle.dump(units,open(f'run_{excl}_{pr}.pkl','wb'))
print('done',excl,pr)
