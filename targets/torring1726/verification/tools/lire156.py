# lecture des copies : pages -> suite de jetons (nombre, glose) ou '#' (clair) ; w = 8 ; barres exclues ; marges a part (page + 'm')
import re, unicodedata, itertools
def norm(s):
    s = s.lower().replace('ß', 'ss').replace('ä', 'a').replace('ö', 'o').replace('ü', 'u')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if c.isalpha() and c.isascii())
    return s.replace('j', 'i').replace('y', 'i').replace('v', 'u')
NB = re.compile(r'^\(?[0-9w_?()/]*[0-9w_][0-9w_?()/]*\)?$')
def lectures(t):
    t = t.replace('?', '')
    if '_' in t: return frozenset()
    if re.match(r'^\([0-9w]+\)$', t): t = t[1:-1]
    parts = re.findall(r'\(([^)]*)\)|([0-9w])', t); o = [a.split('/') if a else [c] for a, c in parts]
    return frozenset(x for x in (''.join(y).replace('w', '8') for y in itertools.product(*o)) if x.isdigit())
def elargir(s): return frozenset(''.join(y) for x in s for y in itertools.product(*[('0', '8') if c == '0' and i else (c,) for i, c in enumerate(x)]))
def lire(f, lignes=False, flou=False):
    P = {}; L = []
    for l in open(f, encoding='utf-8'):
        l = l.rstrip('\n')
        m = re.match(r'^(W1\d\d_\d{3}[GD])\.(m?)(\w+):\s*(.*)$', l)
        if not m: continue
        pg = m[1] + ('m' if m[2] else ''); s = m[4]
        s = re.sub(r'\s#\s.*$', '', s); s = re.sub(r'\[barre:[^\]]*\](=\S+)?', ' ', s); s = re.sub(r'\[date[^\]]*\]', ' {d} ', s)
        s = re.sub(r'\[ajout:([^\]]*)\]', r' \1 ', s); s = re.sub(r'\[([0-9w?() ]+)\]=\S+', r' \1 ', s); s = s.replace('[marge]', ' ')
        T = []
        for t in s.split():
            t = t.strip('.,;:'); n, _, g = t.partition('=')
            if n and NB.match(n) and (re.search(r'\d', n) or len(n) > 1): T.append((elargir(lectures(n)) if flou else lectures(n), g))
            elif re.search(r'[A-Za-z{]', t): T.append('#')
        P.setdefault(pg, []).extend(T); L.append((pg, m[2] + m[3], T, m[4]))
    return (P, L) if lignes else P
def aligner(x, y):
    n, m = len(x), len(y); D = [[0] * (m + 1) for _ in range(n + 1)]
    def ok(a, b): return 1 if a == '#' and b == '#' else 10 if a != '#' and b != '#' and a[0] & b[0] else 0
    for i in range(n - 1, -1, -1):
        for j in range(m - 1, -1, -1): D[i][j] = max(D[i+1][j], D[i][j+1], D[i+1][j+1] + ok(x[i], y[j]))
    i = j = 0; r = []
    while i < n and j < m:
        k = ok(x[i], y[j])
        if k and D[i][j] == D[i+1][j+1] + k: r.append((x[i], y[j])); i += 1; j += 1
        elif D[i][j] == D[i+1][j+1] and x[i] != '#' and y[j] != '#': r.append((x[i], y[j])); i += 1; j += 1
        elif D[i][j] == D[i+1][j]: r.append((x[i], None)); i += 1
        else: r.append((None, y[j])); j += 1
    return r + [(a, None) for a in x[i:]] + [(None, b) for b in y[j:]]
def commun(a, b):
    if a in (None, '#') or b in (None, '#'): return None
    k = sorted(a[0] & b[0], key=lambda z: (len(z), z)); return k[0] if k else None
