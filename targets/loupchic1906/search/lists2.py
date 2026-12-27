import json,csv
exec(open('lists.py').read().split("V=json")[0])
V=json.load(open('voies.json',encoding='utf8')); S=set()
for v in V:
    d=v['date_arret'] or ''
    if (d and d[:4]>'1906') or (v['siecle'] or '')=='21': continue
    a,b,ty=cl(v['prevoie']),cl(v['nomvoie']),cl(v['typvoie'])
    for s in {b,a+b}|({'rue'+a+b} if ty=='rue' else set()):
        if 3<=len(s)<=26: S.add(s)
pv='''nationale gambetta victorhugo delarepublique thiers carnot sadicarnot delagare deparis jeanjaures delaliberte pasteur voltaire delhoteldeville delegalite delamairie delalibertation deleglise grande grandrue desjardins delaposte delaprefecture delacathedrale dupalais dutheatre delacomedie duquatreseptembre desarenes duchateau delaplace duport delabourse saintjean saintpierre saintnicolas saintlaurent delareine royale imperiale childebert emilezola juleferry julesferry ferrandiere delacharite delabarre centrale desgroseilliers paradis derome saintferreol canebiere delacanebiere sainte saintecatherine despetitsaugustins ducommerce delindustrie desecoles ducollege dulycee delapaix desfosses duchapeaurouge crebillon jeanbart faidherbe esquermoise solferino dalsacelorraine alsacelorraine denfertrochereau garibaldi lafayette marechalfoch chanzy hoche kleber marceau defrance delyon debordeaux detoulouse derouen debelgique duluxembourg victoire dessablons delaplage delocean delamer desbains'''.split()
S|=set(pv)|{'rue'+x for x in pv}
P=Q={}
from collections import Counter
C=Counter()
for r in csv.reader(open('pre.csv',encoding='utf8',errors='ignore')):
    try: C[cl(r[0])]+=int(r[-1])
    except: pass
old=open('fn.lst').read().split(); F=set(old)|set('maurice marcel emile edmond emmanuel guillaume camille clement marius martin maxime romain samuel thomas armand raymond germain amedee ambroise anselme jeanmarie jeanmarc josephmarie louismarie maximilien remy remi lambert dominique fernand'.split())
open('fn2.lst','w').write('\n'.join(sorted(F))); open('st2.lst','w').write('\n'.join(sorted(S)))
N=Counter()
for r in csv.reader(open('pat.csv',encoding='utf8',errors='ignore')):
    try: N[cl(r[0])]+=int(r[-1])
    except: pass
T=sum(N.values()); import math
L=[(n,c) for n,c in N.most_common(60000) if 3<=len(n)<=12]
open('sn.lst','w').write('\n'.join(f'{n} {math.log10(c/T):.3f}' for n,c in L)); print(len(F),len(S),len(L),L[:4])
