import re,difflib,random
exec(open('mesure.py').read().split("ref=")[0])
def rd(f):
    return {l.split()[0]:[t.rstrip('?') or '?' for t in l.split()[1:]] for l in open(f) if l.strip() and l[0]!='#'}
A,B=rd('transcription_H.txt'),rd('transcription_B.txt')
H=[k for k in B if not k.startswith('124')]
full=n(note)
b=[t for k in H for t in B[k]]
dec=lambda T,k:n(''.join(k.get(t,'') for t in T)); s=lambda a,b:difflib.SequenceMatcher(None,a,b,autojunk=False).ratio()
print('lecteur B, 9 lignes, cle gelee :',dec(b,K)); print('contre la note entiere %.4f'%s(dec(b,K),full))
random.seed(1550);L=[k for k in K if K[k]];V=[K[k] for k in L];m=0
for _ in range(2000):
    random.shuffle(V);k=dict(K);k.update(zip(L,V));m=max(m,s(dec(b,k),full))
print('meilleur de 2000 cles permutees %.4f'%m)
a=[t for k in A for t in A[k]];bb=[t for k in A for t in B[k]]
sm=difflib.SequenceMatcher(None,a,bb,autojunk=False);print('A/B 8 lignes communes : %d signes A, %d B, %d identiques'%(len(a),len(bb),sum(x.size for x in sm.get_matching_blocks())))
print([(a[i:j],bb[k:l]) for t,i,j,k,l in sm.get_opcodes() if t!='equal'])
