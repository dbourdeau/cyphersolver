"""Align the numbers with the clear text, build key.tsv, report consistency. python3 -I -B align.py ../transcription.txt ../key.tsv"""
import re, sys, random, collections
TEXT = {36: 'denheereblomplenipotentiaris desecroontotratisbon eenseerscherpememorieovergevenhaddetegensdemarche '
            'keyserlycke <armee> tot <secours/faveurs> van',
        44: 'demediatievandesecroon suspecthouden voornaemheervandeseregeringe'}
toks = lambda s: [t for w in s.split() for t in ([w] if w[0] == '<' else list(w))]
nums, cur = collections.defaultdict(list), None
for l in open(sys.argv[1], encoding='utf-8'):
    if l[0] == '#': continue
    for n in map(int, re.findall(r'\b\d+\b', re.sub(r'\{[^}]*\}', ' ', l.split(' ', 1)[1]))):
        if n in (36, 44): cur = n
        else: nums[cur].append(n)
def fit(ns, ts):
    m = collections.defaultdict(collections.Counter)
    for a, b in zip(ns, ts): m[a][b] += 1
    return m, sum(sum(c.values()) - max(c.values()) for c in m.values())
rnd = random.Random(1673); out = ['table\tcode\tvalue\ttimes\tnote']; total = 0
for t in (36, 44):
    ns, ts = nums[t], toks(TEXT[t]); assert len(ns) == len(ts), (t, len(ns), len(ts))
    m, bad = fit(ns, ts); total += len(ns)
    ctl = []
    for _ in range(2000):
        s = ts[:]; rnd.shuffle(s); ctl.append(fit(ns, s)[1])
    print(f'table {t}: {len(ns)} groups, {len(m)} different; groups against the main value of their number: {bad}; '
          f'letters shuffled 2000 times: least {min(ctl)}, mean {sum(ctl)/2000:.1f}')
    for n in sorted(m):
        for i, (v, c) in enumerate(m[n].most_common()):
            v = v.strip('<>'); note = '-'
            if n in (401, 366): note = {401: 'word code; so in the gloss; the register has neerlage', 366: 'word code, not settled: the word in the gloss is secours or faveurs; the register has clachten'}[n]
            elif t == 36 and n == 29: note = 'stands for both b and y'
            out.append(f'{t}\t{n}\t{v}\t{c}\t{note}')
out += [l for l in open(sys.argv[2], encoding='utf-8').read().splitlines() if l.startswith(('43\t', '76\t'))]  # tables 43 and 76 come from haren1672/, conference1673/ and bruyninx1675/, keep them
print('groups in all, without the three indicators:', total)
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
