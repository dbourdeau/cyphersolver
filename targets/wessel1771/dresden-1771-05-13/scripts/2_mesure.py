import sys,os,random
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
sig={L:[x for x in t.split() if x!='/'] for L,t in lire('mesure/consensus.tsv').items()}
cl={L:norm(t) for L,t in lire('mesure/clair_final.tsv').items()}
key=dict(l.split('\t')[:2] for l in open('mesure/cle_apprise_s35.tsv').read().split('\n')[1:] if l)
key.setdefault('X','x')
pub=dict(l.split('\t')[:2] for l in open('mesure/cle_publiee.tsv').read().split('\n')[1:] if l); pub.setdefault('X','x')
sub=lambda p:({L:v for L,v in sig.items() if L.startswith(p)},cl)
f=lambda r:f'{r[0]}/{r[1]} = {r[0]/r[1]:.4f}'
print('T1 cle publiee, tout le texte :',f(score(*sub('s'),pub)),'| plie',f(score(*sub('s'),pub,FOLD)))
T=score(*sub('s36'),key); print('T2 cle s35 sur s36 :',f(T),'| plie',f(score(*sub('s36'),key,FOLD)))
R=random.Random(20261230); r=[]
for _ in range(200):
    v=list(key.values()); R.shuffle(v); o,c=score(*sub('s36'),dict(zip(key,v))); r.append(o/c)
print('temoins : max %.4f moyenne %.4f'%(max(r),sum(r)/200)); e=T[0]/T[1]
print('REUSSITE' if e>=.85 and e>=max(r)+.30 else 'ECHEC')
