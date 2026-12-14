"""compare.py settle/normalized.json : align B1 and B2 per strip (difflib), report agreement and list differences."""
import json, sys, difflib
d = json.load(open(sys.argv[1])); agree = tot = 0; diffs = []
for k, v in d.items():
    a = [t[0] for t in v['B1']]; b = [t[0] for t in v['B2']]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == 'equal': agree += i2 - i1
        else: diffs.append((k, i1, ' '.join(a[i1:i2]), ' '.join(b[j1:j2]), ' '.join(a[max(0,i1-2):i1])))
    tot += max(len(a), len(b))
print('agree', agree, 'of max-len total', tot, round(agree / tot, 3), 'diff blocks', len(diffs))
with open('settle/diffs2.tsv', 'w') as f:
    f.write('strip\tB1_pos\tB1\tB2\tB1_left_context\n')
    for x in diffs: f.write('\t'.join(map(str, x)) + '\n')
