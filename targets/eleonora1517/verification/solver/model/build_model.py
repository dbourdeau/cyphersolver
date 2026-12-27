#!/usr/bin/env python3
"""Rebuild model.pkl for ../solve.py from the tables in this folder. Run: python3 model/build_model.py (from solver/).

counts.tsv: letter 4-gram and 3-gram counts of the two Italian texts (spelling folded as in solve.py: j=i, v=u; "_" = space).
lexicon.txt: the word list (the list of targets/bianco1466/verification/freeze/lex_italian.txt, plus words of up to 14 letters
that occur five times or more in the two texts).
The texts themselves are not here, so "solve.py plants", which cuts messages from them, cannot be run; run, shuffles and plantfile can.
"""
import os, pickle
H = os.path.dirname(os.path.abspath(__file__))
q, t = {}, {}
for l in open(os.path.join(H, 'counts.tsv'), encoding='utf-8'):
    if l.startswith('#'):
        continue
    g, n = l.rstrip('\n').split('\t')
    (q if len(g) == 4 else t)[g.replace('_', ' ')] = int(n)
lex = {w.strip() for w in open(os.path.join(H, 'lexicon.txt'), encoding='utf-8') if w.strip() and not w.startswith('#')}
pickle.dump({'q': q, 't': t, 'lex': lex, 'n': sum(q.values()) + 3, 'sample': ''}, open(os.path.join(H, '..', 'model.pkl'), 'wb'))
print('4-grams', len(q), '3-grams', len(t), 'words', len(lex))
