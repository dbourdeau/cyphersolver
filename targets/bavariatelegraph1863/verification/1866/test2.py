import json,random,sys
sys.path.insert(0,'.')
from compare import A,B,ga,gb
from test1fn import place,n
J=json.load(open('table1866.json'))['T'];T={g:n(x['v']) for g,x in J.items()}
O=json.load(open('../bayhsta-wien1705-1864/table.json'));old={**O['S'],**O['P']}
NEW={g:v for g,v in T.items() if g not in old}
C1=json.load(open('test1-clairs.json'));C=json.load(open('clairs-reserves.json'))
def m(pairs,t):
    a=b=0
    for g,c in pairs:
        x=[t[k] for k in g if k in t];a+=place(x,c);b+=len(x)
    return a,b
def run(nom,pairs,t,seed):
    a,b=m(pairs,t);r=random.Random(seed);ks=sorted(t);w=[]
    for _ in range(2000):
        vs=[t[k] for k in ks];r.shuffle(vs);p=m(pairs,dict(zip(ks,vs)));w.append(p[0]/p[1])
    s=a/b;print(f"{nom}: groupes {sum(len(g) for g,_ in pairs)} couverts {b} places {a} = {s:.3f} | temoins max {max(w):.3f} moy {sum(w)/2000:.3f} >=obs {sum(x>=s for x in w)}/2000 | critere {'OUI' if b>=10 and s>=.85 and s>=max(w)+.3 else 'non'}",flush=True)
G=lambda P,v:(ga(A[v]) if P=='A' else gb(B[v]))
g5=[(G('A',v),n(C1[v])) for v in('303','304')]
run('PRINCIPALE 303+304, table entiere',g5,T,17083);run('303+304, valeurs neuves seules',g5,NEW,17083)
S={}
for P in 'AB':
    for v in C:
        g=G(P,v)+(G(P,'321') if v=='320' else []);S[P,v]=g
        run(f'{v} passe {P}',[(g,n(C[v]))],T,17085)
print('appariement (passe A) chiffre x clair');
for v in C:print(v,{c:round((lambda t:t[0]/t[1])(m([(S['A',v],n(C[c]))],T)),2) for c in C})
