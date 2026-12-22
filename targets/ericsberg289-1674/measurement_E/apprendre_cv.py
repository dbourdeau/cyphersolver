# Étapes 2-3 (mesure-E) : table v2 apprise sur 21/10 (P109,P111,P112), 30/10 (P123,P126,P127) et 18/11 (P128-P132),
# validation croisée « laisser une pièce de côté » (3 tours) contre 200 témoins permutés + témoin « fréquences ».
# python3 -I -B apprendre_cv.py -> sortie/apprentissage_CV.txt, sortie/table_v2.json, sortie/cv_groupes.json
# Ne lit AUCUNE glose de la pièce E (les seuls fichiers lus sont inputs/lecteur{A,B}_P1xx.txt des pièces d'apprentissage).
import sys, os, json, random
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib

INP = os.path.join(HERE, 'inputs'); OUT = os.path.join(HERE, 'sortie')
PIECES = {'21/10': ['109', '111', '112'], '30/10': ['123', '126', '127'], '18/11': ['128', '129', '130', '131', '132']}
SEED = 20261221; NW = 200; ITERS = 30
out = []
def say(s=''): out.append(s); print(s)

ALL = [p for ps in PIECES.values() for p in ps]
G = {r: {p: lib.parse(os.path.join(INP, f'lecteur{r}_P{p}.txt')) for p in ALL} for r in 'AB'}

def train_items(pages):
    items = []; st = Counter()
    for r in 'AB':
        for p in pages:
            it, s = lib.build_items(G[r][p], r); items += it; st.update(s)
    return items, st

def portion_E(r, pages, shift=0):
    """Règle E : tous les groupes de r portant une glose non exclue, glose et nombres de r.
    shift d : la glose du groupe g est notée sur les nombres du groupe g+d (même page)."""
    its = []
    for p in pages:
        grs = G[r][p]
        for i, gr in enumerate(grs):
            j = i + shift
            if not (0 <= j < len(grs)): continue
            tgt = dict(grs[j]); tgt['raw'] = gr['raw']; tgt['g'] = gr['g']
            it, _ = lib.build_items([tgt], r); its += it
    return its

def portion_D(r, pages):
    o = 'B' if r == 'A' else 'A'; its = []
    for p in pages:
        it, _ = lib.build_items(lib.confirmed_groups(G[r][p], G[o][p]), r); its += it
    return its

def per_group(tab, test, letter):
    """scores par groupe : known, correct réel, corrects des 200 témoins, correct fréquences."""
    rng = random.Random(SEED); perms = [lib.perm_tab(tab, rng) for _ in range(NW)]; ft = lib.freq_tab(tab, letter)
    rows = []
    for t in test:
        s = lib.score_group(t['nums'], t['gloss'], tab)
        w = [lib.score_group(t['nums'], t['gloss'], pt)['correct'] for pt in perms]
        f = lib.score_group(t['nums'], t['gloss'], ft)['correct']
        rows.append(dict(page=t['page'], g=t['gid'], statut=t['statut'], type=s['type'], n=s['n'], known=s['known'],
                         correct=s['correct'], wit=w, freq=f))
    return rows

def summarize(rows):
    K = sum(x['known'] for x in rows); C = sum(x['correct'] for x in rows); N = sum(x['n'] for x in rows)
    wit = [lib.acc(sum(x['wit'][i] for x in rows), K) for i in range(NW)]
    fq = lib.acc(sum(x['freq'] for x in rows), K); a = lib.acc(C, K)
    return dict(groupes=len(rows), n=N, known=K, correct=C, acc=a, wmax=max(wit), wmoy=sum(wit) / NW,
                rang=sum(1 for v in wit if v >= a), freq=fq)

def line(tag, s):
    return (f'  {tag:34s} groupes {s["groupes"]:3d} nombres {s["n"]:4d} connus {s["known"]:4d} corrects {s["correct"]:4d} '
            f'-> accord {s["acc"]:.3f} | témoins max {s["wmax"]:.3f} moy {s["wmoy"]:.3f} rang {s["rang"]}/{NW} | fréquences {s["freq"]:.3f}')

