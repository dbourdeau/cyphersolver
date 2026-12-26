"""Score the shuffled reading. Run: python3 -I -B score.py"""
import csv, os
from collections import defaultdict
here = os.path.dirname(os.path.abspath(__file__))
ans = []
for l in open(os.path.join(here, 'answers.txt'), encoding='utf-8'):
    ans += l.split()[1:]
key = list(csv.DictReader(open(os.path.join(here, 'answer_key.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
assert len(ans) == len(key), (len(ans), len(key))
ok = {'control': 0, 'target': 0}; n = {'control': 0, 'target': 0}; bad = defaultdict(list); words = set()
for a, k in zip(ans, key):
    n[k['kind']] += 1
    if k['kind'] == 'target': words.add(k['where'])
    if a == k['expected']: ok[k['kind']] += 1
    else:
        bad[k['kind']].append(f"{k['n']} {k['where']}: expected {k['expected']}, read {a}")
print(f"controls {ok['control']}/{n['control']} = {ok['control']/n['control']:.3f} (bar 0.95)")
print(f"targets  {ok['target']}/{n['target']}")
for t in ('control', 'target'):
    for b in bad[t]: print(' ', t, b)
lost = sorted({b.split(' ', 1)[1].split(':')[0] for b in bad['target']})
print('words tested', len(words), 'withheld', len(lost), lost)
