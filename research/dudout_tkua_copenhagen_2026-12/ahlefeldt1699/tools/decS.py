"""Décode un fichier A (nombres) avec la clé S (260610) ; variante 6->8 pour les nombres marqués * ou inconnus."""
import sys
sys.path.insert(0, 'tools')
from parse import parse_A
K = {}
for ln in open('key/CLE-S-v2.copie.tsv', encoding='utf-8'):
    f = ln.rstrip('\n').split('\t')
    if len(f) >= 2 and f[0].isdigit(): K[f[0]] = '·' if f[1] == 'vide' else f[1]
A = parse_A(sys.argv[1]); pages = sys.argv[2:] or list(A)
for p in pages:
    print('#', p)
    for L, toks in A[p]:
        out = []
        for t in toks:
            n = t.rstrip('*')
            if n in K: out.append(K[n] + ('*' if t.endswith('*') else ''))
            elif n == '/': out.append('/')
            else: out.append('<' + t + '>')
        print(L, ' '.join(out))