say('# mesure-E — apprentissage + validation croisée « laisser une pièce de côté » ; aucune glose de E chargée')
cvrows = {}; summ = {}
for held, hp in PIECES.items():
    tr = [p for k, ps in PIECES.items() if k != held for p in ps]
    items, st = train_items(tr)
    tab = lib.Model().fit(items, ITERS).table()
    letter = Counter(ch for it in items for ch in it['gloss']).most_common(1)[0][0]
    nn = sum(1 for e in tab.values() if e[0] == '')
    say(f'\n## pièce tenue à l\'écart {held} (pages {",".join(hp)}) ; apprentissage {len(items)} groupes glosés {dict(st)} ; '
        f'table {len(tab)} connus dont {nn} nuls ; lettre fréquente {letter!r}')
    for r in 'AB':
        for rule, test in (('E', portion_E(r, hp)), ('D', portion_D(r, hp)), ('E-1', portion_E(r, hp, -1)), ('E+1', portion_E(r, hp, +1))):
            rows = per_group(tab, test, letter); s = summarize(rows)
            cvrows[f'{held}|{r}|{rule}'] = rows; summ[f'{held}|{r}|{rule}'] = s
            say(line(f'lecteur {r} portion {rule}', s))
        # détail par type et statut (règle E)
        by = Counter(); byk = Counter()
        for x in cvrows[f'{held}|{r}|E']:
            for key in (x['type'], 'statut:' + x['statut']): by[key] += x['correct']; byk[key] += x['known']
        say('     détail E : ' + ' ; '.join(f'{k} {by[k]}/{byk[k]} = {lib.acc(by[k], byk[k]):.3f}' for k in sorted(byk)))

say('\n## Poolé (règle E, 3 tours x 2 lecteurs)')
for rule in ('E', 'D', 'E-1', 'E+1'):
    rows = [x for k, v in cvrows.items() if k.endswith('|' + rule) for x in v]
    s = summarize(rows); summ['pool|' + rule] = s; say(line(f'poolé portion {rule}', s))
mins = min(summ[f'{h}|{r}|E']['acc'] for h in PIECES for r in 'AB')
say(f'Plus faible accord (tour x lecteur, règle E) : {mins:.3f}')
pe = summ['pool|E']; bw = max(pe['wmax'], pe['freq'])
say(f'Faisabilité CV : poolé {pe["acc"]:.3f} vs meilleur témoin {bw:.3f} + 0,15 = {bw + 0.15:.3f} -> {"FAISABLE" if pe["acc"] > bw + 0.15 else "INFAISABLE"}')

# Table v2 finale : les 3 pièces, lecteurs A et B
items, st = train_items(ALL)
log = []; m = lib.Model().fit(items, ITERS, log); tab = m.table()
letter = Counter(ch for it in items for ch in it['gloss']).most_common(1)[0][0]
say(f'\n## Table v2 (11 pages, lecteurs A et B) : {len(items)} groupes glosés {dict(st)} ; {len(tab)} nombres connus dont '
    f'{sum(1 for e in tab.values() if e[0] == "")} nuls ; lettre fréquente {letter!r}')
say('  ' + log[0] + ' ... ' + log[-1])
say('  longueur des valeurs : ' + ', '.join(f'{L}:{c}' for L, c in sorted(Counter(len(e[0]) for e in tab.values()).items())))
old = {int(k): v[0] for k, v in json.load(open(os.path.join(os.path.dirname(HERE), 'mesure-D', 'sortie', 'table_apprise.json')))['table'].items()}
new = {n: e[0] for n, e in tab.items()}
add = sorted(set(new) - set(old)); rem = sorted(set(old) - set(new)); chg = sorted(n for n in set(new) & set(old) if new[n] != old[n])
say(f'  comparaison avec la table de mesure-D (123) : {len(set(new) & set(old)) - len(chg)} identiques, {len(chg)} changées, {len(add)} ajoutées, {len(rem)} retirées')
say('  changées : ' + ', '.join(f'{n} {old[n]!r}->{new[n]!r}' for n in chg))
say('  retirées : ' + ', '.join(f'{n} {old[n]!r}' for n in rem))
say('  ajoutées : ' + ', '.join(f'{n} {new[n]!r}' for n in add))
for n in sorted(tab): say(f'  {n:5d} -> {tab[n][0]!r:16s} top {tab[n][1]:.2f} part {tab[n][2]:.2f} total {tab[n][3]:.2f}')
json.dump(dict(table={str(n): e for n, e in sorted(tab.items())}, lettre_frequente=letter, iters=ITERS, alpha=m.alpha,
               seuils=dict(min_top=1.0, min_share=0.5), pages=ALL), open(os.path.join(OUT, 'table_v2.json'), 'w'),
          ensure_ascii=False, indent=0)
json.dump(dict(rows=cvrows, summary=summ), open(os.path.join(OUT, 'cv_groupes.json'), 'w'), ensure_ascii=False)
open(os.path.join(OUT, 'apprentissage_CV.txt'), 'w').write('\n'.join(out) + '\n')
