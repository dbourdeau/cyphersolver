"""Mesure pré-enregistrée (PREREG-0312.md).
python3 measure.py TABLE TRANSCRIPTION LEXIQUE BIGRAMMES [--decode]
Table seule (aucune surcouche). Le message est une seule suite de groupes (sauts de ligne ignorés).
1) Segmentation : un « mot » = concaténation des valeurs de 1 à 6 groupes consécutifs valués, présente dans le lexique ;
   programmation dynamique qui maximise le nombre de groupes couverts (à égalité : moins de mots).
2) Un groupe compte comme « anglais plausible » si son mot forme, avec le mot voisin immédiat (gauche ou droite, sans
   trou entre eux), un bigramme attesté dans le corpus Ford.
MESURE = groupes plausibles / groupes valués. Témoins : 200 tables, colonne des valeurs permutée entre les nombres
(graine 20261203). Réussite : MESURE >= 0,85 ET >= max des témoins + 0,30."""
import re, sys, random, itertools
tabf, trf, lexf, bgf = sys.argv[1:5]
LEX = set(l.strip() for l in open(lexf, encoding='utf-8') if l.strip())
BG = set(l.strip() for l in open(bgf, encoding='utf-8') if l.strip())

def load_table(f):
    t = {}
    for l in open(f, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        p = l.rstrip('\n').split('\t')
        if p[0].isdigit(): t[int(p[0])] = p[1]
    return t

def variants(v, plural):
    v = v.lower().replace('?', '')
    m = re.match(r'^(\S+) \(.*\)$', v)
    if m: v = m.group(1)
    out = set()
    for alt in v.split('/'):
        out.add(re.sub(r'[()]', '', alt)); out.add(re.sub(r'\([^)]*\)', '', alt))
    out = {re.sub(r'[^a-z0-9 ]', '', o).strip() for o in out}
    out = {o for o in out if o}
    if plural:
        out |= {o + 's' for o in out} | {o + 'es' for o in out} | {o[:-1] + 'ies' for o in out if o.endswith('y')}
    return out

def isword(s):
    if ' ' in s: return all(isword(x) for x in s.split())
    return s in LEX or s.isdigit()

def groups(f):
    g = []
    for l in open(f, encoding='utf-8'):
        if l.startswith('#') or not l.strip(): continue
        for t in l.split()[1:]:
            m = re.match(r'(\d+)', t)
            g.append((int(m.group(1)), '<>' in t) if m and '?' not in t else (None, False))
    return g

def score(tab, G):
    V = [variants(tab[n], pl) if (n is not None and n in tab) else None for n, pl in G]
    N = len(G); best = [(0, 0)] * (N + 1); back = [None] * (N + 1)
    for i in range(N):
        if back[i + 1] is None or best[i] > best[i + 1]:
            best[i + 1] = best[i]; back[i + 1] = (i, None)
        for j in range(i + 1, min(N, i + 6) + 1):
            if V[j - 1] is None: break
            ws = {''.join(c) for c in itertools.product(*V[i:j])}
            if j - i > 1: ws = {w for w in ws if ' ' not in w}
            ws = {w for w in ws if isword(w)}
            if ws:
                cand = (best[i][0] + (j - i), best[i][1] - 1)
                if cand > best[j]: best[j] = cand; back[j] = (i, ws)
    segs = []; j = N
    while j > 0:
        i, ws = back[j]; segs.append([i, j, ws]); j = i
    segs = segs[::-1]
    def last(w): return w.split()[-1]
    def first(w): return w.split()[0]
    def pair(a, b): return any(last(x) + ' ' + first(y) in BG for x in a for y in b)
    plaus = 0; flags = []
    for k, (i, j, ws) in enumerate(segs):
        ok = False
        if ws:
            if k > 0 and segs[k-1][2] and pair(segs[k-1][2], ws): ok = True
            if k + 1 < len(segs) and segs[k+1][2] and pair(ws, segs[k+1][2]): ok = True
        flags.append(ok)
        if ok: plaus += j - i
    valued = sum(1 for v in V if v is not None)
    return plaus, valued, N, segs, flags

if __name__ == '__main__':
    tab = load_table(tabf); G = groups(trf)
    p, valued, N, segs, flags = score(tab, G)
    print(f'groupes {N} ; valués {valued} (couverture {valued/N:.3f}) ; plausibles {p} ; MESURE = {p/valued:.3f}')
    nums = sorted(tab); vals = [tab[k] for k in nums]; rnd = random.Random(20261203); ctrl = []
    for _ in range(200):
        rnd.shuffle(vals); p2, v2, _, _, _ = score(dict(zip(nums, vals)), G); ctrl.append(p2 / v2)
    ctrl.sort()
    print(f'témoins (200 permutations) : max {ctrl[-1]:.3f} ; médiane {ctrl[100]:.3f} ; seuil {max(0.85, ctrl[-1] + 0.30):.3f}')
    m = p / valued
    print('VERDICT :', 'RÉUSSI' if (m >= 0.85 and m >= ctrl[-1] + 0.30) else 'ÉCHEC')
    if '--decode' in sys.argv:
        for (i, j, ws), ok in zip(segs, flags):
            nums_ = ' '.join(str(G[k][0]) + ('<>' if G[k][1] else '') for k in range(i, j))
            print(f'{nums_:<28} => ' + ('/'.join(sorted(ws)) + ('' if ok else '   [mot isolé]') if ws else '‹' + ' '.join(tab.get(G[k][0], '?') if G[k][0] is not None else '?' for k in range(i, j)) + '›'))
