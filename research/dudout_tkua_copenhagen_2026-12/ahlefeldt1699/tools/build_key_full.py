"""Construit la clé K-gloss à partir des couples glose→nombres des lettres d'APPRENTISSAGE (B-G1, B-G3, B-G4).
Version COMPLÈTE (après la mesure) : inclut B-G2. Segmentation EM simple : un mot glosé sur k nombres est découpé en k morceaux contigus
maximisant la cohérence avec les valeurs déjà vues. Sortie : key/K-GLOSS-COMPLET.tmp.json {num: valeur}."""
import sys, json, math, itertools
from collections import Counter, defaultdict
sys.path.insert(0, sys.argv[1] if len(sys.argv) > 1 else 'tools')
from parse import parse_B, norm
P = []
for g in ['G1', 'G2', 'G3', 'G4']:
    P += parse_B(f'transcription/B-{g}.txt')
pairs = [(p[2], norm(p[3])) for p in P if p[3] and norm(p[3])]
cnt = defaultdict(Counter)
for nums, w in pairs:
    if len(nums) == 1: cnt[nums[0]][w] += 1
def splits(w, k):
    if k == 1: yield (w,); return
    for cuts in itertools.combinations(range(1, len(w)), k - 1):
        b = (0,) + cuts + (len(w),)
        yield tuple(w[b[i]:b[i+1]] for i in range(k))
nmulti = Counter(n for nums, w in pairs if len(nums) > 1 for n in nums)
for it in range(6):
    new = defaultdict(Counter)
    for nums, w in pairs:
        if len(nums) == 1:
            new[nums[0]][w] += 1 if len(w) <= 4 or nmulti[nums[0]] < 3 else 0.2; continue
        if len(nums) > len(w): continue
        best, bs = None, -1e9
        for sp in splits(w, len(nums)):
            s = sum(math.log((cnt[n][part] + 0.02) / (sum(cnt[n].values()) + 1)) for n, part in zip(nums, sp))
            if s > bs: bs, best = s, sp
        for n, part in zip(nums, best): new[n][part] += 1
    cnt = new
key = {n: c.most_common(1)[0][0] for n, c in cnt.items()}
json.dump(dict(sorted(key.items(), key=lambda x: int(x[0]))), open('key/K-GLOSS-COMPLET.tmp.json', 'w'), ensure_ascii=False, indent=0)
print(len(key), 'entrées')
