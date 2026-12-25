#!/usr/bin/env python3
"""Usage : python3 -I depouille.py. Regles : PROTOCOLE.md. N'ecrit rien."""
import csv,os,sys
from collections import defaultdict,Counter
D=os.path.dirname(os.path.abspath(__file__))
def lire(p): return list(csv.DictReader(open(os.path.join(D,p),encoding='utf-8-sig'),delimiter='\t',quoting=csv.QUOTE_NONE))
cor=lire('CORRIGE.tsv');perm={r['id']:r['lettres_permises'].split() for r in lire('aveugle/A_LIRE.tsv')}
rep={r['id'].strip():r['reponse'].strip().upper() for r in lire('aveugle/REPONSES.tsv')}
bad=[i for i in perm if i not in rep or (rep[i]!='ILLISIBLE' and rep[i] not in perm[i])]
if bad: sys.exit('reponses non conformes : '+' '.join(bad))
ct=defaultdict(lambda:[0,0])
for r in cor:
    if r['type']=='controle': c=ct[r['planche'],r['lettre']];c[0]+=1;c[1]+=rep[r['id']]==r['lettre']
print('controles exacts',sum(c[1] for c in ct.values()),'/',sum(c[0] for c in ct.values()))
ok={}
for r in cor:
    if r['type']!='cible': continue
    P=r['planche'];n=sum(c[0] for k,c in ct.items() if k[0]==P);x=sum(c[1] for k,c in ct.items() if k[0]==P)
    mine=ct[P,r['lettre']]
    passe=n>=8 and x/n>=.95 and mine[0]>=2
    lu=rep[r['id']];ok[r['cle']]=passe and lu==r['lettre']
    print(f"  {r['cle']:5} {r['classe']:3} attendu {r['lettre']} lu {lu:9} planche {P} temoins {x}/{n} (forme {mine[1]}/{mine[0]}) {'GAGNE' if ok[r['cle']] else 'non'}")
T=Counter();N=Counter()
for m in lire('MOTS.tsv'):
    N[m['face']]+=1
    lu=m['statut']=='R' or (m['statut']=='D' and all(ok[k] for k in m['detail'].split('+')))
    T[m['face']]+=lu;T['base',m['face']]+=m['statut']=='R'
for f in N: print(f"{f} : {T[f]}/{N[f]} (dont {T['base',f]} sur la base)")
n=sum(N.values());t=T['263r']+T['263v']
print(f"263r-v : {t}/{n} = {t/n:.3f}")
print(f"quatre faces : {632+t}/{663+n} = {(632+t)/(663+n):.3f}")
