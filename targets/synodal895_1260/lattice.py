"""Lattice search for the f. 176v note: every combination of plausible values for the doubtful
signs, segmented into Old Russian / OCS word forms from TOROT (.conll files in src/torot, git-ignored).
Usage: python lattice.py <torot_dir> [top]"""
import sys, re, glob, itertools, math, collections
tor = sys.argv[1]; top = int(sys.argv[2]) if len(sys.argv) > 2 else 40
def norm(w):
    w = w.lower().replace('оу','у').replace('ꙋ','у').replace('ѡ','о').replace('ꙗ','ѧ').replace('я','ѧ')
    w = w.replace('ѥ','е').replace('є','е').replace('і','и').replace('ї','и').replace('ꙑ','ы').replace('ъі','ы').replace('ѕ','з').replace('ѳ','ф')
    w = re.sub('[҃-҉ⷠ-ⷿ꙯-ꙿ·.,:;]','',w)
    return w
freq = collections.Counter()
for f in glob.glob(tor+'/*.conll'):
    for l in open(f,encoding='utf-8'):
        p = l.split('\t')
        if len(p) > 2:
            w = norm(p[1])
            if w and re.fullmatch('[а-яѣѧѫѵ]+',w): freq[w] += 1
lex = collections.Counter()
for w,c in freq.items():
    lex[w] += c
    j = re.sub('[ъь]','',w)          # the note writes no jers
    if j and j != w: lex[j] += c
N = sum(lex.values())
def cost(w):
    if w in lex and (len(w) > 1 or lex[w] > 200): return -math.log(lex[w]/N) + 2.0
    return None
def seg(s):
    n = len(s); best = [(0,[])] + [None]*n
    for i in range(1,n+1):
        cands = []
        for j in range(max(0,i-12),i):
            if best[j] is None: continue
            c = cost(s[j:i])
            if c is None: c = 14.0*(i-j) if i-j <= 3 else None   # unknown stretch
            if c is None: continue
            cands.append((best[j][0]+c, best[j][1]+[s[j:i] if s[j:i] in lex else '['+s[j:i]+']']))
        best[i] = min(cands) if cands else None
    return best[n]
L1 = [['к'],['а'],['','ие','ко','и','е','те','ке'],['н','п','ю'],['и','о'],['з'],['н','р','п'],['а'],['т'],['и','г','ж','х'],['н','п','ю'],['а'],['н','р','п'],['п','р']]
L2 = [['щ','шт','ц','ч'],['б','р'],['д','л','в','ц','др','ор'],['а'],['нашеѧ']]
res = []
for combo in itertools.product(*(L1+L2)):
    s = ''.join(combo); r = seg(s)
    if r: res.append((r[0]/len(s), s, ' '.join(r[1])))
res.sort()
print(len(lex),'forms;',len(res),'combinations')
for r in res[:top]: print('%.2f  %s  ->  %s' % r)
