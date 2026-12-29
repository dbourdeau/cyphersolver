from pick import *
import numpy as np
rk=lambda f:{id(x):r/len(A) for r,x in enumerate(sorted(A,key=lambda x:x[f]))}
S,E,C=rk('style'),rk('ego'),rk('gen')
B=[]
for i,v in G.items():
    v=[x for x in v if x['dig']<.012]
    if not v:continue
    b=max(v,key=lambda x:S[id(x)]+.6*E[id(x)]+.4*C[id(x)])
    tot=sum(x['len'] for x in v)
    B.append((S[id(b)]+.6*E[id(b)]+.4*C[id(b)]+.3*min(1,tot/20),tot,b))
B.sort(key=lambda t:-t[0]);json.dump([(t,b) for s,t,b in B],open('ranked.json','w',encoding='utf8'),ensure_ascii=False)
for n,(s,t,x) in list(enumerate(B))[int(sys.argv[1]):int(sys.argv[2])]:print(f"{n}|{sh(x)}|{x['nb']}|{t}b/{x['of']}@{x['start']}|{x['b'][:210]}")
