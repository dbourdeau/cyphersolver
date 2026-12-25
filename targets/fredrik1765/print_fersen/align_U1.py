"""Align the 754 numbers of U1 with reading_U1.txt line by line, score how the codes spell each word, compare with the print,
and count. Values: the contributor's full table, then reading_u1/context_values_U1.tsv (10 Dec), then values_U1.tsv (24 Dec).
A word is READ when it stands in the print at the aligned place (or all its codes are valued in his table) and its codes spell
it with an edit distance <= a third of its letters. Writes aligned_U1.tsv. Controls: 200 shufflings of the values, seed
20261224. Run from the repository root:  python -I targets/fredrik1765/print_fersen/align_U1.py"""
import re, random, difflib, unicodedata, csv
from functools import lru_cache
T = 'targets/fredrik1765/'
def n(w):
    w = ''.join(c for c in unicodedata.normalize('NFD', w.lower()) if unicodedata.category(c) != 'Mn')
    return re.sub('[^a-z0-9]', '', w)
def lev(w):  # spelling levelled for the comparison with the print only
    w = re.sub(r'oi(s|t|ent)$', r'ai\1', n(w)).replace('croient', 'croyent')
    w = {'comprens': 'comprends', 'schwet': 'schwedt', 'treize': '13', 'parens': 'parents'}.get(w, w)
    return w
def tsv(p): return list(csv.reader(open(p, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))[1:]
his = {r[0]: r[1] for r in tsv(T + 'contributor_kvant/nyckel_full.tsv') if len(r) > 1 and r[1]}
key = {c: [v] for c, v in his.items()}
for r in tsv(T + 'reading_u1/context_values_U1.tsv'):
    if ' ' in r[0] or r[2] == 'unread': continue
    vs = [n(x) for x in re.split(r'[/,]', re.sub(r'[()]', '', r[2]))]
    key[r[0]] = [v for v in vs if v] + ([n(r[1])] if r[1] not in ('(none)', '') else [])
for r in tsv(T + 'print_fersen/values_U1.tsv'):
    key[r[0]] = [n(r[1])]
def codes():
    L = []
    for pg in ('59R', '60L', '60R'):
        for l in open(T + 'contributor_kvant/D/F2_cip_000%s.txt' % pg, encoding='utf-8'):
            t = re.findall(r'\d+', l)
            if t: L.append([c for c in t if int(c) >= 100])
    return [x for x in L if x]
R = [l.rstrip('\n')[3:] for l in open(T + 'print_fersen/reading_U1.txt', encoding='utf-8') if re.match(r'\d\d ', l)]
C = codes()
assert len(C) == len(R), (len(C), len(R))
# words, with the letters each line gives them
W, L = [], []      # W: word strings; L: per line, list of (letters, word index)
carry = None
for l in R:
    row = []
    joined = l.endswith('-'); ws = l.rstrip('-').split() if joined else l.split()
    for i, w in enumerate(ws):
        if carry is not None and i == 0: W[carry] += w; idx = carry
        else: W.append(w); idx = len(W) - 1
        if not w.startswith('['): row += [(ch, idx) for ch in n(w)]
    carry = idx if joined else None
    L.append(row)
def ed(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1): q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]
def alignline(cs, letters, key):
    s = ''.join(x[0] for x in letters); N = len(s)
    best = {0: (0, [])}
    for c in cs:
        nb = {}
        for pos, (cost, tr) in best.items():
            for k in range(0, 9):
                if pos + k > N: break
                seg = s[pos:pos + k]
                cc = min((ed(v, seg) for v in key.get(c, [])), default=k + 0.5) 
                t = cost + cc
                if pos + k not in nb or t < nb[pos + k][0]: nb[pos + k] = (t, tr + [(c, pos, pos + k, cc)])
        best = nb
    return min(((v[0] + N - p, v[1]) for p, v in best.items()), key=lambda x: x[0])
def run(key):
    err = [0.0] * len(W); own = [[] for _ in W]
    for cs, let in zip(C, L):
        _, tr = alignline(cs, let, key); end = 0
        for c, a, b, cc in tr:
            ids = sorted({let[i][1] for i in range(a, b)}) or ([let[min(a, len(let) - 1)][1]] if let else [])
            for i in ids: own[i].append(c); err[i] += cc / len(ids)
            end = b
        for i in range(end, len(let)): err[let[i][1]] += 1
    return err, own
if __name__ == '__main__':
    P = [w for w in ' '.join(l for l in open(T + 'print_fersen/print_fersen_XXIII.txt', encoding='utf-8') if l[0] != '#').split() if n(w)]
    sm = difflib.SequenceMatcher(None, [lev(w) for w in W], [lev(w) for w in P], autojunk=False)
    inprint = [''] * len(W)
    for a, b, k in sm.get_matching_blocks():
        for i in range(k): inprint[a + i] = P[b + i]
    # one phrase stands later in the print than in the cipher: "jusqu'à ce moment-ci"
    for i in range(len(W) - 2):
        if [n(x) for x in W[i:i + 3]] == ['jusqua', 'ce', 'momentci']:
            for j in range(3): inprint[i + j] = inprint[i + j] or 'moved: ' + W[i + j]
    err, own = run(key)
    ok = lambda i, e: e <= max(len(n(W[i])) / 3, 0) and not W[i].startswith('[')
    out, read = [], 0
    for i, w in enumerate(W):
        allhis = bool(own[i]) and all(c in his for c in own[i])
        r = ok(i, err[i]) and (bool(inprint[i]) or allhis)
        read += r
        out.append([str(i + 1), w, '.'.join(own[i]), '%.1f' % err[i], inprint[i] or '-', 'read' if r else 'HOLE'])
    with open(T + 'print_fersen/aligned_U1.tsv', 'w', encoding='utf-8') as o:
        o.write('n\tword\tcodes\tedit\tprint\tstatus\n' + ''.join('\t'.join(r) + '\n' for r in out))
    print('words %d, read %d (%.1f%%), holes %d; in the print at the same place %d' % (len(W), read, 100 * read / len(W), len(W) - read, sum(map(bool, inprint))))
    for r in out:
        if r[5] == 'HOLE' or r[4] == '-': print('  ', ' | '.join(r))
    spelled = sum(ok(i, e) for i, e in enumerate(err))
    rnd = random.Random(20261224); ks, vs = list(key), list(key.values()); ctl = []
    for _ in range(200):
        v = vs[:]; rnd.shuffle(v); e, _o = run(dict(zip(ks, v))); ctl.append(sum(ok(i, x) for i, x in enumerate(e)))
    print('words spelled by their codes: %d; 200 shuffled tables: median %d, max %d' % (spelled, sorted(ctl)[100], max(ctl)))
