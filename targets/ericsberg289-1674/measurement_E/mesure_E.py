# Étape 6 (mesure-E) : MESURE UNIQUE sur la pièce E (P135, 2/12/1674). python3 -I -B mesure_E.py
# Charge pour la première fois les gloses de lecture-E/lecteur{A,B}/P135.txt (hachés vérifiés).
# Écrit sortie/mesure_E_brut.txt en mode 'x' : un second passage échoue.
import sys, os, json, random, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import lib
BASE = os.path.dirname(HERE); PAGE = '135'
SEED = 20261221; NW = 200
CRIT = json.load(open(os.path.join(HERE, 'sortie', 'critere.json')))
assert CRIT['faisable'] is True
X, Y, N = CRIT['X'], CRIT['Y'], CRIT['N']
assert (X, Y, N) == (0.50, 0.15, 30), 'critère différent du PREREG'
EXPECTED = json.load(open(os.path.join(HERE, 'sortie', 'sha256_lecture_E.json')))
OUTP = os.path.join(HERE, 'sortie', 'mesure_E_brut.txt')
fh = open(OUTP, 'x', encoding='utf-8')
def say(s=''): fh.write(s + '\n'); print(s)

J = json.load(open(os.path.join(HERE, 'sortie', 'table_v2.json')))
tab = {int(k): tuple(v) for k, v in J['table'].items()}; letter = J['lettre_frequente']
G = {}
for r in 'AB':
    path = os.path.join(BASE, 'lecture-E', f'lecteur{r}', f'P{PAGE}.txt')
    h = hashlib.sha256(open(path, 'rb').read()).hexdigest()
    assert h == EXPECTED[f'lecteur{r}/P{PAGE}.txt'], f'hache différent : {path}'
    G[r] = lib.parse(path)
    # contrôle : les nombres lus avec glose = les nombres gelés sans glose
    ref = lib.parse(os.path.join(HERE, 'inputs', f'lecteur{r}_P{PAGE}_nombres_sans_gloses.txt'), with_gloss=False)
    assert [g['toks'] for g in G[r]] == [g['toks'] for g in ref], f'nombres différents de la copie gelée ({r})'
say(f'# Mesure unique pièce E (P{PAGE}) — hachés vérifiés ; table v2 ({len(tab)} connus) ; critère X={X} Y={Y} N={N}')

def portion(r, shift=0):
    grs = G[r]; its = []
    for i, gr in enumerate(grs):
        j = i + shift
        if not (0 <= j < len(grs)): continue
        tgt = dict(grs[j]); tgt['raw'] = gr['raw']; tgt['g'] = gr['g']
        it, _ = lib.build_items([tgt], r); its += it
    return its

def evaluate(test):
    tot, by = lib.score_set(test, tab); a = lib.acc(tot['correct'], tot['known'])
    rng = random.Random(SEED); wit = []
    for _ in range(NW):
        t, _ = lib.score_set(test, lib.perm_tab(tab, rng)); wit.append(lib.acc(t['correct'], t['known']))
    tf, _ = lib.score_set(test, lib.freq_tab(tab, letter)); fq = lib.acc(tf['correct'], tf['known'])
    return tot, by, a, wit, fq

verdicts = {}
for r in 'AB':
    from collections import Counter
    st = Counter(lib.gloss_info(g['raw'])[1] for g in G[r])
    test = portion(r)
    tot, by, a, wit, fq = evaluate(test)
    best = max(max(wit), fq)
    ok = (tot['known'] >= N) and (a >= X) and (a >= best + Y)
    verdicts[r] = ok
    say(f'\n## Lecteur {r} (portion : tous les groupes de {r} portant une glose non exclue ; glose et nombres de {r})')
    say(f'statuts des gloses (22 groupes) : {dict(st)}')
    say(f'{len(test)} groupes glosés, {tot["n"]} nombres, connus {tot["known"]} (couverture {lib.acc(tot["known"], tot["n"]):.3f}), nuls prédits {tot["nulls"]}, corrects {tot["correct"]}')
    say(f'ACCORD {a:.3f} | témoins permutés max {max(wit):.3f} moy {sum(wit)/NW:.3f}, rang (témoins >= réel) {sum(1 for v in wit if v >= a)}/{NW} | témoin fréquences ({letter!r}) {fq:.3f} | strict {tot["strict"]}/{tot["known"]}')
    say(f'critère : connus {tot["known"]} >= {N} : {tot["known"] >= N} ; accord >= {X} : {a >= X} ; accord >= meilleur témoin {best:.3f} + {Y} = {best+Y:.3f} : {a >= best + Y} -> {"ATTEINT" if ok else "NON ATTEINT"}')
    for k, c in sorted(by.items()):
        say(f'   {k:22s} groupes {c["groupes"]:3d} nombres {c["n"]:3d} connus {c["known"]:3d} corrects {c["correct"]:3d} accord {lib.acc(c["correct"], c["known"]):.3f}')
    say('détail (groupe | statut | glose normalisée | nombres -> valeurs prédites (? inconnu, ∅ nul, × douteux) | corrects/connus) :')
    for t in test:
        s = lib.score_group(t['nums'], t['gloss'], tab)
        pred = ' '.join(('×' if n is None else f'{n}:{(tab[n][0] or "∅") if n in tab else "?"}') for n in t['nums'])
        say(f'  P{t["page"]}.g{t["gid"]} | {t["statut"]} | {t["gloss"]} | {pred} | {s["correct"]}/{s["known"]}')
    say(f'sensibilité à l\'attache (DESCRIPTIF, non décisif) :')
    for d, name in ((-1, 'glose du groupe g notée sur les nombres de g-1 (arrière)'), (+1, 'glose du groupe g notée sur les nombres de g+1 (avant)')):
        tt = portion(r, d); t2, _, a2, w2, f2 = evaluate(tt)
        say(f'   décalage {d:+d} : {name} : {len(tt)} groupes, connus {t2["known"]}, corrects {t2["correct"]}, accord {a2:.3f} | témoins max {max(w2):.3f} | fréquences {f2:.3f}')
    o = 'B' if r == 'A' else 'A'
    conf = lib.confirmed_groups(G[r], G[o]); tc, _ = lib.build_items(conf, r)
    t3, _, a3, w3, f3 = evaluate(tc)
    say(f'   annexe (DESCRIPTIF) portion règle D (nombres confirmés par {o}) : {len(tc)} groupes, connus {t3["known"]}, corrects {t3["correct"]}, accord {a3:.3f} | témoins max {max(w3):.3f}')
cls = ('gloses prédites : table partiellement validée' if all(verdicts.values()) else 'non concluant')
say(f'\n## Verdict : A {"atteint" if verdicts["A"] else "non atteint"}, B {"atteint" if verdicts["B"] else "non atteint"} -> classe : {cls}')
fh.close()
