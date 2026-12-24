# ordre alphabetique d'une cle : part des paires (n1<n2) dont les valeurs sont dans l'ordre alphabetique ; temoin : 5000 permutations
import sys,random
R=[l.rstrip('\n').split('\t') for l in list(open(sys.argv[1]))[1:]]
for g in ('A','AB'):
    v=[r[1] for r in sorted(R,key=lambda r:int(r[0])) if r[2] in g and r[1]!='_' and int(r[0])<=int(sys.argv[2])]
    def s(v):
        o=t=0
        for i in range(len(v)):
            for j in range(i+1,len(v)):
                if v[i]!=v[j]: t+=1;o+=v[i]<v[j]
        return o/t
    x=s(v);rnd=random.Random(1);m=[]
    for _ in range(500): w=v[:];rnd.shuffle(w);m.append(s(w))
    print(g,len(v),'valeurs ; paires dans l ordre %.3f ; temoin (500 permutations) moyenne %.3f max %.3f'%(x,sum(m)/500,max(m)))
