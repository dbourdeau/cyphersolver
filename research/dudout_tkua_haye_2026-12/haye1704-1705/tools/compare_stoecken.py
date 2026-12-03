# compare_stoecken.py : recouvrement code→valeur entre KEY-TRAIN (haye-1705) et la clé Stöcken 1700 (KEY-ALL.json) ; descriptif, sans fusion
import sys,os,json,random; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from metric import *
A=json.load(open('key/KEY-TRAIN.json')); B=json.load(open(sys.argv[1]))
B={k:norm(v) for k,v in B.items() if isinstance(v,str)}
com=sorted(set(A)&set(B),key=lambda x:(len(x),x))
eq=[c for c in com if A[c]==B[c]]
near=[c for c in com if A[c]!=B[c] and (A[c] in B[c] or B[c] in A[c] or lev(A[c],B[c])<=1)]
diff=[c for c in com if c not in eq and c not in near]
print(f'haye {len(A)} codes ; stoecken {len(B)} codes ; communs {len(com)} ; identiques {len(eq)} ; proches (inclusion ou lev<=1) {len(near)} ; différents {len(diff)}')
# hasard : même calcul avec valeurs Stöcken permutées
rnd=random.Random(1); ks=list(B); vs=[B[k] for k in ks]; R=[]
for _ in range(200):
    rnd.shuffle(vs); Bp=dict(zip(ks,vs)); R.append(sum(1 for c in com if A[c]==Bp[c] or A[c] in Bp[c] or Bp[c] in A[c] or lev(A[c],Bp[c])<=1))
print('hasard (200 permutations) identiques+proches : max',max(R),'moy',round(sum(R)/len(R),1))
print('IDENTIQUES', ' '.join(f'{c}={A[c]}' for c in eq))
print('PROCHES', ' '.join(f'{c}={A[c]}/{B[c]}' for c in near))
print('DIFFERENTS', ' '.join(f'{c}={A[c]}/{B[c]}' for c in diff))
# clé Stöcken appliquée telle quelle à l'entraînement haye (descriptif, post-mesure)
P=load_passages('transcription/T-TRAIN.txt',['transcription/gA','transcription/gB'],set(open('measure/TRAIN.txt').read().strip().split(',')))
S,M=score_align(P,B); W=max(score_align(P,w)[0] for w in witnesses(B,50,7))
print(f'clé Stöcken 1700 sur les 12 pages d entraînement 1705 : S={S:.3f} (M={M}) témoins max {W:.3f}')
