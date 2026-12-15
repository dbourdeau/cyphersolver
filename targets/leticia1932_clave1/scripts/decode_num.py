#!/usr/bin/env python3
# EN: mechanical decoding of a numeric telegram with a frozen number->plaintext key (comments in French).
"""C02 — décodage mécanique d'un télégramme numérique par une clé gelée (nombre -> clair).
Usage : decode_num.py CLE.tsv TRANSCRIPTION.txt
CLE.tsv : une ligne « nombre<TAB>clair » (clair = lettre, groupe ou mot ; lignes # ignorées).
Sortie : un jeton décodé par nombre, séparés par « | » ; nombre absent de la clé -> ‹n›."""
import sys

def load_key(path):
    k = {}
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        n, v = line.rstrip('\n').split('\t')[:2]
        assert int(n) not in k, f'nombre en double dans la clé : {n}'
        k[int(n)] = v.strip()
    return k

def load_nums(path):
    out = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('#') or not line.strip():
            continue
        out += [int(x) for x in line.strip().strip('-').split('-')]
    return out

def decode(key, nums):
    return [key.get(n, f'‹{n}›') for n in nums]

if __name__ == '__main__':
    key, nums = load_key(sys.argv[1]), load_nums(sys.argv[2])
    print('|'.join(decode(key, nums)))
