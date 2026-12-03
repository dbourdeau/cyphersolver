"""Lexique et bigrammes figés, tirés des Writings of J. Q. Adams (Ford) vol. 3 et 4 (1801-1816) : copies de
targets/jqa/ford_writingsofjohnqu03adam.txt et ford_writingsofjohnqu04wort.txt (origin/main 64a0ad9).
Césures « ¬/- + saut de ligne » recollées ; minuscules ; mots [a-z]+.
Lexique : fréquence >= 5 et longueur >= 3, plus une liste fermée de mots anglais de 1-2 lettres.
Bigrammes : paires de mots consécutifs (dans une même phrase, ponctuation forte = coupure), fréquence >= 1.
python3 mklex.py OUT_LEX OUT_BIG ford03 ford04"""
import re, sys, collections
SHORT = set('a i an as at be by do he if in is it me my no of on or so to up us we'.split())
c = collections.Counter(); bg = set()
for f in sys.argv[3:]:
    t = open(f, encoding='utf-8', errors='replace').read()
    t = re.sub(r'[¬-]\s*\n\s*', '', t).lower()
    for sent in re.split(r'[.;:!?()\[\]"]', t):
        ws = re.findall(r'[a-z]+', sent)
        c.update(ws); bg.update(zip(ws, ws[1:]))
lex = {w for w, n in c.items() if n >= 5 and len(w) >= 3} | SHORT
open(sys.argv[1], 'w').write('\n'.join(sorted(lex)) + '\n')
open(sys.argv[2], 'w').write('\n'.join(sorted(a + ' ' + b for a, b in bg if a in lex and b in lex)) + '\n')
