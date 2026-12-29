# compare latin.txt with the CoMMA machine text on letter skeletons; print every place they differ by 3+ letters
import re, sys, difflib
sys.path.insert(0, 'C:/Users/dbour/comma-corpus/stage2')
sys.argv = ['x']
from m import norm
H = 'C:/Users/dbour/cypher-wt-losttexts/research/comma_lost_texts_2026-12-28/troyes862/'
mach = open(H + 'sub_umbra_illius_machine_text.txt', encoding='utf8').read().split('\n', 2)[2]
mach = mach[mach.index('ub umbra'):]
lat = re.sub(r'\[8\d[rv][ab]\]|^\d+\. ', '', open(H + 'latin.txt', encoding='utf8').read(), flags=re.M).replace('christ', 'xp')
def sk(t):
    out = []; pos = []
    for w in re.finditer(r'\S+', t):
        s = norm(w[0]); out.append(s); pos += [w.start()] * len(s)
    return ''.join(out), pos
a, pa = sk(mach); b, pb = sk(lat)
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
print('skeletons', len(a), len(b), 'ratio %.3f' % sm.ratio())
n = 0
for op, i, j, k, l in sm.get_opcodes():
    if op != 'equal' and (max(j - i, l - k) >= 5 or j - i >= 3):
        n += 1
        print(op, '| machine:', mach[pa[max(i - 1, 0)]:pa[min(j, len(pa) - 1)] + 8].replace('\n', ' / ')[:80], '| mine:', lat[pb[max(k - 1, 0)]:pb[min(l, len(pb) - 1)] + 8].replace('\n', ' ')[:80])
print(n, 'places')
print('words', len(re.findall(r'[a-zA-Z]+', lat)))
