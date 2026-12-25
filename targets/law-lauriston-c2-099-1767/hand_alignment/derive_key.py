"""aligned_A.txt -> K_hand_A.tsv: majority value per code (first seen on a tie); level A = same value at 2+ places, B = one place.
Checks that each row carries the codes of the frozen transcription. Usage: python3 -I derive_key.py aligned_A.txt T_A.txt out.tsv"""
import re, sys, collections
al = [l.split() for l in open(sys.argv[1]) if l.strip() and l[0] != '#']
T = [re.findall(r'\d+', l.split('|')[1]) for l in open(sys.argv[2]) if '|' in l and l[0] != '#']
assert len(al) == len(T), (len(al), len(T))
V = collections.defaultdict(collections.Counter)
for a, t in zip(al, T):
    c = [x.split('=') for x in a[1:]]
    assert [x[0] for x in c] == t, (a[0], [x[0] for x in c], t)
    for k, v in c:
        v = v.rstrip('!')
        if v != '?': V[k][v] += 1
known = set('38 182 219 240 306 308 311 335 346 349 380 398 428 460 516 528 547 557 607 611 694 724 774 779 794 832 845 14 72 657 480'.split())
with open(sys.argv[3], 'w') as o:
    o.write('code\tvalue\tlevel\tplaces\tseen_before\n')
    for k in sorted(V, key=int):
        v, n = V[k].most_common(1)[0]
        o.write('%s\t%s\t%s\t%d\t%s\n' % (k, v, 'A' if n > 1 else 'B', n, 'yes' if k in known else 'no'))
print(len(V), 'codes;', sum(V[k].most_common(1)[0][1] > 1 for k in V), 'at two places or more; not seen before:', sum(k not in known for k in V))
