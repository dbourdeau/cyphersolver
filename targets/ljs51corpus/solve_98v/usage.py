"""98v.10: which letters can fill S15 (_brtha) and S17 (wr_t)? Counts of every completion in the classical poetry corpus and
the Mamluk corpora, and an isomorph search of the whole cipher and of its parts for an outside copy.
Run from the repository root: PYTHONUTF8=1 python targets/ljs51corpus/solve_98v/usage.py"""
import re, sys, glob, collections
sys.path.insert(0, 'targets/ljs51corpus/solve_30v')
from chain98 import GROUPS
DIA = re.compile('[\u064b-\u0652\u0670\u0640]')
TR = str.maketrans('أإآٱىةؤئ', 'ااااي' 'ه' 'وي')
AR = re.compile('[ء-ي]+')
def words(l): return [w for w in (DIA.sub('', x).translate(TR).replace('ء', '') for x in AR.findall(l)) if w]
lines = []
for f in ['lang/corpora/ar-classical-poetry.txt'] + sorted(glob.glob('lang/corpora/ar-[isu]*.txt')):
    lines += [words(l) for l in open(f, encoding='utf8')]
uni = collections.Counter(w for l in lines for w in l)
L = 'ابتثجحخدذرزسشصضطظعغفقكلمنهوي'
USED = set('ليفروهماضطجعتقب')
print('lines', len(lines), 'words', sum(uni.values()))
for name, pat in [('S15', '%sبرتها'), ('S15 without -ha', '%sبرته'), ('S15 bare', '%sبرت'), ('S17', 'ور%sت'), ('S17 -ha', 'ور%sتها'), ('S17 no waw', 'ر%sت')]:
    print(name, sorted(((uni[pat % c], pat % c, 'used' if c in USED else 'free') for c in L if uni[pat % c]), reverse=True))
want = [re.compile(p) for p in [r'^ور.ت ارض', r'^ر.ت ارض', r'^.برت(ها)? ارض', r'^ف?ورث\S* ارض', r'^ف?ورد\S* ارض', r'^و?عتيقه', r'^[وب]?فرو(ه|تي)$', r'^فروه']]
hits = collections.defaultdict(list)
for l in lines:
    s = ' '.join(l)
    if 'فروه' in l or 'فروتي' in l: hits['farwa'].append(s)
    for i in range(len(l) - 1):
        b = l[i] + ' ' + l[i+1]
        if re.match(r'^[وف]*[ايتن]?ور[ثد]\S* (ال)?ارض', b): hits['warith/warad ard'].append(b)
        if re.match(r'^[وف]*ر\S?ت (ال)?ارض', b): hits['r?t ard'].append(b)
        if re.match(r'^[وف]*[ايتن]?[خصسعدك]بر\S* (ال)?ارض', b): hits['?br ard'].append(b)
for k, v in hits.items():
    print('\n##', k, len(v))
    if k == 'farwa':
        for s in v[:60]: print('  ', s)
    else: print(collections.Counter(v).most_common(40))
# isomorph search
stream = [w for l in lines for w in l]; lens = [len(w) for w in stream]
def search(gs, maxbad):
    LL = [len(g) for g in gs]; out = []
    for i in range(len(stream) - len(gs) + 1):
        if lens[i] != LL[0] or lens[i:i+len(gs)] != LL: continue
        m, r, bad = {}, {}, 0
        for g, w in zip(gs, stream[i:i+len(gs)]):
            for s, c in zip(g, w):
                if m.setdefault(s, c) != c or r.setdefault(c, s) != s: bad += 1
        if bad <= maxbad: out.append((bad, ' '.join(stream[i:i+len(gs)])))
    return sorted(out)
print('\nwhole (12 groups), <=8 conflicts:', search(GROUPS, 8)[:10])
for a, b in [(0, 4), (4, 7), (7, 9), (9, 12), (0, 7), (3, 7), (7, 12), (8, 12)]:
    h = search(GROUPS[a:b], 0)
    print(f'groups {a+1}-{b}: {len(h)} exact', collections.Counter(x[1] for x in h).most_common(12))
