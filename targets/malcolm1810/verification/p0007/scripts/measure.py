"""[RÉPLICATION P0007 : K1prime, dictionnaire propre, graine 20261231 ; logique identique à mesure/scripts/measure.py]
PHASE 2 : UNE SEULE mesure sur P0010 (portion tenue à l'écart) avec K1 gelée. Refuse de tourner deux fois.
Vérifie d'abord les hash de GEL.sha256 (K1, PREREG, dictionnaire, corpus LM, transcriptions P0010)."""
import sys, json, random, statistics, os, subprocess
sys.path.insert(0, '/Users/bdudout/Documents/cypher/dechiffrements-europe/malcolm-1810-ior-ps-9-67-88/replication-P0007/scripts')
import mlib

S = mlib.REP + '/sorties'
FLAG = S + '/MESURE_DONE'
if os.path.exists(FLAG):
    sys.exit('mesure déjà faite : un seul passage (voir sorties/mesure_detail.json)')

# vérification du gel
for line in open(mlib.REP + '/GEL.sha256'):
    h, p = line.split(None, 1)
    p = p.strip()
    if mlib.sha(p if p.startswith('/') else mlib.REP + '/' + p) != h:
        sys.exit('GEL violé : ' + p)
print('gel vérifié')

K1 = {int(k): v for k, v in json.load(open(S + '/K1prime.json'))['map'].items()}
D = mlib.load_dict()
lm = mlib.LM(open(S + '/lm_corpus.txt').read().strip())
SEED = 20261231
THRESH_ABS, THRESH_REL = 0.65, 0.30

def decoded_text(words, key):
    out = []
    for w in words:
        t, ok = mlib.decode_word(w, key)
        if t:
            out.append(t.replace('?', 'x'))
    return ' '.join(out)

res = {'seed': SEED, 'seuils': {'abs': THRESH_ABS, 'rel': THRESH_REL}, 'lecteurs': {}}
ok_all = True
for reader in 'AB':
    ws = [w for w, l in mlib.cipher_words(mlib.HELD, reader)]
    h, n, det = mlib.score_words(ws, K1, D)
    S_mots = h / n
    ll = lm.per_char(decoded_text(ws, K1))
    rng = random.Random(SEED + (0 if reader == 'A' else 1000))
    pk, pkll, sh, shll = [], [], [], []
    for i in range(200):
        kp = mlib.permuted_key(K1, rng)
        h2, n2, _ = mlib.score_words(ws, kp, D)
        pk.append(h2 / n2 if n2 else 0.0)
        pkll.append(lm.per_char(decoded_text(ws, kp)))
    for i in range(200):
        cw = mlib.shuffled_chain(ws, rng)
        h3, n3, _ = mlib.score_words(cw, K1, D)
        sh.append(h3 / n3 if n3 else 0.0)
        shll.append(lm.per_char(decoded_text(cw, K1)))
    def dist(x):
        y = sorted(x)
        return {'min': y[0], 'mediane': statistics.median(y), 'p95': y[int(0.95 * len(y)) - 1], 'max': y[-1]}
    best = max(pk + sh)
    crit = (S_mots >= THRESH_ABS) and (S_mots >= best + THRESH_REL)
    ok_all = ok_all and crit
    res['lecteurs'][reader] = {
        'mots_chiffres_total': len(ws), 'mots_notes_>=3': n, 'mots_dans_dico': h, 'S_mots': S_mots,
        'loglik_par_lettre': ll, 'temoins_cles_permutees': dist(pk), 'temoins_chaines_melangees': dist(sh),
        'loglik_cles_permutees': dist(pkll), 'loglik_chaines_melangees': dist(shll),
        'meilleur_temoin': best, 'critere_atteint': crit,
        'figures_absentes_de_K1': sorted(set(f for w in ws for f in w if f not in K1 and f not in mlib.NOMEN)),
        'details': [{'figs': w, 'texte': t, 'dans_dico': hh} for w, t, hh in det]}
res['verdict'] = 'ATTEINT' if ok_all else 'PAS ATTEINT'
json.dump(res, open(S + '/mesure_detail.json', 'w'), indent=1, ensure_ascii=False)
open(FLAG, 'w').write('mesure faite\n')
for r in 'AB':
    x = res['lecteurs'][r]
    print(r, 'S_mots %.3f (%d/%d)  loglik %.3f  meilleur témoin %.3f  clés perm %s  chaînes %s  critère %s' % (
        x['S_mots'], x['mots_dans_dico'], x['mots_notes_>=3'], x['loglik_par_lettre'], x['meilleur_temoin'],
        x['temoins_cles_permutees'], x['temoins_chaines_melangees'], x['critere_atteint']))
print('VERDICT', res['verdict'])
