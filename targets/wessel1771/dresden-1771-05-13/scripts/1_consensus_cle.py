import sys,os,collections,difflib,json
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from commun import *
A,B=lire('transcriptions/A/signes.tsv'),lire('transcriptions/B/signes.tsv')
g=lire('transcriptions/G2/clair.tsv'); g['s35_L04']=g['s35_L04'].replace('maią!','maias')
cons={};tot=acc=0;des=[]
for L in A:
    a=signes(A[L]); b=[x for x in signes(B[L]) if x!='/']; pos=[i for i,x in enumerate(a) if x!='/']; s=[a[i] for i in pos]
    for i,j in nw(s,b):
        tot+=1; x=s[i] if i is not None else '-'; y=b[j] if j is not None else '-'
        if x==y: acc+=1
        else:
            des.append((L,i,x,y))
            if i is not None: a[pos[i]]='?'
            else: sys.exit('insertion a traiter '+L)
    cons[L]=a
print('accord A/B',acc,'/',tot,round(acc/tot,4)); [print(*d) for d in des]
with open('mesure/consensus.tsv','x') as f:
    for L in cons: f.write(L+'\t'+' '.join(cons[L])+'\n')
with open('mesure/clair_final.tsv','x') as f:
    for L in cons: f.write(L+'\t'+g[L].replace('!','')+'\n')
V=collections.defaultdict(collections.Counter);nm=0
for L in cons:
    if not L.startswith('s35'): continue
    w=[x.split() for x in ' '.join(cons[L]).split('/')]; w=[x for x in w if x]
    c=[norm(x) for x in g[L].replace('!','').replace("'",'').split()]; c=[x for x in c if x]
    for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,list(map(len,w)),list(map(len,c)),False).get_opcodes():
        if t=='equal':
            for x,y in zip(w[i1:i2],c[j1:j2]):
                nm+=1
                for s,l in zip(x,y):
                    if s!='?': V[s][l]+=1
print('mots appris',nm)
with open('mesure/cle_apprise_s35.tsv','x') as f:
    f.write('sign\tletter\tvotes\n')
    for s in sorted(V):
        m=V[s].most_common(); k=m[0][0] if len(m)==1 or m[0][1]>m[1][1] else '?'
        f.write(f"{s}\t{k}\t{' '.join(f'{a}{b}' for a,b in m)}\n")
