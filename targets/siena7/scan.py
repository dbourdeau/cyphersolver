"""Score each sign's alternative values with the rest of key.tsv held fixed, by the objective of solve4.py.
python scan.py LM.npy TOK [fix=8:_,...]   prints the gain of the key and, per sign, every value within 3 nats of or above its own."""
import sys
argv=sys.argv; lm,tok=argv[1:3]; over=dict(x.rsplit(':',1) for a in argv[3:] if a.startswith('fix=') for x in a[4:].split(','))
sys.argv=['solve4.py',lm,tok,'1','10']
src=open(__file__.replace('scan.py','solve4.py'),encoding='utf-8').read().split('sc,ks=many(')[0]; exec(src)
K={}
for l in open(__file__.replace('scan.py','key.tsv'),encoding='utf-8'):
    f=l.rstrip('\n').split('\t')
    if len(f)>2 and not l.startswith('# '): K[f[0]]=f[1]
K.update(over); key=np.array([VI.get({'-':'_','?':'_'}.get(K[s],K[s]),NUL) for s in signs])
f=lambda k:score(k,seq,lp,A,VT,NV,NUL,cnt,prior,NP)-base
g=f(key); print('gain of the key: %.1f nats'%g); print(' | '.join(''.join(VAL[key[si[x]]] for x in r) for r in runs))
for i in np.argsort(-cnt):
    r=[]
    for v in range(NV):
        k=key.copy(); k[i]=v; r.append((f(k)-g,VAL[v]))
    r.sort(reverse=True); own=VAL[key[i]]; b=[(round(d,1),v) for d,v in r if v!=own and d>-3][:4]
    if b: print(signs[i],int(cnt[i]),'own',own,b)
