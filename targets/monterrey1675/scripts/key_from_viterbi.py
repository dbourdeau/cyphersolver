import sys, collections
vit, out = sys.argv[1], sys.argv[2]
d = collections.defaultdict(collections.Counter)
for l in open(vit):
    t, s, *_ = l.rstrip('\n').split('\t')
    d[t][s] += 1
with open(out, 'w') as f:
    f.write('code\tn\tvalue\tagree\tothers\n')
    for c in sorted(d, key=lambda c: -sum(d[c].values())):
        (v, k), *rest = d[c].most_common()
        f.write(f'{c}\t{sum(d[c].values())}\t{v}\t{k}\t{" ".join(f"{a or chr(45)}:{b}" for a, b in rest[:6])}\n')
