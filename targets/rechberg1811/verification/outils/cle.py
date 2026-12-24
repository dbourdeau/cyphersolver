import re,sys,os
D=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,D);C=os.path.join(D,'..','copies','')
import cetto_apprendre as A
from lire import paires
if __name__=='__main__':
    P=[]
    for k in 1,2,3,4: P+=paires(C+f'A{k}-paires.txt')
    P.sort(key=lambda p:p[0][:3]+{'S':'0','L':'1','R':'2'}[p[0][3]])
    lettre=lambda p:[a for a,b in ((1,80),(2,129),(3,159),(4,179)) if int(p[0][:3])<=b][0]
    docs={}
    for pg,c,g in P: docs.setdefault(lettre((pg,)),[]).append(('@'+pg,re.findall(r'[a-z0-9]+',A.norm(c)),[(x,False) for x,_ in g if x]))
    docs=list(docs.values());R,K=A.train(docs);K=A.key(K)
    with open(D+'/../cle.tsv','w') as f:
        f.write('groupe\tgrade\tvaleur\taccord\toccurrences\tautres\n')
        for g in sorted(K):
            q,s,k,n,c=K[g];f.write(f"{g}\t{q}\t{s or '(nul)'}\t{k}\t{n}\t{'; '.join(f'{a or chr(8709)}:{b}' for a,b in sorted(c.items(),key=lambda x:(-x[1],x[0])) if a!=s)}\n")
    with open(D+'/../alignements.tsv','w') as f:
        for r in R:
            for x in r: f.write('\t'.join(map(str,x))+'\n')
    print('groupes',sum(len(r) for r in R),'valeurs',len(K),'A',sum(v[0]=='A' for v in K.values()))
