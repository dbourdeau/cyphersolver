"""Measure each Slater cable on targets/hill1893's index (all numbers of a word, index and patch): a code word is sure when
its number less the key is a number of the plain word (+-1). A form the index lacks (plural, -ing, -ed) takes the number of
the entry it is made from. All other code words are holes. -> slater_share.json"""
import collections
from slater_check import *
nums = collections.defaultdict(set)
for i, w in v.items():
    for x in ([w] if isinstance(w, str) else w): nums[re.sub('[^a-z]', '', x.lower())].add(int(i))
def forms(w):
    w = re.sub('[^a-z]', '', w.lower())
    if w in nums: return nums[w]
    o = set()
    for a, bs in (('s', ('',)), ('es', ('', 'e')), ('ies', ('y',)), ('ed', ('', 'e')), ('d', ('',)), ('ing', ('', 'e')), ('ings', ('', 'e', 'ing')), ('ly', ('', 'le')), ('er', ('', 'e')), ('ors', ('or',)), ('ment', ('',))):
        if w.endswith(a) and len(w) > len(a) + 2:
            for b in bs: o |= nums.get(w[:-len(a)] + b, set())
    return o
res = {}
for r in R:
    if 'Slater' not in r['key'] or not r['type'].startswith('New'): continue
    ks = [int(x) for x in re.findall(r'\d+', r['key'].split('key number')[1])]; s = -1 if 'deducted' in r['key'] else 1; n = sure = 0; holes = []
    for g in groups(r['record']):
        c, p = g['group'], g['reading']
        if g.get('note') == 'en clair' or re.sub(r'\W', '', c).lower() == re.sub(r'\W', '', p).lower() or not re.search('[a-zA-Z]{3}', c): continue
        n += 1; A, B = forms(c), forms(p) | {x for w in re.findall('[A-Za-z]+', p) for x in forms(w)}
        if any(min((a - s * k - b) % 25000, (b - a + s * k) % 25000) <= 1 for a in A for b in B for k in ks): sure += 1
        else: holes.append(f'{c} = {p}')
    res[r['id']] = dict(ww1=r['ww1'][0], title=r['title'], keys=ks, deducted=s < 0, words=n, sure=sure, share=round(sure / n, 3), holes=holes)
if __name__ == '__main__':
    (H / 'slater_share.json').write_text(json.dumps(res, ensure_ascii=False, indent=0) + '\n', encoding='utf-8', newline='\n')
    for i, d in res.items(): print(i, d['sure'], d['words'], d['share'], d['holes'][:6])
    print(sum(d['sure'] for d in res.values()), sum(d['words'] for d in res.values()), sum(d['share'] >= .95 for d in res.values()))
