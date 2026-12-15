"""Build the key from the settled p367 gloss pairs (rows with use=key, equal length, letter for letter).
A sign gets the letter it stands for in most of its aligned places (ties: alphabetical first, both listed).
usage: build_key.py p367_settled.tsv KEY_FROZEN.tsv"""
import csv, sys, collections
rows = [r for r in csv.DictReader(open(sys.argv[1], encoding='utf8'), delimiter='\t')]
cnt = collections.defaultdict(collections.Counter)
for r in rows:
    if r['use'] != 'key': continue
    s = r['signs'].split(); g = r['gloss']
    assert len(s) == len(g), (r['signs'], g)
    for a, b in zip(s, g): cnt[a][b] += 1
with open(sys.argv[2], 'w', encoding='utf8') as f:
    f.write('sign\tvalue\tcounts\n')
    for sgn in sorted(cnt):
        c = cnt[sgn]; top = max(c.values()); best = sorted(k for k, v in c.items() if v == top)
        f.write('%s\t%s\t%s\n' % (sgn, best[0], ','.join('%s:%d' % kv for kv in sorted(c.items()))))
print(open(sys.argv[2]).read())
