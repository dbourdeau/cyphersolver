"""Mesure unique (PREREG-B1699.md). Portion réservée = B-G2 (v054-055, v064-065, v119-120, v272).
S = Σ_lignes M / Σ_lignes max(len(dec), len(glose)) ; par ligne : dec = concat(clé[n]) des nombres des couples glosés
(lecture B-G2), glose = concat(mots glosés normalisés) ; M = caractères appariés (difflib, autojunk=False).
Témoins : 200 clés obtenues en permutant les valeurs de la clé entre ses entrées (graine 20261202).
Usage : measure.py <clé.json> [--tsv clé.tsv]"""
import sys, json, random, difflib
from collections import defaultdict
sys.path.insert(0, 'tools')
from parse import parse_B, norm
def load_key(path):
    if path.endswith('.tsv'):
        k = {}
        for ln in open(path, encoding='utf-8'):
            if ln.startswith('#') or ln.startswith('code'): continue
            f = ln.rstrip('\n').split('\t')
            if len(f) >= 2 and f[0].isdigit():
                v = '' if f[1] == 'vide' else norm(f[1].split('[')[0])
                k[f[0]] = v
        return k
    return json.load(open(path))
lines = defaultdict(lambda: [[], []])
for page, L, nums, word, fl in parse_B('transcription/B-G2.txt'):
    if word and norm(word):
        lines[(page, L)][0] += nums; lines[(page, L)][1].append(norm(word))
LINES = [(n, ''.join(w)) for n, w in lines.values()]
def score(key):
    M = T = 0
    for nums, g in LINES:
        d = ''.join(key.get(n, '') for n in nums)
        sm = difflib.SequenceMatcher(None, d, g, autojunk=False)
        M += sum(b.size for b in sm.get_matching_blocks()); T += max(len(d), len(g))
    return M / T if T else 0
if __name__ == '__main__':
    key = load_key(sys.argv[1])
    s = score(key)
    rnd = random.Random(20261202); ks = list(key); vs = [key[k] for k in ks]; W = []
    for i in range(200):
        v = vs[:]; rnd.shuffle(v); W.append(score(dict(zip(ks, v))))
    print(f'clé={sys.argv[1]} lignes={len(LINES)} S={s:.4f} temoins_max={max(W):.4f} moy={sum(W)/len(W):.4f}')
    print('PASS' if s >= 0.85 and s >= max(W) + 0.30 else 'FAIL')
