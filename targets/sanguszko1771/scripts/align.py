"""Align cipher sign lines with gloss letter lines (DP, one sign <-> one letter, with gaps). Training lines only by default."""
import re, sys, unicodedata
from collections import defaultdict, Counter
F = str.maketrans('ąćęłńóśźż', 'acelnoszz')
def load_cipher(p):
    out = []
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or ':' not in l: continue
        body = l.split(':', 1)[1].split('#')[0]
        toks = re.findall(r'\{[^}]*\}|\[[^\]]*\]|[^.\s]', body)
        out.append([t[1:-1].split('/')[0] if t.startswith('{') else t for t in toks])
    return out
def load_gloss(p, fold=True):
    out = []
    for l in open(p, encoding='utf-8'):
        if l.startswith('#') or ':' not in l: continue
        t = l.split(':', 1)[1].lower()
        if fold: t = t.translate(F)
        out.append(re.sub('[^a-ząćęłńóśźż]', '', t))
    return out
def align(signs, letters, M=None):
    n, m = len(signs), len(letters); INF = 10**9
    D = [[INF]*(m+1) for _ in range(n+1)]; P = [[None]*(m+1) for _ in range(n+1)]
    D[0] = list(range(m+1))
    for i in range(1, n+1): D[i][0] = i
    for i in range(1, n+1):
        for j in range(1, m+1):
            c = 0 if (M and M.get(signs[i-1]) == letters[j-1]) else (0.6 if not M else 1)
            opts = [(D[i-1][j-1]+c, 'm'), (D[i-1][j]+1, 'd'), (D[i][j-1]+1, 'i')]
            D[i][j], P[i][j] = min(opts)
    i, j, pairs = n, m, []
    while i > 0 or j > 0:
        op = P[i][j] if i > 0 and j > 0 else ('d' if i > 0 else 'i')
        if op == 'm': pairs.append((signs[i-1], letters[j-1])); i -= 1; j -= 1
        elif op == 'd': pairs.append((signs[i-1], '-')); i -= 1
        else: pairs.append(('-', letters[j-1])); j -= 1
    return pairs[::-1]
