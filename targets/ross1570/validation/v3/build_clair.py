# PREREG-v2 — consensus de la transcription du CLAIR f. 102r-v (double passe), FIGÉ avant la transcription.
# Usage : /usr/bin/python3 -I build_clair.py CLAIR-A.txt CLAIR-B.txt [ARBITRAGE-C.tsv] > CLAIR-CONSENSUS.json
# Règles (PREREG-v2.md §3) :
#  - jetons = mots séparés par des blancs ; ponctuation .,;:!?()'" retirée ; « & » → « and » ; crochets d'abréviation gardés ;
#  - comparaison A/B après minuscules et suppression de [ ] ; alignement mot à mot (Needleman-Wunsch, +1 / -1 / -1) ;
#  - accord → mot retenu ; désaccord (substitution ou mot d'une seule passe) → litige ;
#  - litiges : si ARBITRAGE-C.tsv (3e lecture ciblée par un agent AVEUGLE au déchiffrement : « n°litige<TAB>mot ») donne
#    un mot égal à A ou à B → ce mot ; sinon → la leçon de B (passe aveugle) ; mot présent dans une seule passe et
#    non confirmé par C → retenu seulement s'il est dans B ;
#  - le taux d'accord brut A/B est publié tel quel.
import json, re, sys
def tok(p):
    s = open(p, encoding='utf-8').read().replace('&', ' and ')
    return [w for w in (re.sub(r'[.,;:!?()\'"]', '', x) for x in s.split()) if w]
def key(w): return re.sub(r'[\[\]]', '', w.lower())
A, B = tok(sys.argv[1]), tok(sys.argv[2])
C = {}
if len(sys.argv) > 3:
    for l in open(sys.argv[3], encoding='utf-8'):
        if l.strip() and not l.startswith('#'):
            i, w = l.rstrip('\n').split('\t')[:2]; C[int(i)] = w
n, m = len(A), len(B)
S = [[0] * (m + 1) for _ in range(n + 1)]
for i in range(1, n + 1): S[i][0] = -i
for j in range(1, m + 1): S[0][j] = -j
for i in range(1, n + 1):
    for j in range(1, m + 1):
        S[i][j] = max(S[i-1][j-1] + (1 if key(A[i-1]) == key(B[j-1]) else -1), S[i-1][j] - 1, S[i][j-1] - 1)
i, j, pairs = n, m, []
while i > 0 or j > 0:
    if i > 0 and j > 0 and S[i][j] == S[i-1][j-1] + (1 if key(A[i-1]) == key(B[j-1]) else -1):
        pairs.append((A[i-1], B[j-1])); i -= 1; j -= 1
    elif i > 0 and S[i][j] == S[i-1][j] - 1:
        pairs.append((A[i-1], None)); i -= 1
    else:
        pairs.append((None, B[j-1])); j -= 1
pairs.reverse()
out, lit, agree = [], [], 0
for a, b in pairs:
    if a is not None and b is not None and key(a) == key(b):
        out.append(b); agree += 1; continue
    k = len(lit); lit.append([k, a, b, C.get(k)])
    c = C.get(k)
    if c is not None and ((a is not None and key(c) == key(a)) or (b is not None and key(c) == key(b))):
        out.append(c)
    elif b is not None:
        out.append(b)
print(json.dumps({'mots': out, 'n_A': n, 'n_B': m, 'accord': agree, 'taux_accord': round(agree / max(n, m), 4), 'litiges': lit}, ensure_ascii=False, indent=0))
