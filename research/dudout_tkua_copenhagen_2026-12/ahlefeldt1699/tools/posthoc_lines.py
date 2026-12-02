"""POST HOC, non décisif (après la mesure unique) : accord par ligne entre clé et gloses en prenant TOUS les nombres
de la ligne (couples glosés + ∅), rappel = M / len(glose). Sur l'apprentissage (G1,G3,G4) et sur G2 (déjà grillée)."""
import sys, difflib, random
from collections import defaultdict
sys.path.insert(0, 'tools')
from parse import parse_B, norm
from measure import load_key
def lines(g):
    d = defaultdict(lambda: [[], []])
    for page, L, nums, word, fl in parse_B(f'transcription/B-{g}.txt'):
        d[(page, L)][0] += nums
        if word and norm(word): d[(page, L)][1].append(norm(word))
    return [(n, ''.join(w)) for n, w in d.values() if w]
def rec(key, LS):
    M = T = 0
    for nums, g in LS:
        dd = ''.join(key.get(n, '') for n in nums)
        M += sum(b.size for b in difflib.SequenceMatcher(None, dd, g, autojunk=False).get_matching_blocks()); T += len(g)
    return M / T
key = load_key(sys.argv[1]); rnd = random.Random(7)
for gs in (['G1', 'G3', 'G4'], ['G2']):
    LS = sum((lines(g) for g in gs), [])
    ks = list(key); vs = [key[k] for k in ks]; W = []
    for i in range(50):
        v = vs[:]; rnd.shuffle(v); W.append(rec(dict(zip(ks, v)), LS))
    print(sys.argv[1], gs, f'rappel={rec(key, LS):.3f} temoins_max={max(W):.3f}')
