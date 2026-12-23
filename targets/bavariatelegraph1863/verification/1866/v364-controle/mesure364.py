import json,random,re,sys,os
sys.path.insert(0,os.path.abspath('..'))
from test1fn import place,n
def grp(f):
    s=open(f).read().split('DOUBTS')[0];return re.findall(r'(?<!\d)[\d?]{4}(?!\d)',s)
c=n(open('clair363.txt').readline())
F={g:n(x['v']) for g,x in json.load(open('../table-finale.json'))['T'].items()}
M={g:n(x['v']) for g,x in json.load(open('../table1866.json'))['T'].items()}
O=json.load(open('../../bayhsta-wien1705-1864/table.json'));N={g:v for g,v in M.items() if g not in O['S'] and g not in O['P']}
def run(nom,g,t,seed):
    s=lambda t:(lambda v:(place(v,c),len(v)))([t[x] for x in g if x in t])
    a,b=s(t);r=random.Random(seed);ks=sorted(t);w=[]
    for _ in range(2000):
        v=[t[k] for k in ks];r.shuffle(v);p=s(dict(zip(ks,v)));w.append(p[0]/p[1])
    o=a/b;print(f"{nom}: groupes {len(g)} couverts {b} places {a} = {o:.3f} | temoins max {max(w):.3f} moy {sum(w)/2000:.3f} >=obs {sum(x>=o for x in w)}/2000 | critere {'OUI' if b>=10 and o>=.85 and o>=max(w)+.3 else 'non concluant (<10)' if b<10 else 'NON'}")
A,B=grp('groupesA.txt'),grp('groupesB.txt');print('A=B',sum(x==y for x,y in zip(A,B)),len(A),len(B))
run('PRINCIPALE A, 364 valeurs',A,M,17301);run('B, 364 valeurs',B,M,17301)
run('A, 489 valeurs (secondaire)',A,F,17302);run('A, valeurs neuves de la cle mesuree (secondaire)',A,N,17303)
print(' '.join(M.get(x,'<'+x+'>') for x in A));print(' '.join(F.get(x,'<'+x+'>') for x in A))
