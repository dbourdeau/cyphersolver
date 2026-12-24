"""The unread digit groups against an Arabic word list, every letter each digit allows (dots ignored).
python -X utf8 retry_open.py [lang/corpora]   Same list as control_2728.py. One word, or two words side by side (each 2+ letters, 200+ uses)."""
import re, sys
from collections import Counter, defaultdict
C = (sys.argv[1] if len(sys.argv) > 1 else 'C:/Users/dbour/cypher/lang/corpora').rstrip('/') + '/'
D = {c: str(i + 1) for i, g in enumerate('ايقغ بكر جلش دمت هنث وسخ زعذ حفض طصظ'.split()) for c in g}
n = lambda t: re.sub('[\u064b-\u0652\u0670ـ]', '', t).translate(str.maketrans('أإآٱىة', 'اااايه'))
W = Counter()
for f in ['ar-ibn-nubata-diwan', 'ar-safadi-alhan', 'ar-safadi-kashf', 'ar-safi-hilli-diwan', 'ar-umari-tarif']:
    W.update(re.findall('[ء-ي]+', n(open(C + f + '.txt', encoding='utf8').read())))
W.update(re.findall('[ء-ي]+', n(open(C + 'ar-classical-poetry.txt', encoding='utf8').read(30_000_000))))
X = defaultdict(list)
for w, c in W.items():
    if c >= 5 and all(x in D for x in w): X[''.join(D[x] for x in w)].append((c, w))
top = lambda s, m=5, k=8: [w for c, w in sorted(X.get(s, []), reverse=True) if c >= m][:k]
for name, s in (('2702 v.60 after "chapter"', '6422'), ('2702 v.60 whole', '226422'), ('2702 v.73 right', '33143'), ('2702 v.36', '222271'), ('2702 v.129 end', '9764113'), ('2728 v.151', '5115')):
    two = [(top(s[:i], 200, 3), top(s[i:], 200, 3)) for i in range(2, len(s) - 1)]
    print(name, s, '| one word:', ' '.join(top(s)) or '-', '| two words:', '; '.join(' '.join(a) + ' + ' + ' '.join(b) for a, b in two if a and b) or '-')
# 2702 v.129, 3 ? 9 7 6 4 1 1 3: every digit for the unclear sign, one word or two common words
hits = []
for x in '123456789':
    s = '3' + x + '9764113'
    hits += [(x, 'one', top(s))] if top(s) else []
    hits += [(x, top(s[:i], 200, 3), top(s[i:], 200, 3)) for i in range(2, len(s) - 1) if top(s[:i], 200, 3) and top(s[i:], 200, 3)]
print('2702 v.129 with the unclear sign as 1-9:', hits or 'nothing')
