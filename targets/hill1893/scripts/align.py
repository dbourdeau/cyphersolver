"""align.py vocab.json K transcription.txt lecture.txt -> TSV : token, n°, valeur(n−K), mot de lecture aligné, classe (clear/code/?)
Alignement par programmation dynamique : coût 0 si token == mot lu (clair) ou si la valeur Slater de token (ou de sa
racine sans s/es/ed/ing/ly) a les 4 mêmes premières lettres que le mot lu (code) ; 1 sinon."""
import json, sys, re, os
v = {int(k): w for k, w in json.load(open(sys.argv[1])).items()}
pp = next((q for q in (os.path.join(os.path.dirname(sys.argv[1]) or '.', n) for n in ('slater1890_patch.json', 'vocab_patch.json')) if os.path.exists(q)), '')
if os.path.exists(pp): v.update({int(k): w for k, w in json.load(open(pp)).items()})
K = int(sys.argv[2]); r = {}
for n, w in sorted(v.items()): r.setdefault(w, n)
T = [t for t in re.findall(r"[A-Za-z][A-Za-z'\-]*", open(sys.argv[3]).read())]
_lec = open(sys.argv[4]).read()
UNRES = {w.lower() for w in re.findall(r"‹([^›]*)›", _lec)}   # code words left unread in the reading: class 'code'
L = re.findall(r"[A-Za-z][A-Za-z'\-]*", re.sub(r'[{}‹›\[\]]', ' ', _lec))
def num(t):
    t = t.lower()
    if t in r: return r[t], ''
    for s in ('s', 'es', 'ed', 'ing', 'ly'):
        if t.endswith(s) and t[:-len(s)] in r: return r[t[:-len(s)]], s
    return None, ''
def val(t):
    n, s = num(t)
    return (v.get((n - K) % 25000), n, s) if n is not None else (None, None, '')
INF = 10**9; a, b = len(T), len(L)
D = [[INF]*(b+1) for _ in range(a+1)]; P = [[None]*(b+1) for _ in range(a+1)]
D[0][0] = 0
def cost(t, l):
    if t.lower() == l.lower(): return 0, ('code' if t.lower() in UNRES else 'clear')
    d = val(t)[0]
    if d and l.lower()[:4] == d[:4]: return 0, 'code'
    if d and len(d) <= 3 and l.lower() == d: return 0, 'code'
    return 1, '?'
for i in range(a+1):
    for j in range(b+1):
        if D[i][j] == INF: continue
        if i < a and j < b:
            c, k = cost(T[i], L[j])
            if D[i][j] + c < D[i+1][j+1]: D[i+1][j+1] = D[i][j] + c; P[i+1][j+1] = (i, j, k)
        if i < a and D[i][j] + 1 < D[i+1][j]: D[i+1][j] = D[i][j] + 1; P[i+1][j] = (i, j, 'del')
        if j < b and D[i][j] + 1 < D[i][j+1]: D[i][j+1] = D[i][j] + 1; P[i][j+1] = (i, j, 'ins')
out = []; i, j = a, b
while i or j:
    pi, pj, k = P[i][j]
    if k == 'ins': out.append(('', '', '', L[pj], 'reading-only'))
    else:
        d, n, s = val(T[pi])
        out.append((T[pi], '' if n is None else n, (d or '') + (('+' + s) if s and d else ''), L[pj] if k != 'del' else '', k))
    i, j = pi, pj
for row in reversed(out): print('\t'.join(map(str, row)))
