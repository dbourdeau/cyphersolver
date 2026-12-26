"""Mesures 1 et 2 du PREREG. Usage : python3 -I -B mesure_1727.py 1|2 <dossier> <mesure.py de pera1726> <key.tsv publiee> [corpus]"""
import sys, os, re, math, random, collections, importlib.util
what, d, mp, kp = sys.argv[1:5]
sp = importlib.util.spec_from_file_location('m', mp); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
rows = [l.rstrip('\n').split('\t') for l in open(kp, encoding='utf-8')][1:]
gl = {r[0]: m.norm(r[1]) for r in rows if r[2] == 'gloss'}
ctx = {r[0]: m.norm(r[1]) for r in rows if r[2] != 'gloss'}
runs = []
for l in open(os.path.join(d, 'gloses-1727.tsv'), encoding='utf-8'):
    if l[0] == '#': continue
    g, v, med = l.rstrip('\n').split('\t'); g, v = g.split(), v.split('/')
    assert len(g) == len(v), l
    runs.append((g, v, med))
ps = [(a, b) for g, v, _ in runs for a, b in zip(g, v)]

def shuf(k, n, seed=1727):
    r = random.Random(seed); gs, vs = list(k), list(k.values())
    for _ in range(n):
        w = vs[:]; r.shuffle(w); yield dict(zip(gs, w))

if what == '1':
    al = [(g, v) for g, v in ps if v != '?']; cov = [(g, v) for g, v in al if g in gl]
    print('groupes', len(ps), 'distincts', len({g for g, _ in ps}), 'alignes', len(al), 'couverts par une glose de 1725', len(cov), 'exacts', sum(gl[g] == m.norm(v) for g, v in cov))
    print('ecarts', [(g, gl[g], m.norm(v)) for g, v in cov if gl[g] != m.norm(v)])
    s = m.agree(gl, cov); w = [m.agree(x, cov) for x in shuf(gl, 200)]
    print('1b accord %.3f ; meilleur temoin %.3f ; moyenne %.3f ; reussi %s' % (s, max(w), sum(w) / 200, s >= .85 and s >= max(w) + .30))
    full = [(g, v) for g, v, _ in runs if all(x in gl for x in g) and '?' not in v]
    fp = [(a, b) for g, v in full for a, b in zip(g, v)]
    if fp: print('1a suites entierement couvertes', len(full), 'sur', len(runs), 'accord %.3f' % m.agree(gl, fp))
    seen = collections.defaultdict(set)
    for g, v in al:
        if g in ctx: seen[g].add(m.norm(v))
    print('valeurs de contexte vues', {g: (ctx[g], sorted(v)) for g, v in seen.items()}, '; non vues', sorted(set(ctx) - set(seen), key=int))
    print('valeurs nouvelles', {g: sorted({m.norm(v) for h, v in al if h == g}) for g in sorted({g for g, _ in al} - set(gl) - set(ctx), key=int)})
else:
    c = collections.defaultdict(collections.Counter)
    for g, v in ps:
        if v != '?' and g not in gl: c[g][m.norm(v)] += 1
    k = dict(gl); k.update({g: x.most_common(1)[0][0] for g, x in c.items()})
    txt = m.norm(open(sys.argv[5], encoding='utf-8', errors='ignore').read())
    c3, c2 = collections.Counter(), collections.Counter()
    for i in range(len(txt) - 2): c3[txt[i:i + 3]] += 1; c2[txt[i:i + 2]] += 1
    rr = m.cible(os.path.join(d, 'cible-45.txt'))
    def score(kk):
        t = n = 0
        for r in rr:
            seg = []
            for g in r + [None]:
                if g in kk: seg.append(kk[g]); continue
                if len(seg) >= 2:
                    s = ''.join(seg)
                    for i in range(len(s) - 2): t += math.log((c3[s[i:i + 3]] + .1) / (c2[s[i:i + 2]] + 2.6)); n += 1
                seg = []
        return t / n
    tot = sum(map(len, rr))
    print('corpus', len(txt), 'lettres ; cle', len(k), '; cible', tot, 'groupes', len({g for r in rr for g in r}), 'distincts, couverts', sum(g in k for r in rr for g in r))
    s = score(k); w = [score(x) for x in shuf(k, 5000)]
    print('score %.3f ; meilleur temoin %.3f ; moyenne %.3f ; p = %.4f' % (s, max(w), sum(w) / 5000, (1 + sum(x >= s for x in w)) / 5001))
    for r in rr: print(' '.join(k.get(g, '<' + g + '>') for g in r))
