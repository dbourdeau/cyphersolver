# test_key.py corpus.txt key.tsv copies_dir pieces.tsv
# Letter-trigram score at the junctions of neighbouring cipher numbers; key against 200 shuffled keys and 200 shuffled within value length.
import sys, os, re, math, random, unicodedata
from collections import Counter
def norm(s):
    s = s.split('/')[0].lower().replace('ß', 'ss').replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue')
    s = ''.join(c for c in unicodedata.normalize('NFD', s) if c.isalpha() and c.isascii())
    return s.replace('j', 'i').replace('y', 'i').replace('v', 'u')
t = open(sys.argv[1], encoding='utf-8').read()
a, b = t.find('*** START'), t.find('*** END')
t = norm(t[a:b].replace('/', ' ') if a >= 0 and b > 0 else t.replace('/', ' '))
C3, C2, C1, N = Counter(zip(t, t[1:], t[2:])), Counter(zip(t, t[1:])), Counter(t), len(t)
p1 = lambda c: (C1[c] + 1) / (N + 26)
p2 = lambda a, b: (C2[a, b] + 20 * p1(b)) / (C1[a] + 20)
lp = lambda a, b, c: math.log((C3[a, b, c] + 20 * p2(b, c)) / (C2[a, b] + 20))
memo = {}
def junction(u, v):
    if (u, v) not in memo:
        s = u + v; k = len(u)
        r = [lp(s[i-2], s[i-1], s[i]) if i > 1 else math.log(p2(s[i-1], s[i])) for i in range(k, min(k + 2, len(s)))]
        memo[u, v] = sum(r) / len(r)
    return memo[u, v]
key = {}
for l in open(sys.argv[2], encoding='utf-8'):
    r = l.rstrip('\n').split('\t')
    if r[0].isdigit() and r[2] == 'yes' and norm(r[1]) and r[1] != '(null)':
        key[r[0]] = norm(r[1])
def tokens(f):
    out = []
    for l in open(f, encoding='utf-8'):
        if ':' not in l or l[0] == '#': continue
        l = l.split(':', 1)[1]
        l = re.sub(r'\[x[^\]]*\]', ' ', l)              # struck out
        l = re.sub(r'\{[^}]*\}', ' # ', l)               # clear text
        out += l.split()
    return out
def score(P, k): return sum(junction(k[u], k[v]) for u, v in P) / len(P)
def shuffled(P, g, bylen):
    r = random.Random(g); ks = sorted(key, key=int)
    G = [[x for x in ks if len(key[x]) == n] for n in sorted({len(v) for v in key.values()})] if bylen else [ks]
    T = []
    for _ in range(200):
        k = {}
        for c in G:
            v = [key[x] for x in c]; r.shuffle(v); k.update(zip(c, v))
        T.append(score(P, k))
    return T
def report(name, toks):
    nums = [x for x in toks if x != '#']
    P = [(u, v) for u, v in zip(toks, toks[1:]) if u in key and v in key]
    if not P: print(name, 'groups', len(nums), 'no pair'); return
    s = score(P, key); A, B = shuffled(P, 1, False), shuffled(P, 2, True)
    ok = 'PASS' if s > max(A) and s > max(B) else 'FAIL'
    if len(P) < 40: ok = 'not judged (<40 pairs), ' + ok
    print(f'{name}\tgroups {len(nums)}\twith a sure value {sum(x in key for x in nums)}\tpairs {len(P)}\tkey {s:.3f}\tbest of 200 {max(A):.3f}\tbest of 200 same length {max(B):.3f}\t{ok}')
if __name__ == '__main__':
    allt = []
    for l in open(sys.argv[4], encoding='utf-8'):
        r = l.rstrip('\n').split('\t')
        if len(r) < 2 or l[0] == '#': continue
        toks = []
        for p in r[1].split(): toks += tokens(os.path.join(sys.argv[3], p + '.txt')) + ['#']
        report(r[0], toks); allt += toks
    report('ALL', allt)
