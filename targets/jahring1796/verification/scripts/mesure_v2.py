# UNE mesure sur L08-L15. Refuse si le resultat existe.
import sys,os,random,difflib; sys.path.insert(0,sys.argv[1]+'/scripts')
from commun import *
W=sys.argv[1]; R=W+'/MESURE_v2.txt'
if os.path.exists(R): sys.exit('deja mesure')
T=lire(W+'/transcription.txt'); H=[T['L%02d'%i] for i in range(8,16)]
ref=[norm(l.split(None,1)[1]) for l in open(W+'/reference_L08-L15.txt',encoding='utf-8') if l.startswith('L')]
k=dict(l.rstrip('\n').split('\t') for l in open(W+'/cle_gelee_v2.tsv') if not l.startswith('#'))
lm=LM(W+'/corpus_de_norm.txt'); lex={norm(x) for x in open(W+'/lexicon_de.txt',encoding='utf-8')}; lex={x for x in lex if len(x)>=4}
def acc(k):
    n=d=0
    for h,r in zip(H,ref):
        p=appl(k,h); n+=sum(b.size for b in difflib.SequenceMatcher(None,p,r,False).get_matching_blocks()); d+=max(len(p),len(r))
    return n/d
def cov(k):   # part des lettres couvertes par des mots >=4 du lexique
    n=d=0
    for h in H:
        p=appl(k,h); m=[0]*(len(p)+1)
        for i in range(1,len(p)+1):
            m[i]=m[i-1]
            for L in range(4,min(i,18)+1):
                if p[i-L:i] in lex: m[i]=max(m[i],m[i-L]+L)
        n+=m[-1]; d+=len(p)
    return n/d
def tri(k): return lm.score(''.join(appl(k,h) for h in H))
rnd=random.Random(1796); ks=sorted(k); W2=[]
for _ in range(200):
    v=[k[c] for c in ks]; rnd.shuffle(v); q=dict(zip(ks,v)); W2.append((acc(q),cov(q),tri(q)))
r=(acc(k),cov(k),tri(k))
with open(R,'w') as f:
    f.write('signes tenus a l ecart %d\n'%sum(map(len,H)))
    for i,n in enumerate(('accord caracteres','couverture lexique','log-prob trigramme')):
        x=[w[i] for w in W2]; mu=sum(x)/200; sd=(sum((a-mu)**2 for a in x)/200)**.5
        f.write('%s : %.4f | meilleur temoin %.4f | moyenne %.4f | z %.1f\n'%(n,r[i],max(x),mu,(r[i]-mu)/sd))
    a=r[0]>=.85 and r[0]>=max(w[0] for w in W2)+.30; b=all(r[i]>max(w[i] for w in W2) for i in (1,2))
    f.write('critere A (accord) : %s ; critere B (sans reference) : %s ; VERDICT : %s\n'%(a,b,'REUSSI' if a and b else 'ECHEC'))
    f.write('clair mecanique : '+' / '.join(appl(k,h) for h in H)+'\n')
print(open(R).read())
