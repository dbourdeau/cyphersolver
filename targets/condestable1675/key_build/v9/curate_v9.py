"""Key v9 curation aid (PROTOCOL_C12.md, rules of C11). From em_v9_viterbi.tsv and pairs_v9.json: for every code, its training
segments with counts, and for codes whose majority segment covers under 60% of their occurrences, up to 6 contexts
(the segments of the 3 groups before and after). Usage: python3 -I curate_v8.py > curation_contexts.txt"""
import json, collections
rows = [l.rstrip('\n').split('\t') for l in open('em_v9_viterbi.tsv')]
by = collections.defaultdict(list)
for k, r in enumerate(rows):
    by[r[0]].append(k)
for c in sorted(by, key=lambda c: -len(by[c])):
    cnt = collections.Counter(rows[k][1] for k in by[c])
    (v, n), *rest = cnt.most_common()
    share = n / len(by[c])
    print(f'{c}\tn={len(by[c])}\tvalue={v!r}\t{share:.2f}\t' + ' '.join(f'{a or "-"}:{b}' for a, b in rest[:6]))
    if share < 0.6 and len(by[c]) >= 3:
        for k in by[c][:6]:
            ctx = ' '.join((f'[{rows[j][0]}={rows[j][1]}]' if j == k else rows[j][1] or '_') for j in range(max(0, k - 3), min(len(rows), k + 4)) if rows[j][2] == rows[k][2])
            print('    ', ctx)
