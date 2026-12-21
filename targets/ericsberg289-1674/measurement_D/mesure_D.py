# Étape 5 : MESURE UNIQUE sur la pièce D (P128-P132, 18/11/1674). python3 -I -B mesure_D.py
# Charge pour la première fois les gloses de lecture-D/. Écrit sortie/mesure_D_brut.txt en mode 'x' (refuse un 2e run).
import sys, os, json, random, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
BASE = os.path.dirname(HERE); PAGES = ['128', '129', '130', '131', '132']
SEED = 20261221; NW = 200
X, Y, N = 0.50, 0.15, 80   # critère PREREG.md
EXPECTED = json.load(open(os.path.join(HERE, 'sortie', 'sha256_lecture_D.json')))
OUTP = os.path.join(HERE, 'sortie', 'mesure_D_brut.txt')
fh = open(OUTP, 'x', encoding='utf-8')
def say(s=''): fh.write(s + '\n'); print(s)

J = json.load(open(os.path.join(HERE, 'sortie', 'table_apprise.json')))
tab = {int(k): tuple(v) for k, v in J['table'].items()}; letter = J['lettre_frequente']
G = {}
for r in 'AB':
    G[r] = {}
    for p in PAGES:
        path = os.path.join(BASE, 'lecture-D', f'lecteur{r}', f'P{p}.txt')
        h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
        assert h == EXPECTED[f'lecteur{r}/P{p}.txt'], f'hache différent : {path}'
        G[r][p] = lib.parse(path)
say('# Mesure unique pièce D — hachés des lectures D vérifiés')
verdicts = {}
for r, o in (('A', 'B'), ('B', 'A')):
    test = []; excl = {}
    for p in PAGES:
        conf = lib.confirmed_groups(G[r][p], G[o][p])
        it, st = lib.build_items(conf, r); test += it
        for k, v in st.items(): excl[k] = excl.get(k, 0) + v
    tot, by = lib.score_set(test, tab); a = lib.acc(tot['correct'], tot['known'])
    rng = random.Random(SEED); wit = []
    for _ in range(NW):
        t, _ = lib.score_set(test, lib.perm_tab(tab, rng)); wit.append(lib.acc(t['correct'], t['known']))
    tf, _ = lib.score_set(test, lib.freq_tab(tab, letter)); fq = lib.acc(tf['correct'], tf['known'])
    best = max(max(wit), fq)
    ok = (tot['known'] >= N) and (a >= X) and (a >= best + Y)
    verdicts[r] = ok
    say(f'\n## Lecteur {r} (portion : groupes de {r} dont la suite de nombres figure à l\'identique chez {o} ; glose de {r})')
    say(f'statuts des gloses des groupes confirmés : {excl}')
    say(f'{len(test)} groupes glosés, {tot["n"]} nombres, connus {tot["known"]} (couverture {tot["known"]/tot["n"]:.3f}), nuls prédits {tot["nulls"]}, corrects {tot["correct"]}')
    say(f'ACCORD {a:.3f} | témoins permutés max {max(wit):.3f} moy {sum(wit)/NW:.3f}, rang (témoins >= réel) {sum(1 for v in wit if v >= a)}/{NW} | témoin fréquences ({letter!r}) {fq:.3f} | strict {tot["strict"]}/{tot["known"]}')
    say(f'critère : connus {tot["known"]} >= {N} : {tot["known"] >= N} ; accord >= {X} : {a >= X} ; accord >= meilleur témoin {best:.3f} + {Y} = {best+Y:.3f} : {a >= best + Y} -> {"ATTEINT" if ok else "NON ATTEINT"}')
    for k, c in sorted(by.items()):
        say(f'   {k:22s} groupes {c["groupes"]:3d} nombres {c["n"]:3d} connus {c["known"]:3d} corrects {c["correct"]:3d} accord {lib.acc(c["correct"], c["known"]):.3f}')
    say('détail (page.groupe | statut | glose normalisée | nombres -> valeurs prédites (? inconnu, ∅ nul) | corrects/connus) :')
    for t in test:
        s = lib.score_group(t['nums'], t['gloss'], tab)
        pred = ' '.join(f'{n}:{(tab[n][0] or "∅") if n in tab else "?"}' for n in t['nums'])
        say(f'  P{t["page"]}.g{t["gid"]} | {t["statut"]} | {t["gloss"]} | {pred} | {s["correct"]}/{s["known"]}')
cls = ('gloses prédites : table partiellement validée' if all(verdicts.values()) else 'non concluant')
say(f'\n## Verdict : A {"atteint" if verdicts["A"] else "non atteint"}, B {"atteint" if verdicts["B"] else "non atteint"} -> classe : {cls}')
fh.close()
