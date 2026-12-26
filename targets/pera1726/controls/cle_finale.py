"""Cle finale, controle de la fiche mot a mot, decryptage brut. Usage : python3 -I -B cle_finale.py <dossier> <dossier de sortie>"""
import sys, os, collections, importlib.util
d, out = sys.argv[1], sys.argv[2]
sp = importlib.util.spec_from_file_location('m', os.path.join(d, 'mesure.py')); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
F = lambda n: os.path.join(d, n)
tr, ho, add = m.pairs(F('gloses-entrainement.tsv')), m.pairs(F('gloses-107-tenu-a-l-ecart.tsv')), m.pairs(F('gloses-ajout-apres-mesure.tsv'))
# controle supplementaire, NON prevu au protocole : cle gelee contre le media 108
kt, _ = m.key(tr)
new = [(g, v) for g, v in add[18:] if v != '?']
cov = [(g, v) for g, v in new if g in kt]
w = [m.agree(x, cov) for x in m.shuffles(kt, 200)]
print('media 108 (non prevu) : %d groupes alignes, %d couverts, accord %.3f, meilleur temoin %.3f' % (len(new), len(cov), m.agree(kt, cov), max(w)))
# cle : tout sauf les groupes mal decoupes du media 94
bad = {'309', '129', '206'}
c = collections.defaultdict(collections.Counter)
for i, (g, v) in enumerate(tr + ho + add):
    if v == '?' or (i < len(tr) and g in bad): continue
    c[g][v] += 1
ctx = {'218': ('tre', 2), '357': ('sieur', 2), '374': ('in', 3), '239': ('t', 3), '255': ('meme', 2), '85': ('me', 2), '412': ('doc', 1), '383': ('fo', 1),
       '395': ('na', 1), '44': ('garde', 1), '407': ('sou', 1), '299': ('ns', 1), '215': ('premier', 1), '484': ('loi', 1), '259': ('ex', 1), '95': ('mi', 1), '393': ('fu', 1)}
assert not set(ctx) & set(c)
rows = [(int(g), x.most_common(1)[0][0], 'gloss', sum(x.values()), ' / '.join(k for k, _ in x.most_common()[1:])) for g, x in c.items()]
rows += [(int(g), v, 'context, repeated' if n > 1 else 'context, once', n, '') for g, (v, n) in ctx.items()]
rows.sort()
K = {str(r[0]): r for r in rows}
with open(os.path.join(out, 'key.tsv'), 'x', encoding='utf-8') as f:
    f.write('group\tvalue\tbasis\tuses\tother_forms\n')
    for r in rows: f.write('\t'.join(map(str, r)) + '\n')
print('cle', len(rows), collections.Counter(r[2] for r in rows))
runs = m.cible(F('cible-A.txt')); seq = [g for r in runs for g in r]
W = [l.rstrip('\n').split('\t') for l in open(F('mots.tsv'), encoding='utf-8') if l[0] != '#']
assert [g for x in W for g in x[0].split()] == seq, 'la fiche ne suit pas le chiffre'
for gs, word, cl in W:
    b = {K[g][2] if g in K else 'open' for g in gs.split()}
    want = 'U' if 'open' in b else 'R' if 'context, once' in b else 'P' if 'context, repeated' in b else 'S'
    if want != cl: print('classe a justifier', word, gs, 'attendu', want, 'note', cl)
n = collections.Counter(x[2] for x in W)
print('mots', len(W), dict(n), 'S+P %.3f' % ((n['S'] + n['P']) / len(W)))
print('groupes', len(seq), 'distincts', len(set(seq)), 'gloses', sum(g in K and K[g][2] == 'gloss' for g in seq), 'contexte', sum(g in ctx for g in seq), 'ouverts', sorted({g for g in seq if g not in K}, key=int))
with open(os.path.join(out, 'decryption.txt'), 'x', encoding='utf-8') as f:
    f.write('# Output of key.tsv, group by group. value = gloss of the time; {value} = drawn from context; <n> = no value.\n')
    for r in runs: f.write(' '.join((K[g][1] if K[g][2] == 'gloss' else '{' + K[g][1] + '}') if g in K else '<' + g + '>' for g in r) + '\n')
