# compare_table3.py — comparaison INFORMATIVE avec table3/ (Châteauneuf), sans fusion
B='/Users/bdudout/Documents/cypher/dechiffrements-europe/bl-add61574-1717/'
rd=lambda p:{l.split('\t')[0]:l.split('\t')[1] for l in open(p).read().splitlines()[1:]}
P=rd(B+'paris/table-paris.tsv');C=rd(B+'table3/table3.tsv')
com=sorted(set(P)&set(C),key=int);acc=[v for v in com if P[v]==C[v]]
print('Paris',len(P),'valeurs ; Chateauneuf (table3)',len(C),'valeurs ; communes',len(com),'; meme mot',len(acc),'; mots differents',len(com)-len(acc))
for v in com: print(v,'Paris=',P[v],'| Chateauneuf=',C[v],'| ','ACCORD' if P[v]==C[v] else 'DESACCORD')
print('seulement Paris:',' '.join(f'{v}={P[v]}' for v in sorted(set(P)-set(C),key=int)))
print('seulement Chateauneuf:',' '.join(f'{v}={C[v]}' for v in sorted(set(C)-set(P),key=int)))
