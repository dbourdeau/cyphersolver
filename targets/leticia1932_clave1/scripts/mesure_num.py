#!/usr/bin/env python3
# EN: the single pre-registered measurement S and its 200 permuted-key controls (seed 1932); PASS if S>=0.85 and >= best+0.30.
"""C02 — mesure unique : S = part des nombres dont le clair décodé par la clé gelée = jeton de la référence.
Usage : mesure_num.py CLE.tsv TRANSCRIPTION.txt REF.txt
REF.txt : un jeton par nombre, séparés par « | » (même nombre de jetons que la transcription), écrit APRÈS le décodage.
Témoins : 200 clés où les clairs de la clé gelée sont permutés entre les nombres (graine 1932), même référence.
PASS si S >= 0,85 ET S >= meilleur témoin + 0,30."""
import random, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from decode_num import load_key, load_nums, decode

def norm(s):
    return s.strip().lower()

def score(key, nums, ref):
    d = decode(key, nums)
    return sum(norm(a) == norm(b) for a, b in zip(d, ref)) / len(nums)

def main():
    key, nums = load_key(sys.argv[1]), load_nums(sys.argv[2])
    ref = open(sys.argv[3], encoding='utf-8').read().strip().split('|')
    assert len(ref) == len(nums), (len(ref), len(nums))
    s = score(key, nums, ref)
    rng = random.Random(1932)
    ks, vs = list(key), list(key.values())
    best = 0.0
    for _ in range(200):
        rng.shuffle(vs)
        best = max(best, score(dict(zip(ks, vs)), nums, ref))
    ok = s >= 0.85 and s >= best + 0.30
    print(f'clé gelée : {len(nums)} nombres ; S = {s:.3f}')
    print(f'200 témoins (clairs permutés entre nombres, graine 1932) : max S = {best:.3f}')
    print('CRITÈRE (S >= 0,85 ET >= meilleur témoin + 0,30) :', 'PASS' if ok else 'ÉCHEC')

if __name__ == '__main__':
    main()
