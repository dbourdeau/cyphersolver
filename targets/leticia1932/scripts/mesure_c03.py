#!/usr/bin/env python3
"""Mesure unique C03 (clé Sección I 1931 contre un clair d'époque).
Usage : mesure_c03.py CLE.tsv TRANSCRIPTION.txt CLAIR_EPOQUE.txt JOUR [SORTIE_DECODAGE]
- TRANSCRIPTION : lignes '#' ignorées ; '*mot' = chiffré (décodé par l'alphabet JOUR, sens D) ; '~mot' = ambigu (tel quel, hors
  décompte) ; autres mots = clair de l'original (tels quels). 'll' chiffré = une unité ; '?' = unité illisible (comptée fausse).
- CLAIR_EPOQUE : lignes '#' ignorées.
- Normalisation : minuscules, accents ôtés (ñ gardé), lettres seules.
- Alignement : difflib.SequenceMatcher(autojunk=False) entre le flux reconstitué (clair + chiffré décodé) et le clair d'époque.
  Une unité chiffrée est juste si tous ses caractères décodés sont dans un bloc apparié.
- S = unités chiffrées justes / unités chiffrées (y compris '?').
- 200 témoins : alphabet JOUR remplacé par une permutation (voyelles entre elles, consonnes entre elles), graine 1932.
- PASS si S >= 0,85 ET S >= max témoins + 0,30."""
import sys, re, random, difflib, unicodedata
sys.path.insert(0, __import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from decode_1931 import load_key, units

VOW = set('aeiou')

def norm(s):
    s = s.lower().replace('ñ', '\x00')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')
    s = s.replace('\x00', 'ñ')
    return re.sub(r'[^a-zñ?]', '', s)

def tokens(path):
    out = []
    for line in open(path, encoding='utf-8'):
        if line.startswith('#'):
            continue
        out += line.split()
    return out

def build(toks, table):
    """renvoie (chaîne, liste d'étiquettes par caractère : n° d'unité chiffrée ou -1), nb unités"""
    s, lab, n = [], [], 0
    for t in toks:
        if t.startswith('*'):
            for u in units(norm(t[1:])):
                p = table.get(u, '?') if u != '?' else '?'
                for c in p:
                    s.append(c); lab.append(n)
                n += 1
        else:
            for c in norm(t.lstrip('~')):
                s.append(c); lab.append(-1)
    return ''.join(s), lab, n

def score(toks, table, ref):
    a, lab, n = build(toks, table)
    ok = [True] * n
    m = [False] * len(a)
    for blk in difflib.SequenceMatcher(None, a, ref, autojunk=False).get_matching_blocks():
        for i in range(blk.a, blk.a + blk.size):
            m[i] = True
    for i, l in enumerate(lab):
        if l >= 0 and (not m[i] or a[i] == '?'):
            ok[l] = False
    return sum(ok) / n, n, a

def main():
    key, tr, clair, day = sys.argv[1:5]
    inv = load_key(key)[day]
    toks = tokens(tr)
    ref = norm(' '.join(tokens(clair)))
    S, n, a = score(toks, inv, ref)
    print(f'clé gelée ({day}, D) : {n} unités chiffrées ; S = {S:.3f}')
    rng = random.Random(1932)
    cv = [k for k in inv if inv[k] in VOW]; cc = [k for k in inv if inv[k] not in VOW]
    best = 0
    for _ in range(200):
        pv = [inv[k] for k in cv]; pc = [inv[k] for k in cc]
        rng.shuffle(pv); rng.shuffle(pc)
        t = dict(zip(cv, pv)); t.update(zip(cc, pc))
        best = max(best, score(toks, t, ref)[0])
    print(f'200 témoins (permutations voyelles/consonnes, graine 1932) : max S = {best:.3f}')
    print('CRITÈRE (S >= 0,85 ET S >= meilleur témoin + 0,30) :', 'PASS' if (S >= 0.85 and S >= best + 0.30) else 'ÉCHEC')
    if len(sys.argv) > 5:
        open(sys.argv[5], 'w', encoding='utf-8').write(a + '\n')

if __name__ == '__main__':
    main()
