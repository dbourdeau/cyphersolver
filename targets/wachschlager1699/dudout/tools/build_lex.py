#!/usr/bin/env python3
"""Construit le lexique de la metrique W (Wachschlager 1699).
usage: build_lex.py MINFREQ OUT
Sources (toutes independantes de la lettre de 1699) :
 - lang/corpora/de-dta-1630-1670.txt (cyphersolver) : mots de longueur >= 3 et frequence >= MINFREQ
 - glose et clair de Dorffler 19/100-103 (german2026/transcription/p5_lines.jsonl, lignes non numeriques), longueur >= 3
 - dorffler-1686/c05/LEXICON.txt
 - valeurs-mots de TABLE-C06 (codes >= 146, longueur >= 3)
 - mots de 2 lettres allemands fixes (TWO) et noms propres lus dans le clair des vues 070-085 (NAMES)
"""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from wmetric import norm

CS = '/Users/bdudout/Documents/Veille cyber/_shared/cyphersolver'
DOR = '/Users/bdudout/Documents/Veille cyber/dechiffrements-europe/dorffler-1686'
TWO = 'an in zu so es er ob da wo im am um ab du wi ia ie al eh'.split()
NAMES = ('elbing elbinga berlin brandenburg sachsen sachsische litthauen polen pohlen posen lemberg sambor stryi dolyna '
         'kamieniec camieniec mazeppa moscau czar czaar tartar tartarn turcken ukrain kiow danzig krakau cracau warschau '
         'sedlnicki sedlnitzki malachowski radziwil radziwill lubomirski sapieha furstenberg bose schweden konig konigl '
         'cardinal primas senat senatus consilium mediation restitution envoye resident storren preussen churfurst').split()


def words(text):
    return [norm(w) for w in re.findall(r"[A-Za-zÄÖÜäöüßſÀ-ÿ]+", text)]


def main():
    minfreq = int(sys.argv[1]); out = sys.argv[2]
    c = collections.Counter()
    with open(f'{CS}/lang/corpora/de-dta-1630-1670.txt', encoding='utf-8', errors='ignore') as f:
        for line in f:
            c.update(w for w in words(line) if len(w) >= 3)
    lex = {w for w, n in c.items() if n >= minfreq}
    for l in open(f'{CS}/research/dudout_dorffler1773/german2026/transcription/p5_lines.jsonl', encoding='utf-8'):
        d = json.loads(l)
        if not re.search(r'\d', d['text']):
            lex.update(w for w in words(d['text']) if len(w) >= 3)
    lex.update(w for w in (norm(x) for x in open(f'{DOR}/c05/LEXICON.txt', encoding='utf-8')) if len(w) >= 3)
    t = json.load(open(f'{DOR}/c06/TABLE-C06.json', encoding='utf-8'))
    lex.update(norm(v) for k, v in t.items() if not k.startswith('_') and int(k) >= 146 and len(norm(v)) >= 3)
    lex.update(TWO); lex.update(norm(n) for n in NAMES)
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(sorted(lex)) + '\n')
    print(out, len(lex))


if __name__ == '__main__':
    main()
