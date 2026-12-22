"""Post hoc : accord A/B sur les caractères décodés (Levenshtein global). Usage : python3 -I -B accord_caracteres.py GEL_DIR KEY LECT_A LECT_B"""
import sys
sys.path.insert(0, sys.argv[1])
import mesure_I as M
t = M.load_key(sys.argv[2])
a = M.decode(M.read_codes(sys.argv[3])[0], t); b = M.decode(M.read_codes(sys.argv[4])[0], t)
n, m = len(a), len(b)
D = [[0]*(m+1) for _ in range(n+1)]
for i in range(n+1): D[i][0] = i
for j in range(m+1): D[0][j] = j
for i in range(1, n+1):
    for j in range(1, m+1):
        D[i][j] = min(D[i-1][j-1] + (a[i-1] != b[j-1]), D[i-1][j]+1, D[i][j-1]+1)
d = D[n][m]
print(f'len A={n} len B={m} distance={d} accord caractères = 1 - d/max = {1-d/max(n,m):.4f}')
