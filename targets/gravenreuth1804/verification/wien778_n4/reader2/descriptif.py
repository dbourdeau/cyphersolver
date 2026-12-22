# descriptif apres coup, sans critere : occurrences des groupes connus d'avance retirees, positions inchangees
# lancer depuis verification/ : python3 -I -B descriptif.py measure.py fichier
import sys,random,importlib.util
s=importlib.util.spec_from_file_location('measure',sys.argv[1]);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
X=set('3034 2509 3646 1005 1023 1024 1026 1807 1339 1286 3174 1179 3564 2877'.split())
T,occ=m.load(sys.argv[2])
for lab,ex in (('sans 3034 2509 3646',{'3034','2509','3646'}),('sans les 14 connus',X)):
    nn=[o for o in occ if m.key.get(o[0],('',))[0]!='N' and o[0] not in ex]
    for name,gr in (('A','A'),('A+B','AB')):
        K={g:v for g,(q,v) in m.key.items() if q in gr and q!='N' and g not in ex}
        rnd=random.Random(777);ks=sorted(K);w=[]
        for _ in range(200):
            vs=[K[k] for k in ks];rnd.shuffle(vs);w.append(m.score(T,nn,dict(zip(ks,vs))))
        print(f'{lab} | {name}: couverts {sum(g in K for g,_ in nn)}/{len(nn)} score {m.score(T,nn,K):.3f} temoins max {max(w):.3f} moy {sum(w)/200:.3f}')
