# Predict 1937-dictionary windows for held-out 1925-key groups (rule in heldout/PLAN.md).
# usage: python3 predict.py groups.tsv > windows.tsv   (groups.tsv: tab file with a 'token' column; digit tokens only used)
import sys, csv
ORDER = (list(range(94,89,-1)) + list(range(69,59,-1)) + list(range(49,39,-1)) + list(range(19,9,-1)) + list(range(9,-1,-1))
         + list(range(99,94,-1)) + list(range(34,29,-1)) + list(range(29,19,-1)) + list(range(89,79,-1)) + list(range(59,49,-1))
         + list(range(79,69,-1)) + list(range(39,34,-1)))
assert sorted(ORDER) == list(range(100)), "row order must be a permutation of 00-99"
IDX = {r: i for i, r in enumerate(ORDER)}
def page_of(pp):
    if 29 <= pp <= 39: return 40 - pp
    if 49 <= pp <= 58: return 70 - pp
    if 0 <= pp <= 9: return 31 - pp
    return None
def window(tok):
    d = tok.strip()
    if not d.isdigit() or len(d) < 4: return None
    pp, rr = int(d[:2]), int(d[2:4])
    p = page_of(pp)
    if p is None or p > 35: return None
    i = IDX[rr]
    lo, hi = p*100 + i - 14, min(p*100 + i + 8, 35*100 + 99)
    return p, i, lo, hi
rows = list(csv.DictReader((l for l in open(sys.argv[1], encoding='utf-8') if not l.startswith('#')), delimiter='\t'))
print('\t'.join(['page','line','token_index','token','dict_page','row_index','win_from(page.idx)','win_to(page.idx)']))
for r in rows:
    w = window(r['token'])
    if w:
        p, i, lo, hi = w
        print('\t'.join([r['page'], r['line'], r['token_index'], r['token'], str(p), str(i), f'{lo//100}.{lo%100:02d}', f'{hi//100}.{hi%100:02d}']))
