"""Mesures 1 et 2 du PREREG. Usage : python3 -I -B mesure.py 1 <dossier>  |  2 <dossier> <corpus>"""
import sys, re, random, math, collections, unicodedata, os

def norm(s):
    s = unicodedata.normalize('NFD', s.lower())
    s = ''.join(c for c in s if 'a' <= c <= 'z')
    return s.replace('v', 'u').replace('j', 'i').replace('y', 'i')

def pairs(path):
    out = []
    for l in open(path, encoding='utf-8'):
        if l.startswith('#') or not l.strip():
            continue
        g, v, _ = l.rstrip('\n').split('\t')
        g, v = g.split(), v.split('/')
        assert len(g) == len(v), l
        out += [(a, b) for a, b in zip(g, v)]
    return out

def key(ps):
    d = collections.defaultdict(collections.Counter)
    for g, v in ps:
        if v != '?':
            d[g][norm(v)] += 1
    return {g: c.most_common(1)[0][0] for g, c in d.items()}, d

def lev(a, b):
    p = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        q = [i]
        for j, y in enumerate(b, 1):
            q.append(min(p[j] + 1, q[-1] + 1, p[j - 1] + (x != y)))
        p = q
    return p[-1]

def agree(k, ps):
    a = ''.join(k[g] for g, v in ps)
    b = ''.join(norm(v) for g, v in ps)
    return 1 - lev(a, b) / max(len(a), len(b))

def shuffles(k, n):
    r = random.Random(1726)
    gs, vs = list(k), list(k.values())
    for _ in range(n):
        w = vs[:]
        r.shuffle(w)
        yield dict(zip(gs, w))

def cible(path):
    runs, cur = [], []
    txt = ' '.join(l for l in open(path, encoding='utf-8') if not l.startswith('#'))
    for t in re.findall(r'<[^>]*>|\d+', txt):
        if t[0] == '<':
            if cur: runs.append(cur)
            cur = []
        else:
            cur.append(t)
    if cur: runs.append(cur)
    return runs

if __name__ == '__main__':
    d = sys.argv[2]
    tr = pairs(os.path.join(d, 'gloses-entrainement.tsv'))
    ho = pairs(os.path.join(d, 'gloses-107-tenu-a-l-ecart.tsv'))
    if sys.argv[1] == '1':
        k, det = key(tr)
        print('cle entrainement', len(k), 'groupes ; conflits', {g: dict(c) for g, c in det.items() if len(c) > 1})
        al = [(g, v) for g, v in ho if v != '?']
        cov = [(g, v) for g, v in al if g in k]
        print('groupes 107', len(ho), 'alignes', len(al), 'couverts', len(cov), 'dont exacts', sum(k[g] == norm(v) for g, v in cov))
        print('ecarts', [(g, k[g], norm(v)) for g, v in cov if k[g] != norm(v)])
        s = agree(k, cov)
        w = [agree(x, cov) for x in shuffles(k, 200)]
        print('accord %.3f ; meilleur temoin %.3f ; moyenne temoins %.3f ; reussi %s' % (s, max(w), sum(w) / 200, s >= .85 and s >= max(w) + .30))
    else:
        k, det = key(tr + ho)
        txt = norm(open(sys.argv[3], encoding='utf-8', errors='ignore').read())
        c3, c2 = collections.Counter(), collections.Counter()
        for i in range(len(txt) - 2):
            c3[txt[i:i + 3]] += 1; c2[txt[i:i + 2]] += 1
        def score(kk):
            t = n = 0
            for r in cible(os.path.join(d, 'cible-A.txt')):
                seg = []
                for g in r + [None]:
                    if g in kk: seg.append(kk[g]); continue
                    if len(seg) >= 2:
                        s = ''.join(seg)
                        for i in range(len(s) - 2):
                            t += math.log((c3[s[i:i + 3]] + .1) / (c2[s[i:i + 2]] + 2.6)); n += 1
                    seg = []
            return t / n
        runs = cible(os.path.join(d, 'cible-A.txt'))
        tot = sum(map(len, runs)); cv = sum(g in k for r in runs for g in r)
        s = score(k); w = [score(x) for x in shuffles(k, 5000)]
        print('corpus', len(txt), 'lettres ; cle', len(k), '; cible', tot, 'groupes, couverts', cv)
        print('score %.3f ; meilleur temoin %.3f ; moyenne %.3f ; p = %.4f' % (s, max(w), sum(w) / 5000, (1 + sum(x >= s for x in w)) / 5001))
        for r in runs: print(' '.join(k.get(g, '<' + g + '>') for g in r))
