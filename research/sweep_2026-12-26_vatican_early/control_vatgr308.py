# controls: (1) same solver on 4 shuffles of the text, (2) crib test: rank all wordlist pairs? (3) names for the open signs
import sys,random; sys.stdout.reconfigure(encoding='utf8')
from solve_vatgr308 import *
if __name__=='__main__':
    s=V['D']; J=[(s,1,k,40) for k in (1,2,3,4)]
    for k in range(4):
        r=random.Random(k); t=list(s); r.shuffle(t); J.append((''.join(t),1,9+k,40))
    with Pool(4) as P:
        for j,r in zip(J,P.imap(run,J)): print('REAL' if j[0]==s else 'shuf',*['\n   %.2f %s'%x for x in r[:2]],flush=True)
