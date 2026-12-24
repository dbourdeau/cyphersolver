import sys,os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
K={l.split('\t')[0]:l.split('\t') for l in open('mesure/cle-mesure2.tsv') if l[0].isdigit()}
ok=open('mesure/T1.txt').read().split()+open('mesure/T2.txt').read().split()
A=dict(nombres('copies/B-n1.txt'));B=dict(nombres('copies/B-n2.txt'));k1=dict(lignes('copies/B-k1-interligne.txt'));k2=dict(lignes('copies/B-k2-interligne.txt'))
def comp(a,b): return len(a)==len(b) and all(x==y or '?' in (x,y) for x,y in zip(a,b))
f=lambda n:f"{n}={K[n][1]}" if n in K else n
for t in sys.argv[1:]:
    for i,r in enumerate(ok):
        a,b=A[r],B[r]
        for j,n in enumerate(a):
            m=b[j] if len(a)==len(b) else '-'
            if comp(n,t) and (m=='-' or comp(m,t)) and (n.count('?')<=1 or m.count('?')<=1):
                print(f'## {t} en {r} rang {j+1} : n1={n} n2={m}')
                for q in ok[max(0,i-1):i+2]:
                    if q.split('.')[0]==r.split('.')[0]: print('  ',q,'n1',' '.join(map(f,A[q])));print('  ',' '*len(q),'n2',' '.join(B[q]));print('  ',' '*len(q),'k1',k1[q],'\n  ',' '*len(q),'k2',k2[q])
