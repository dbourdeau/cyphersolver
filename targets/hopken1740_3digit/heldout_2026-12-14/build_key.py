"""Build the three-digit code list from glossed training passages (PROTOCOL.md step 2).
usage: python3 build_key.py passages_train.tsv key_frozen.tsv segmentation.tsv

Each passage gives a run of groups and the gloss above it. The gloss letters are divided among the groups by
dynamic programming (each group takes 0-7 letters), scored by how often the same group takes the same letters
elsewhere. The two steps alternate until the division no longer changes. Passages flagged
"exclude" in the doubt column are left out."""
import csv, math, re, sys, unicodedata
from collections import Counter, defaultdict

src, out_key, out_seg = sys.argv[1:4]
seed_file = sys.argv[4] if len(sys.argv) > 4 else None
MAXLEN = 7


def norm(s):
    s = s.lower().replace('å', 'a').replace('ä', 'a').replace('ö', 'o')
    s = re.sub(r'\[[^\]]*\]', '', s)
    s = unicodedata.normalize('NFKD', s)
    return re.sub('[^a-z]', '', s)


passages = []
for r in csv.DictReader(open(src, encoding='utf-8'), delimiter='\t'):
    if 'exclude' in (r.get('doubt') or ''):
        continue
    groups = r['groups'].split()
    gloss = norm(r['gloss'])
    if groups and gloss:
        passages.append((r['id'], groups, gloss))

total_letters = sum(len(g) for _, _, g in passages)
total_groups = sum(len(gr) for _, gr, _ in passages)
mean = total_letters / total_groups


def len_prior(n):
    # broad prior on value length around the mean; empty values (nulls) allowed but unlikely
    if n == 0:
        return math.log(0.02)
    return -((n - mean) ** 2) / (2 * 0.9 ** 2) - math.log(0.9 * math.sqrt(2 * math.pi))


counts = defaultdict(Counter)
SEED = {}
if seed_file:
    for r in csv.DictReader(open(seed_file, encoding='utf-8'), delimiter='\t'):
        SEED[r['group']] = r['value']
        counts[r['group']][r['value']] += 3


def score(g, v):
    c = counts[g]
    n = sum(c.values())
    return math.log((c[v] + 0.5 * math.exp(len_prior(len(v)))) / (n + 0.5))


def segment(groups, gloss):
    m, k = len(gloss), len(groups)
    best = [[-1e18] * (m + 1) for _ in range(k + 1)]
    back = [[0] * (m + 1) for _ in range(k + 1)]
    best[0][0] = 0.0
    for i in range(1, k + 1):
        for j in range(m + 1):
            for L in range(0, min(MAXLEN, j) + 1):
                prev = best[i - 1][j - L]
                if prev <= -1e17:
                    continue
                s = prev + score(groups[i - 1], gloss[j - L:j])
                if s > best[i][j]:
                    best[i][j], back[i][j] = s, L
    if best[k][m] <= -1e17:
        return None
    vals, j = [], m
    for i in range(k, 0, -1):
        L = back[i][j]
        vals.append(gloss[j - L:j])
        j -= L
    return vals[::-1]


segs = {}
for it in range(30):
    new = {}
    for pid, groups, gloss in passages:
        v = segment(groups, gloss)
        if v is not None:
            new[pid] = v
    counts = defaultdict(Counter)
    for g, v in SEED.items():
        counts[g][v] += 1
    for pid, groups, gloss in passages:
        if pid in new:
            for g, v in zip(groups, new[pid]):
                counts[g][v] += 1
    if new == segs:
        break
    segs = new

with open(out_seg, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(('passage', 'groups_with_values'))
    for pid, groups, gloss in passages:
        if pid in segs:
            w.writerow((pid, ' '.join(f'{g}={v or "-"}' for g, v in zip(groups, segs[pid]))))

rows = []
for g in sorted(counts):
    c = counts[g]
    v, n = c.most_common(1)[0]
    seen = sum(c.values())
    status = 'confirmed' if seen >= 2 and n == seen else ('single' if seen == 1 else 'mixed')
    other = ' '.join(f'{x}:{y}' for x, y in c.most_common()[1:])
    rows.append((g, v or '-', seen, n, status, other))
with open(out_key, 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, delimiter='\t', lineterminator='\n')
    w.writerow(('group', 'value', 'seen', 'agree', 'status', 'other'))
    w.writerows(rows)
st = Counter(r[4] for r in rows)
print(f'{len(passages)} passages, {total_groups} groups, mean {mean:.2f} letters per group; iterations {it + 1}')
print(f'{len(rows)} distinct groups: {dict(st)}')
