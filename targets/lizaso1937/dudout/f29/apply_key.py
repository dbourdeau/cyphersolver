"""Look up the groups of AHE 0001/027940 f. 29 in the published lizaso1937 key.

python3 apply_key.py table         rewrite the checks behind groups.tsv from ../../key_values_used.tsv
python3 apply_key.py read FILE     FILE = the groups typed from the archive's viewer, separated by spaces or hyphens

A five-figure group takes its most used value of class "key". A string of letters goes through the older Z alphabet, rebuilt
here from the published rows of class "key" (Z + letters whose value has the same length). Text and image are not in this folder.
"""
import collections, csv, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(HERE, '..', '..', 'key_values_used.tsv'), encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
best, votes = {}, collections.defaultdict(collections.Counter)
for r in rows:
    g, v, n = r['group'], r['value'], int(r['uses'])
    if r['class'] != 'key':
        continue
    if re.fullmatch(r'\d{5}', g) and n > best.get(g, ('', 0))[1]:
        best[g] = (v, n)
    m = re.match(r'[A-ZÑ]+', v.replace(' ', ''))
    if re.fullmatch(r'Z[A-Z]{2,}', g) and m and len(m[0]) == len(g) - 1:
        for a, b in zip(g[1:], m[0]):
            votes[a][b] += 1
alpha = {a: c.most_common(1)[0][0] for a, c in votes.items()}


def value(g):
    if g.isdigit():
        return best.get(g, ('(not in the key)', 0))[0]
    return ''.join(alpha.get(c, '?') for c in (g[1:] if g[0] == 'Z' else g))


if __name__ == '__main__':
    if sys.argv[1:2] == ['table']:
        bad = 0
        for r in csv.DictReader(open(os.path.join(HERE, 'groups.tsv'), encoding='utf-8'), delimiter='\t'):
            if r['kind'] == 'figures' and value(r['group']) != r['key_value']:
                bad += 1; print('differs', r['group'], value(r['group']), r['key_value'])
        print('rows that differ from the key:', bad)
        print('letters with more than one value:', {a: dict(c) for a, c in votes.items() if len(c) > 1})
    elif sys.argv[1:2] == ['read'] and len(sys.argv) == 3:
        for g in re.findall(r'\d{5}|[A-Z]{4,}', open(sys.argv[2], encoding='utf-8').read()):
            print(g, value(g), sep='\t')
    else:
        print(__doc__)
