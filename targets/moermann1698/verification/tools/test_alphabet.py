"""test_alphabet.py CORPUS COPY : fixed reversed alphabet against 47 shifted/reversed and 200 shuffled ones."""
import collections, math, random, re, sys, unicodedata
AL = 'abcdefghiklmnopqrstuwxyz'                      # 24 letters: j=i, v=u
def norm(t):
    t = t.lower().replace('ß', 'ss').replace('ä', 'ae').replace('ö', 'oe').replace('ü', 'ue')
    t = unicodedata.normalize('NFD', t).replace('j', 'i').replace('v', 'u')
    return re.sub('[^a-z]+', ' ', t)
def model(path):
    c = collections.Counter(); u = collections.Counter()
    for w in norm(open(path, encoding='utf-8', errors='replace').read()).split():
        for a, b in zip(w, w[1:]): c[a, b] += 1; u[a] += 1
    return lambda a, b: math.log((c[a, b] + .5) / (u[a] + 12))
def runs(path):
    out = []; page = ''; cur = []
    def close():
        if len(cur) >= 4 and sum(1 <= n <= 24 for n in cur) >= 4: out.append((page, list(cur)))
        cur.clear()
    for ln in open(path, encoding='utf-8'):
        ln = ln.strip()
        if ln.startswith('#') or not ln: continue
        if ln.startswith('@'):
            close(); page = ln.split()[0][1:]; ln = ' '.join(ln.split()[1:])
        for t in re.findall(r'\.\.\.|\{[^}]*\}|\d+|x|…', ln):
            if t.isdigit(): cur.append(int(t))
            elif t == 'x': cur.append(0)                 # unreadable: passed over
            else: close()
    close(); return out
KEY = {i + 1: AL[23 - i] for i in range(24)}
def dec(run, k): return ''.join(k[n] for n in run if n in k)
def main():
    lp = model(sys.argv[1]); R = runs(sys.argv[2])
    def score(k):
        s = n = 0
        for _, r in R:
            d = dec(r, k)
            for a, b in zip(d, d[1:]): s += lp(a, b); n += 1
        return s / n
    base = score(KEY); ctl = []
    for rev in (0, 1):
        for sh in range(24):
            k = {i + 1: AL[((23 - i) if rev else i) + sh - 24] if ((23 - i) if rev else i) + sh >= 24 else AL[((23 - i) if rev else i) + sh] for i in range(24)}
            if k != KEY: ctl.append((score(k), 'shift%d%s' % (sh, 'rev' if rev else '')))
    rnd = random.Random(1698); sh = []
    for _ in range(200):
        v = list(AL); rnd.shuffle(v); sh.append(score({i + 1: v[i] for i in range(24)}))
    print('runs', len(R), 'numbers', sum(len(r) for _, r in R), 'letters', sum(len(dec(r, KEY)) for _, r in R))
    print('key %.3f | best of %d shifted %.3f (%s) | best of 200 shuffled %.3f' % (base, len(ctl), max(ctl)[0], max(ctl)[1], max(sh)))
    print('PASS' if base > max(max(ctl)[0], max(sh)) else 'FAIL')
    for p, r in R: print(p, '.'.join(map(str, r)), '=', dec(r, KEY))
main()
