"""Run tools/classdecode.py with the unregistered la-recipes model (built from lang/corpora/la-recipes.txt).

python work/cdl.py <file> [--top N] [--lex work/lex_latrecipes.txt]
The model is built once (order 5, norm latin, spaces) and cached as work/la-recipes.o5.sp.npy/.json.
classdecode is called with model id 'la' (so its scheme is 'latin'), but lm.load is patched to return la-recipes.
The corpus is also passed as --corpus for the word-frequency prior.
"""
import sys, os, json
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(HERE, '..', 'tools'))
import numpy as np
from lang import lm

CORPUS = os.path.join(ROOT, 'lang', 'corpora', 'la-recipes.txt')
CACHE = os.path.join(HERE, 'la-recipes.o5.sp')


def build():
    alpha = lm.alphabet('latin', True)
    if os.path.exists(CACHE + '.npy'):
        return lm.DenseLM(np.load(CACHE + '.npy'), 5, alpha, json.load(open(CACHE + '.json')))
    text = lm.norm(open(CORPUS, encoding='utf-8').read(), 'latin', True)
    m = lm.DenseLM.build(text, 5, alpha, dict(model='la-recipes', chars=len(text), norm='latin'))
    m.save(CACHE)
    return m


if __name__ == '__main__':
    M = build()
    if len(sys.argv) > 1 and sys.argv[1] == '--score':
        for t in sys.argv[2:]:
            print('%.3f  %s' % (M.per_char(lm.norm(t, 'latin')), t))
        sys.exit()
    lm.load = lambda *a, **k: M
    import classdecode
    sys.argv = ['classdecode', 'la'] + sys.argv[1:] + ['--corpus', CORPUS]
    classdecode.main()
