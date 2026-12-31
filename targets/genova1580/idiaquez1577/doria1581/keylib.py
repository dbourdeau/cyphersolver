"""Doria 1581: table from the training pairs, decoding, folding, agreement. Standard library only."""
import re, unicodedata
from collections import Counter, defaultdict
from pathlib import Path
H = Path(__file__).resolve().parent
P = re.compile(r"^(\{\w+\}|\d+|[a-z])([+.@e|]?)([`'^v_:*~]*)(=?)$")
def split(t):
    m = P.match(t)
    if not m: raise ValueError(t)
    b, v, a, u = m.groups()
    if '*' in a: return (b + v + '*', '', a.replace('*', '')) # a small cross makes a word sign
    return b + u, v, a
def lines(name):
    return [(l.split('\t')[0], l.rstrip('\n').split('\t')[1].split()) for l in (H / name).read_text(encoding='utf8').splitlines() if '\t' in l and l[0] != '#']
def pairs():
    for name, row in lines('pairs_train.txt'):
        for x in row:
            w = x.startswith('w:'); x = x[2:] if w else x
            s, v = (x[:-4], x[-3:]) if x.startswith('35.==') else x.split('=', 1)
            if x.startswith('35.=='): s, v = '35.=', x[5:]
            yield name, s, v, w
def build():
    """whole: sign -> value. parts: base, mark, above, word -> value. Most frequent value; ties: first seen."""
    W = defaultdict(Counter); word = set()
    for _, s, v, w in pairs():
        if v == '~': continue
        W[s][v] += 1
        if w: word.add(s)
    whole = {s: c.most_common(1)[0][0] for s, c in W.items()}
    B, M, A, WD = (defaultdict(Counter) for _ in range(4))
    for s, c in W.items():
        b, m, a = split(s)
        for v, n in c.items():
            if s in word:
                if not a: WD[b + m][v] += n
                continue
            if a or not v: continue
            if m:
                M[m][v[-1]] += n
                if v[:-1]: B[b][v[:-1]] += n
            else: B[b][v] += n
    top = lambda D: {k: c.most_common(1)[0][0] for k, c in D.items()}
    B, M, WD = top(B), top(M), top(WD)
    for s, c in W.items():                        # marks above: what is left after the sign without them
        b, m, a = split(s)
        if len(a) != 1: continue
        for v, n in c.items():
            if s in word: stem = WD.get(b + m)
            else: stem = B.get(b, '') + (M.get(m, '') if m else '')
            if a == '~' and v == b: A['~']['#'] += n     # the figure itself
            elif a == ':' and stem and v[-len(stem):] == stem and v != stem: A[':']['2'] += n
            elif stem and v.startswith(stem) and len(v) > len(stem): A[a][v[len(stem):]] += n
            elif m and v[-1:] not in 'aeiou' and len(v) > 1:
                A[a][v[-1]] += n
                if b not in B and v[:-2]: B[b] = v[:-2]  # base seen only under a mark above
            elif not m and b not in B and len(v) == 2: B[b] = v[0]; A[a][v[1]] += n
    return whole, {'base': B, 'mark': M, 'above': top(A), 'word': WD}
def compose(t, p):
    b, m, a = split(t)
    if b + m in p['word']: v = p['word'][b + m]
    elif '{' in t or '*' in t: return None
    elif b in p['base'] and (not m or m in p['mark']): v = p['base'][b] + (p['mark'][m] if m else '')
    else: return None
    for x in a:
        k = p['above'].get(x)
        if k is None: return None
        v = b if k == '#' else v[0] + v if k == '2' else v + k
    return v
def decode(row, whole, p):
    return [whole[t] if whole and t in whole else compose(t, p) for t in row]
def fold(s, wide=False, strict=False):
    s = s.lower().replace('ñ', 'n').replace('ç', 'c')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if c.isascii() and (c.isalnum() or c == '?'))
    if not strict: s = s.replace('v', 'u').replace('j', 'i').replace('y', 'i')
    if wide: s = re.sub(r'(.)\1+', r'\1', s.replace('?', ''))
    return s
def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]
def agree(a, b): return 1 - lev(a, b) / max(len(a), len(b), 1)
