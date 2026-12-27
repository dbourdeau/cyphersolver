"""Key and readings after the glosses of January 1727 (media 110-112). Replaces cle_finale.py, kept for the first version.
Usage : python3 -I -B cle_finale_2.py <controls> <output folder, without key.tsv and decryption files>"""
import sys, os, collections, importlib.util
d, out = sys.argv[1], sys.argv[2]
sp = importlib.util.spec_from_file_location('m', os.path.join(d, 'mesure.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
F = lambda n: os.path.join(d, n)
tr, ho, add, new = (m.pairs(F(n)) for n in ('gloses-entrainement.tsv', 'gloses-107-tenu-a-l-ecart.tsv', 'gloses-ajout-apres-mesure.tsv', 'gloses-1727.tsv'))
bad = {'309', '129', '206'}  # lines of media 94 cut wrongly the first time, see cle_finale.py
c = collections.defaultdict(collections.Counter)
for i, (g, v) in enumerate(tr + ho + add + new):
    if v == '?' or (i < len(tr) and g in bad): continue
    c[g][v] += 1
# value drawn from context : (value, number of independent places)
ctx = {'218': ('tre', 2), '357': ('sieur', 2), '239': ('t', 3), '255': ('meme', 2), '377': ('soit', 2), '416': ('prince', 2),
       '395': ('na', 1), '44': ('garde', 1), '407': ('sou', 1), '299': ('ns', 1), '215': ('premier', 1), '484': ('loi', 1), '95': ('mi', 1),
       '442': ('demande', 1), '236': ('paix', 1), '128': ('ter', 1), '115': ('mu', 1), '415': ('ni', 1)}
assert not set(ctx) & set(c), set(ctx) & set(c)
rows = [(int(g), x.most_common(1)[0][0], 'gloss', sum(x.values()), ' / '.join(k for k, _ in x.most_common()[1:])) for g, x in c.items()]
rows += [(int(g), v, 'context, repeated' if n > 1 else 'context, once', n, '') for g, (v, n) in ctx.items()]
rows.sort(); K = {str(r[0]): r for r in rows}
with open(os.path.join(out, 'key.tsv'), 'x', encoding='utf-8') as f:
    f.write('group\tvalue\tbasis\tuses\tother_forms\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
print('key', len(rows), dict(collections.Counter(r[2] for r in rows)))
tot = collections.Counter()
for name, cib, mots, dec in (('21 Dec 1726', 'cible-A.txt', 'mots-2.tsv', 'decryption.txt'), ('15 Jul 1726', 'cible-45.txt', 'mots-45.tsv', 'decryption-45.txt')):
    runs = m.cible(F(cib)); seq = [g for r in runs for g in r]
    W = [l.rstrip('\n').split('\t') for l in open(F(mots), encoding='utf-8') if l[0] != '#']
    assert [g for x in W for g in x[0].split()] == seq, mots
    for x in W:
        b = {K[g][2] if g in K else 'open' for g in x[0].split()}
        want = 'U' if 'open' in b else 'R' if 'context, once' in b else 'P' if 'context, repeated' in b else 'S'
        if want == 'S' and len(x) > 3: want = 'P'   # a letter supplied, said in column 4
        assert want == x[2], (x, want)
    n = collections.Counter(x[2] for x in W); tot += n
    print(name, len(seq), 'groups', len(set(seq)), 'distinct ; words', len(W), dict(n), 'S %.3f S+P %.3f' % (n['S'] / len(W), (n['S'] + n['P']) / len(W)),
          '; open', sorted({g for g in seq if g not in K}, key=int))
    with open(os.path.join(out, dec), 'x', encoding='utf-8') as f:
        f.write('# Output of key.tsv, group by group. value = gloss of the time; {value} = drawn from context; <n> = no value.\n')
        for r in runs: f.write(' '.join((K[g][1] if K[g][2] == 'gloss' else '{' + K[g][1] + '}') if g in K else '<' + g + '>' for g in r) + '\n')
N = sum(tot.values()); print('both', N, dict(tot), 'S %.3f S+P %.3f' % (tot['S'] / N, (tot['S'] + tot['P']) / N))
