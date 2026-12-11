import sys, itertools, random, collections, math
sys.path.insert(0,'.')
from anneal import cl, wordset, logf, suffixes, anneal, score, show
from run1g import G
sys.stdout.reconfigure(encoding='utf-8')
GR = [(list(reversed(g)), p) for g,p in G]   # LTR reading: partial flag now applies to word END, approximate
def evalmap(groups, mp):
    return score(mp, groups)
REFL = {'R':'ل','T':'ا','S6':'و','C':'ر','B':'د','X':'ت','V':'ز','A':'ع','W':'ك','H':'ب','Z':'م','M':'ي','P':'ك','KK':'ف','LT':'ه','I':'ص','SL':'ط','E8':'ح','XB':'ش','D':'ع','K':'م'}
DIRECT = {'R':'ه','T':'ط','S6':'د','C':'ت','B':'ط','X':'خ','V':'ج','A':'ل','W':'س','H':'ح','Z':'ز','M':'م','P':'ف','KK':'ك','LT':'ر','I':'ي','SL':'ا','E8':'ب','XB':'خ','D':'ل','K':'ك'}
for name, mp in [('reflection',REFL),('direct',DIRECT)]:
    for dname, gg in [('RTL',G),('LTR',GR)]:
        print(name, dname, round(evalmap(gg, mp),1), show(gg, mp))
# free anneal both directions, same budget, compare best scores
for dname, gg in [('RTL',G),('LTR',GR)]:
    best = max((anneal(gg, {}, iters=25000, seed=s) for s in range(6)), key=lambda x:x[0])
    print('free', dname, round(best[0],1), show(gg, best[1]))
