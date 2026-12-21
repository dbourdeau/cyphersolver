# Étapes 2-3 : apprentissage (21/10 = P109,P111,P112 ; 30/10 = P123,P126,P127) et validation croisée.
# python3 -I -B apprendre_cv.py  -> sortie/apprentissage_CV.txt, sortie/table_apprise.json
# Ne lit AUCUNE glose de la pièce D.
import sys, os, json, random
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib

INP = os.path.join(HERE, 'inputs'); OUT = os.path.join(HERE, 'sortie')
L1 = ['109', '111', '112']; L2 = ['123', '126', '127']
SEED = 20261221; NW = 200; ITERS = 30
out = []
def say(s=''): out.append(s); print(s)

def load(pages):
    return {r: {p: lib.parse(os.path.join(INP, f'lecteur{r}_P{p}.txt')) for p in pages} for r in 'AB'}

def train_items(G, pages):
    items = []; st = Counter()
    for r in 'AB':
        for p in pages:
            it, s = lib.build_items(G[r][p], r); items += it; st.update(s)
    return items, st

def test_items(G, pages):
    """par lecteur : groupes glosés dont la suite de nombres figure à l'identique chez l'autre lecteur."""
    res = {}
    for r, o in (('A', 'B'), ('B', 'A')):
        its = []
        for p in pages:
            conf = lib.confirmed_groups(G[r][p], G[o][p])
            it, _ = lib.build_items(conf, r); its += it
        res[r] = its
    return res

def run(tab, test):
    tot, by = lib.score_set(test, tab); return tot, by

def evaluate(tab, tests, letter):
    """tests: {lecteur: items}. Renvoie résultats réel / témoins par lecteur."""
    res = {}
    for r, test in tests.items():
        tot, by = run(tab, test)
        rng = random.Random(SEED); wit = []
        for _ in range(NW):
            t, _ = run(lib.perm_tab(tab, rng), test); wit.append((t['correct'], t['known']))
        tf, _ = run(lib.freq_tab(tab, letter), test)
        res[r] = dict(tot=tot, by=by, witck=wit, wit=[lib.acc(c, k) for c, k in wit], freqck=(tf['correct'], tf['known']),
                      freq=lib.acc(tf['correct'], tf['known']), ngroups=len(test))
    return res

G = load(L1 + L2)
say('# Apprentissage + validation croisée (mesure-D), aucune glose de D chargée')
cv = {}
for name, tr, te in (('21/10 -> 30/10', L1, L2), ('30/10 -> 21/10', L2, L1)):
    items, st = train_items(G, tr)
    m = lib.Model().fit(items, ITERS)
    tab = m.table()
    letter = Counter(ch for it in items for ch in it['gloss']).most_common(1)[0][0]
    tests = test_items(G, te)
    res = evaluate(tab, tests, letter)
    cv[name] = res
    nn = sum(1 for e in tab.values() if e[0] == '')
    say(f'\n## {name} : {len(items)} groupes glosés d\'apprentissage (statuts {dict(st)}), table {len(tab)} nombres connus dont {nn} nuls ; lettre la plus fréquente = {letter!r}')
    for r, x in res.items():
        t = x['tot']; a = lib.acc(t['correct'], t['known']); w = x['wit']
        say(f'  lecteur {r} : {x["ngroups"]} groupes, {t["n"]} nombres, connus {t["known"]} (couverture {t["known"]/t["n"]:.3f}), nuls prédits {t["nulls"]}, '
            f'corrects {t["correct"]} -> accord {a:.3f} | témoins permutés max {max(w):.3f} moy {sum(w)/len(w):.3f} ; '
            f'rang (témoins >= réel) {sum(1 for v in w if v >= a)}/{NW} | témoin fréquences {x["freq"]:.3f} | strict {t["strict"]}/{t["known"]}')
        for k, c in sorted(x['by'].items()):
            say(f'     {k:22s} groupes {c["groupes"]:3d} nombres {c["n"]:3d} connus {c["known"]:3d} corrects {c["correct"]:3d} accord {lib.acc(c["correct"], c["known"]):.3f}')

# poolé (les 2 sens, les 2 lecteurs), même indice de témoin
K = C = 0; W = [0.0] * NW; WK = [0] * NW
say('\n## Poolé')
for name, res in cv.items():
    for r, x in res.items():
        K += x['tot']['known']; C += x['tot']['correct']
pool = C / K
pw = [sum(x['witck'][i][0] for res in cv.values() for x in res.values()) /
      max(1, sum(x['witck'][i][1] for res in cv.values() for x in res.values())) for i in range(NW)]
fpool = sum(x['freqck'][0] for res in cv.values() for x in res.values()) / max(1, sum(x['freqck'][1] for res in cv.values() for x in res.values()))
say(f'Poolé : {C}/{K} = {pool:.3f} ; témoins permutés max {max(pw):.3f} moy {sum(pw)/NW:.3f} rang {sum(1 for v in pw if v >= pool)}/{NW} ; témoin fréquences {fpool:.3f}')
mins = min(lib.acc(x['tot']['correct'], x['tot']['known']) for res in cv.values() for x in res.values())
say(f'Plus faible accord (sens x lecteur) : {mins:.3f}')
best_w = max(max(pw), fpool)
say(f'Faisabilité : poolé {pool:.3f} vs meilleur témoin {best_w:.3f} + 0,15 = {best_w+0.15:.3f} -> {"FAISABLE" if pool > best_w + 0.15 else "INFAISABLE"}')

# Table finale pour D : apprise sur les 6 pages
items, st = train_items(G, L1 + L2)
log = []; m = lib.Model().fit(items, ITERS, log); tab = m.table()
letter = Counter(ch for it in items for ch in it['gloss']).most_common(1)[0][0]
say(f'\n## Table finale (P109,P111,P112,P123,P126,P127 ; lecteurs A et B) : {len(items)} groupes glosés (statuts {dict(st)}) ; {len(tab)} nombres connus dont {sum(1 for e in tab.values() if e[0]=="")} nuls ; lettre la plus fréquente {letter!r}')
say('  ' + log[0] + ' ... ' + log[-1])
lens = Counter(len(e[0]) for e in tab.values())
say('  longueur des valeurs : ' + ', '.join(f'{L}:{c}' for L, c in sorted(lens.items())))
for n in sorted(tab): say(f'  {n:5d} -> {tab[n][0]!r:16s} top {tab[n][1]:.2f} part {tab[n][2]:.2f} total {tab[n][3]:.2f}')
json.dump(dict(table={str(n): e for n, e in sorted(tab.items())}, lettre_frequente=letter, iters=ITERS, alpha=m.alpha,
               seuils=dict(min_top=1.0, min_share=0.5)), open(os.path.join(OUT, 'table_apprise.json'), 'w'), ensure_ascii=False, indent=0)
open(os.path.join(OUT, 'apprentissage_CV.txt'), 'w').write('\n'.join(out) + '\n')
