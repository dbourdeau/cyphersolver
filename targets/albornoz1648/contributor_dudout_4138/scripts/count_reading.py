#!/usr/bin/env python3
"""Count the segmented reading (reading_src.txt): sure = plain word found in the Spanish lexicon (accents and
v/u ignored by the lexicon file only for the words listed in OLD) ; {x} = probable ; [x] = restored (excluded) ;
‹x› = unresolved ; unmatched fragments count as unresolved. Usage: python3 count_reading.py reading_src.txt lexicon.txt"""
import re, sys, unicodedata
OLD = set("vacos servir vacante acia venta estufa vuscando voces levanto vino leve haver lejos reverencia amonestando".split())
def n(w): return ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if not unicodedata.combining(c))
lex = {n(w.strip()) for w in open(sys.argv[2], encoding='utf-8')}
S = P = U = R = 0
for l in open(sys.argv[1], encoding='utf-8'):
    t = l.split(' ', 1)[1]
    R += len(re.findall(r'\[[^\]]*\]', t)); t = re.sub(r'\[[^\]]*\]', ' ', t)
    t = re.sub(r'‹[^›]*›', ' @U ', t)
    for w in t.split():
        if w == '@U': U += 1
        elif w == '|': pass
        elif w.startswith('{'): P += 1
        else:
            w2 = n(w)
            if (w2 in lex and (len(w2) >= 2 or w2 in 'aoyeu')) or w2 in OLD: S += 1
            else: U += 1
T = S + P + U
print(f'sure {S} probable {P} restored {R} unresolved {U} total(excl. restored) {T} read_share(sure) {S/T:.3f} sure+probable {(S+P)/T:.3f}')
