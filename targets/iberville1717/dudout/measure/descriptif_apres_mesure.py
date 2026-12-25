# descriptif après mesure (non décisif) : concentration des prédictions de la mesure unique, couverture de la table
import json
from collections import Counter
D=json.load(open('data-paris.json'));L=D['L'];held=D['held']
tab={l.split('\t')[0]:l.split('\t')[1] for l in open('table-paris.tsv').read().splitlines()[1:]}
c=Counter();tot=0
for i in held:
    for v in L[i]['nums']:
        tot+=1
        if v in tab: c[v]+=1
n=sum(c.values())
print('nombres propres des lignes tenues a l ecart',tot,'; couverts par la table',n,'= %.1f %%'%(100*n/tot),'; valeurs distinctes predites',len(c))
print('5 valeurs les plus frequentes :',[(v,tab[v],k) for v,k in c.most_common(5)],'= %.1f %% des predictions'%(100*sum(k for _,k in c.most_common(5))/n))
tr=[i for i in L if i not in set(held)];T=sum(len(L[i]['nums']) for i in tr);cv=sum(1 for i in tr for v in L[i]['nums'] if v in tab)
print('couverture en jetons sur les lignes d entrainement (information) : %d/%d = %.1f %%'%(cv,T,100*cv/T))
