exec(open('align2.py').read())
import json;S={c:v[0] for c,v in json.load(open('valeurs_sures.json')).items()}
random.seed(39);g,s,e=body('n39');W=clair('n39');cod=[base(c) for c,o in g];r,_=align(cod,W,KEY)
T=[(i,c) for i,c in enumerate(cod) if c in S and g[i][1]]
def ok(i,v): j=r[i][1];return any(eq(v,w) for w in W[max(0,j-4):j+5])
k=sum(ok(i,S[c]) for i,c in T);n=len(T)
for i,c in T: print(s+i+1,c,S[c],'OK' if ok(i,S[c]) else '--',' '.join(W[max(0,r[i][1]-4):r[i][1]+5]))
ks=list(S);vs=list(S.values());Z=[]
for _ in range(1000): random.shuffle(vs);R=dict(zip(ks,vs));Z.append(sum(ok(i,R[c]) for i,c in T))
mu=sum(Z)/1000;print('n',n,'k',k,'k/n %.3f'%(k/n),'temoins %.2f max %d'%(mu,max(Z)),'p %.4f'%((sum(z>=k for z in Z)+1)/1001))
