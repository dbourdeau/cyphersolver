"""Power of B, and control C (order). Usage: check2.py values.tsv (of PR #4279)."""
import pathlib, io, contextlib, bisect, statistics
src = pathlib.Path(__file__).with_name('check.py').read_text(encoding='utf-8').split("true = {k: v[0]")[0]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
allv = [x.split(' / ')[0] for v in vals for x in v]
# D: every T/N word of the four telegrams is a slot; the open words are breaks
E = {'gastando': 'estando', 'imprima': 'hable', 'majestad': 'juicio', 'impedir': 'guardar', 'imprimale': 'háblele', 'penar': 'oír', 'cocen': 'aluden', 'reconto': 'pongo'}
known = {n(p[2]): re.sub(r'\(.*', '', p[3]).strip() for p in words if p[4] in 'TN'}
T2 = {}
texts = {l.split('\t')[0]: l.split('\t')[4] for l in git('copiadores1893/telegrams.tsv').splitlines()[1:]}
for t, s in texts.items():
    out = []
    for w in re.findall(r'\w+', s.replace('procintos-', 'procintos ')):
        k = n(w); k = {'triaste': 'traste'}.get(k, k)
        if k in known: out.append('{%s}' % k)
        elif k in E: out.append(E[k])
        elif any(n(p[2]) == k and p[4] == 'O' for p in words): out.append('|')
        else: out.append(w)
    T2[t] = ' '.join(out)
print(T2, len(known))
T = T2; rng = random.Random(1895); ps = []
for _ in range(200):
    six = rng.sample(sorted(known), 6); o = score(known)['all']
    ps.append(sum(score({**known, **{k: rng.choice(allv) for k in six}})['all'] >= o for _ in range(500)) / 500)
print('D: sets that pass at 1%:', sum(p <= .01 for p in ps), 'of 200; median share', statistics.median(ps))
# C
ref = {}
for f in ('key_frozen.tsv', 'key.tsv', 'camacho1900/clave_hacienda_1899_1900.tsv', 'may_june1899/values.tsv', 'zamacona1910/dictionary.tsv'):
    for c, v in table(git(f)).items(): ref.setdefault(c, v[0])
codes = sorted(ref); srt = sorted(n(v) for v in allv)
rank = lambda v: bisect.bisect_left(srt, n(v)) / len(srt)
W6 = {'ropilla': 'publicación', 'verdugos': 'términos', 'embreadura': 'definitivamente', 'relajo': 'premio', 'procinto': 'pendiente', 'engrazo': 'descuento'}
med = {}; tot = 0
for k, v in W6.items():
    i = bisect.bisect_left(codes, k); lo = [c for c in codes[:i] if c[:2] == k[:2] and c != k][-4:]; hi = [c for c in codes[i:] if c[:2] == k[:2] and c != k][:4]
    nb = lo + hi; med[k] = statistics.median(rank(ref[c]) for c in nb); d = abs(rank(v) - med[k]); tot += d
    tr = sorted(n(ref[c])[:3] for c in nb)
    print(k, v, 'in ref:', ref.get(k), '| between:', tr[0] <= n(v)[:3] <= tr[-1], '| dist %.3f' % d, '| single %.4f' % (sum(abs(rank(x) - med[k]) <= d for x in allv) / len(allv)), [(c, ref[c]) for c in nb])
c = sum(sum(abs(rank(rng.choice(allv)) - med[k]) for k in W6) <= tot for _ in range(10000))
print('C: total', round(tot, 3), 'draws as close', c, 'of 10000')
