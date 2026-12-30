# check_siblings.py - R5006-R5008 against the grouping rule of segment.py and against R5005 (zeschau1841).
# Usage, from targets/zeschau1841/dudout/siblings: python3 check_siblings.py ../../ct_R5005.txt
import re, sys, random, collections
RX = r'(?:55|77)..|[2579]..|00..|..|.'          # same rule as ../segment.py
def canon(g):
    if len(g) == 3: return g[0] in '2579' and g[2] in '13468'
    if len(g) == 4: return g[:2] == '00' or (g[:2] in ('55', '77') and g[3] in '13468')
    if len(g) == 2: return g[0] in '01' or (g[0] in '3468' and g[1] in '13468')
    return False
seg = lambda s: re.findall(RX, s)
rows = lambda f: [l.split(None, 1) for l in open(f, encoding='utf-8') if l.strip() and l[0] != '#']
CT = {k: v.strip() for k, v in rows('ct_R5006-R5008.txt')}
MK = {k: v.strip() for k, v in rows('R5006-R5008_groups_marks.txt')}
assert all(re.sub(r'\D', '', MK[k]) == CT[k] for k in CT)
blocks = collections.OrderedDict()               # R5005 in the streams of segment.py (a4 and a5 joined)
for k, v in rows(sys.argv[1]): blocks.setdefault('a45' if k[:2] in ('a4', 'a5') else k[:2], []).append(v.split()[0])
G5 = [g for v in blocks.values() for g in seg(''.join(v))]; T5 = {g for g in G5 if canon(g)}
types = set(T5); rng = random.Random(1841); hit = miss = 0
for d in ('R5006', 'R5007', 'R5008'):
    ks = [k for k in CT if k.startswith(d) and not k.endswith('r')]      # 09r = catchword, left out
    s = ''.join(CT[k] for k in ks); g = seg(s); types |= set(g)
    f = lambda x: (sum(map(canon, x)) / len(x), sum(y in T5 for y in x) / len(x))
    ctl = []
    for _ in range(1000): z = list(s); rng.shuffle(z); ctl.append(f(seg(''.join(z))))
    print(f"{d}: {len(s)} digits, {len(g)} groups, {len(set(g))} types; in form {f(g)[0]:.3f} (shuffled digits, max of 1,000: {max(c[0] for c in ctl):.3f});"
          f" of a type seen in R5005 {f(g)[1]:.3f} (max {max(c[1] for c in ctl):.3f})")
    print('  types not in R5005:', *sorted(set(g) - T5)); print('  immediate repeats:', *[a for a, b in zip(g, g[1:]) if a == b])
    ends = set(); p = 0
    for x in g: p += len(x); ends.add(p)
    p = 0; h = m = 0
    for k in ks:
        q = 0
        for t in re.findall(r"\d|[/.'~]", MK[k]):
            if t.isdigit(): q += 1
            elif p + q in ends: h += 1
            else: m += 1
        p += len(CT[k])
    hit += h; miss += m
    print(f"  period marks: {h + m}, of which {h} at a boundary of the rule; share of all digit positions that are boundaries {len(ends) / len(s):.3f}")
print(f"all marks: {hit} of {hit + miss} at a boundary; types in form in the four letters: {len(types)}")
