"""[RÉPLICATION P0007 : apprentissage = P0002-P0006, P0008-P0011 ; graines 20261230+i ; sorties K1prime.json ; reste identique à mesure/scripts/learn_k1.py]
PHASE 1 : estimation de K1 (figures hors K0) sur l'APPRENTISSAGE SEUL (P0002-P0009 + P0011, lecteurs A et B).
K0 (Morier 1808, key.json, 62 figures) est gelée. Les figures inconnues sont libres : une des 24 lettres normalisées
(i/j et u/v fusionnés) ou NULL (figure sans valeur), NULL coûtant C_NULL nats par occurrence (équivalent du coût moyen d'un caractère).
Objectif : log-vraisemblance 5-grammes (Witten-Bell, corpus anglais figé) du texte décodé, A + B.
Méthode : 40 recuits simulés (graines 20261230+i, 3000 pas, T 2.0 -> 0.05 géométrique), polissage coordonnée par coordonnée.
N'ouvre JAMAIS P0010."""
import sys, json, math, random, collections
sys.path.insert(0, '/Users/bdudout/Documents/cypher/dechiffrements-europe/malcolm-1810-ior-ps-9-67-88/replication-P0007/scripts')
import mlib

C_NULL = 2.2
RESTARTS = 40
STEPS = 3000
LETTERS = list('abcdefghiklmnopqrstuwxyz')
CHOICES = LETTERS + ['']

K0 = mlib.load_key0()
lm = mlib.LM(open(mlib.REP + '/sorties/lm_corpus.txt').read().strip())
assert mlib.HELD not in mlib.LEARN

# chunks : suites de mots chiffrés ininterrompues (coupées par mot en clair / nomenclateur / fin de page)
chunks = []   # chaque chunk = liste de mots (listes de figures)
for reader in 'AB':
    for page in mlib.LEARN:
        cur = []
        for it in mlib.parse_page(page, reader):
            if it[0] == 'word':
                w = it[1]
                if (len(w) == 1 and w[0] in mlib.NOMEN) or w in ([86, 74], [40, 87]):
                    if cur: chunks.append(cur); cur = []
                    continue
                cur.append(w)
            else:
                if cur: chunks.append(cur); cur = []
        if cur: chunks.append(cur)

unknown = sorted(set(f for ch in chunks for w in ch for f in w if f not in K0 and 3 <= f <= 99))
# mots contenant une figure hors K0 et hors plage 3-99 : écartés de l'apprentissage
def usable(w):
    return all((f in K0) or (3 <= f <= 99) for f in w)
chunks2 = []
for ch in chunks:
    cur = []
    for w in ch:
        if usable(w):
            cur.append(w)
        else:
            if cur: chunks2.append(cur); cur = []
    if cur: chunks2.append(cur)
chunks = chunks2
occ = collections.Counter(f for ch in chunks for w in ch for f in w if f in unknown)
chunks_with = {f: sorted(set(i for i, ch in enumerate(chunks) for w in ch if f in w)) for f in unknown}
print('chunks', len(chunks), 'figures inconnues', unknown)
print('occurrences (A+B)', dict(occ))

def chunk_text(ch, assign):
    out = []
    nulls = 0
    for w in ch:
        s = ''
        for f in w:
            v = K0[f] if f in K0 else assign[f]
            if v == '' and f not in K0:
                nulls += 1
            s += v
        if s:
            out.append(s)
    return ' ' + ' '.join(out) + ' ', nulls

def chunk_score(i, assign):
    t, nn = chunk_text(chunks[i], assign)
    return lm.score(t) - C_NULL * nn

def total(assign):
    return sum(chunk_score(i, assign) for i in range(len(chunks)))

def run(seed):
    rng = random.Random(seed)
    assign = {f: rng.choice(CHOICES) for f in unknown}
    cs = [chunk_score(i, assign) for i in range(len(chunks))]
    cur = sum(cs)
    T0, T1 = 2.0, 0.05
    for s in range(STEPS):
        T = T0 * (T1 / T0) ** (s / (STEPS - 1))
        f = rng.choice(unknown)
        old = assign[f]
        new = rng.choice(CHOICES)
        if new == old:
            continue
        assign[f] = new
        idx = chunks_with[f]
        newsc = {i: chunk_score(i, assign) for i in idx}
        d = sum(newsc[i] - cs[i] for i in idx)
        if d >= 0 or rng.random() < math.exp(d / T):
            for i in idx:
                cs[i] = newsc[i]
            cur += d
        else:
            assign[f] = old
    # polissage
    improved = True
    while improved:
        improved = False
        for f in unknown:
            old = assign[f]
            best, bestd = old, 0.0
            idx = chunks_with[f]
            base = sum(cs[i] for i in idx)
            for c in CHOICES:
                if c == old:
                    continue
                assign[f] = c
                sc = sum(chunk_score(i, assign) for i in idx)
                if sc - base > bestd + 1e-9:
                    best, bestd = c, sc - base
            assign[f] = best
            if best != old:
                improved = True
                for i in idx:
                    cs[i] = chunk_score(i, assign)
    return total(assign), dict(assign)

results = []
for r in range(RESTARTS):
    sc, a = run(20261230 + r)
    results.append((sc, a))
    print('restart %2d  score %.2f' % (r, sc), flush=True)
results.sort(key=lambda x: -x[0])
best_sc, best = results[0]
print('MEILLEUR', best_sc)
# stabilité
stab = {}
for f in unknown:
    c = collections.Counter(a[f] for sc, a in results)
    stab[f] = {'valeur': best[f], 'part_des_restarts': c[best[f]] / len(results),
               'repartition': {(k or 'NULL'): v for k, v in c.most_common()}, 'occurrences_A+B': occ[f]}
for f in unknown:
    print(f, repr(best[f]), stab[f]['part_des_restarts'], stab[f]['occurrences_A+B'], stab[f]['repartition'])
K1 = dict(K0)
for f in unknown:
    K1[f] = best[f]
out = {'note': 'K1 = K0 (Morier 1808, gelée) + figures estimées sur apprentissage seul ; valeur "" = figure nulle',
       'K0_sha256': mlib.sha(mlib.KEY0_PATH), 'score_apprentissage': best_sc, 'C_NULL': C_NULL,
       'restarts': RESTARTS, 'steps': STEPS, 'nouvelles_figures': {str(f): best[f] for f in unknown},
       'stabilite': {str(f): stab[f] for f in unknown}, 'map': {str(k): K1[k] for k in sorted(K1)}}
json.dump(out, open(mlib.REP + '/sorties/K1prime.json', 'w'), indent=1, sort_keys=True, ensure_ascii=False)
print('écrit K1.json', mlib.sha(mlib.REP + '/sorties/K1prime.json'))
