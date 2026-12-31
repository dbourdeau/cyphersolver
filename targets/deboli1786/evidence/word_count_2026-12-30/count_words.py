"""Word count of zbpop2-146 under RULE.md. usage: count_words.py K3 ADDENDUM TRANSCRIPTION ALIGNMENT OUT.tsv"""
import re, sys, unicodedata
k3, add, tr, al, out = sys.argv[1:6]


def norm(s):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))
    return re.sub('[^a-z]', '', s.replace('y', 'i').replace('j', 'i').replace('v', 'u'))


def red(s):
    return re.sub(r'(.)\1+', r'\1', s)


rows = lambda f: [l.rstrip('\n').split('\t') for l in open(f, encoding='utf-8') if l.strip() and l[0] != '#']
key = {r[0]: ('' if r[1] == 'NUL' else r[1].split('|')[0], 'K3') for r in rows(k3)}
for r in rows(add):
    if r[0] != 'group':
        key[r[0]] = (norm(r[1]), r[5])
NULLS = {'3865', '9', '7'}
groups = []
for l in open(tr, encoding='utf-8'):
    if l.strip() and l[0] != '#':
        t = l.split()
        groups += [(t[0].split('.')[1], g.rstrip('?')) for g in t[1:] if g.rstrip('?') not in NULLS]


def inside(vals, word):
    pos = 0
    for v in vals:
        i = word.find(red(v), pos)
        if i < 0:
            return False
        pos = i + len(red(v))
    return True


def classify(gs, span):
    vals = [key.get(g, ('', '-')) for g in gs]
    joined, word = ''.join(v for v, _ in vals), norm(span)
    if all(v for v, _ in vals) and joined == word:
        return 'C' if any(s == 'probable' for _, s in vals) else 'S'
    if not joined:
        return 'C'
    if word in ('le', 'la') and joined in ('le', 'la'):
        return 'C'
    if not all(v for v, _ in vals):
        return 'C' if inside([v for v, _ in vals if v], red(word)) else 'X'
    a, b = red(joined), red(word)
    n = min(3, len(a))
    return 'C' if a[:n] == b[:n] else 'X'


i, n, res = 0, {'S': 0, 'C': 0, 'X': 0}, []
ng = {'S': 0, 'C': 0, 'X': 0}
for l in open(al, encoding='utf-8'):
    if not l.strip() or l[0] == '#':
        continue
    g, span = l.strip().split('=')
    gs = g.split('+')
    assert [x for _, x in groups[i:i + len(gs)]] == gs, (i, gs, groups[i:i + len(gs)])
    c = classify(gs, span)
    w = len(span.split())
    n[c] += w
    ng[c] += len(gs)
    res.append((groups[i][0], '+'.join(gs), '+'.join(key.get(x, ('', ''))[0] or '-' for x in gs), span, str(w), c))
    i += len(gs)
assert i == len(groups), (i, len(groups))
with open(out, 'w', encoding='utf-8') as f:
    f.write('line\tgroups\tkey_values\tword_of_the_clear\twords\tclass\n')
    f.writelines('\t'.join(r) + '\n' for r in res)
t = sum(n.values())
print('groups', len(groups), ng, '| words', t, n)
print('strict %d/%d = %.4f' % (n['S'], t, n['S'] / t))
print('with the clear %d/%d = %.4f' % (n['S'] + n['C'], t, (n['S'] + n['C']) / t))
