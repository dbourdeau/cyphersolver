import csv,random,sys,collections
import os;W=os.path.join(os.path.abspath(sys.argv[1]),'')   # input folder, given by lancer_mesure_portable.py
sys.path.insert(0,W); from ctc import ch
C=[g for l in open(W+'CIBLE-0478-062-groupes.txt') if l[0]!='#' for g in l.split()]
assert len(C)==20
def tab(n): return {r['groupe']:r['clair'] for r in csv.DictReader(open(W+f'TABLE-{n}.tsv',encoding='utf-8'),delimiter='\t') if r['certitude']=='lu'}
T={n:tab(n) for n in('jinmi','pingmi','beimi')}
U={}
for n in T: 
    for g,c in T[n].items(): U[g]=U.get(g,'')+c
T['reunion']=U
rnd=random.Random(2812)
for n,t in T.items():
    cov=sum(g in t for g in C)/20
    ks=list(t);vs=list(t.values());perm=set()
    for _ in range(200):
        rnd.shuffle(vs);p=dict(zip(ks,vs));perm.add(sum(g in p for g in C)/20)
    al=[sum(g in s for g in C)/20 for s in ({f'{x:04d}' for x in rnd.sample(range(10000),len(t))} for _ in range(200))]
    print(n,'taille',len(t),'couverture',cov,'trouves',[(g,t[g]) for g in C if g in t],'| permutees',perm,'| aleatoires max',max(al),'moy',round(sum(al)/200,4),'| variante 2870:',t.get('2870','absent'))
    print('   ',' '.join(t.get(g,'□') for g in C),'->','PASSE (a)' if cov>=.85 and cov>=max(al)+.3 else 'ECHEC')
print('cible a la table publique:',''.join(ch(g) for g in C))
# controle des repetitions : clairs rebattus entre positions d'une meme couche
def ok(a,b): return all(x==y or '?' in(x,y) for x,y in zip(a,b))
def score(p):
    d=collections.defaultdict(list)
    for g,c in p: d[c].append(g)
    a=n=0
    for v in d.values():
        for i in range(len(v)):
            for j in range(i): n+=1;a+=ok(v[i],v[j])
    return a,n
for f,lay in(('0725-028','jinmi'),('0725-028','pingmi'),('0564-004','beimi')):
    P=[(r[2],r[3]) for r in (l.rstrip('\n').split('\t') for l in open(W+f'TRANSCRIPTION-{f}.tsv',encoding='utf-8') if l[0]!='#') if r[-1]==lay and r[2].count('?')<=2 and r[2]!='-']
    s=score(P);gs=[g for g,_ in P];cs=[c for _,c in P];o=[]
    for _ in range(200): rnd.shuffle(cs);o.append(score(list(zip(gs,cs)))[0])
    print('repetitions',lay,'paires compatibles',s[0],'/',s[1],'| clairs rebattus: max',max(o),'moy',sum(o)/200)
