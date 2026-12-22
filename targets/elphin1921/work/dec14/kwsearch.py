"""Keyword-layout search: every word of a list set out in the period layout (keyword + unused letters to 13, J omitted;
remaining 12 reversed beneath; 13th stands for itself), applied to the bodies (3 dummies stripped at each end),
scored by summed quadgram log probability over all bodies. Usage: python3 kwsearch.py WORDLIST BODY1 [BODY2 ...]"""
import sys, solver
A25 = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'
def layout(word):
    top = []
    for c in word.upper():
        if c in A25 and c not in top: top.append(c)
    if not 1 <= len(top) <= 13: return None
    for c in A25:
        if len(top) == 13: break
        if c not in top: top.append(c)
    bottom = sorted([c for c in A25 if c not in top], reverse=True)
    k = {c: c for c in solver.A}
    for t, b in zip(top[:12], bottom): k[t], k[b] = b, t
    return ''.join(k[c] for c in solver.A)
def search(words, bodies):
    seen = {}
    for w in words:
        k = layout(w)
        if k is None: continue
        if k in seen: seen[k][1].append(w); continue
        s = sum(solver.score(solver.apply(k, b)) for b in bodies)
        seen[k] = [s, [w]]
    n = sum(len(b) for b in bodies)
    return sorted(((v[0]/n, v[1], k) for k, v in seen.items()), reverse=True)
if __name__ == '__main__':
    words = [w.strip() for w in open(sys.argv[1]) if w.strip().isalpha()]
    bodies = [b.upper() for b in sys.argv[2:]]
    res = search(words, bodies)
    for s, ws, k in res[:10]:
        print('%.3f %s %s' % (s, ws[:4], ' | '.join(solver.apply(k, b) for b in bodies)))
