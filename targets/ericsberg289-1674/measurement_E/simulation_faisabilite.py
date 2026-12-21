# Étape 4b (mesure-E) : faisabilité à la taille de E, par sous-échantillonnage des portions de CV (aucune glose de E).
# python3 -I -B simulation_faisabilite.py -> sortie/simulation_faisabilite.txt, sortie/critere.json
import sys, os, json, random
HERE = os.path.dirname(os.path.abspath(__file__))
J = json.load(open(os.path.join(HERE, 'sortie', 'cv_groupes.json')))['rows']
SEED = 20261221; NDRAW = 2000; NW = 200
XS = [0.40, 0.45, 0.50]; YS = [0.05, 0.10, 0.15]; N = 30
out = []
def say(s=''): out.append(s); print(s)
def q(v, p): v = sorted(v); return v[min(len(v) - 1, int(p * len(v)))]
say('# Simulation de faisabilité à la taille de E (tirages de groupes de la portion E des tours de CV)')
sims = {}
for K in (30, 40):
    rng = random.Random(SEED); recs = []
    for key in sorted(J):
        held, r, rule = key.split('|')
        if rule != 'E': continue
        rows = [x for x in J[key] if x['known'] > 0]
        for _ in range(NDRAW):
            idx = list(range(len(rows))); rng.shuffle(idx); k = c = f = 0; w = [0] * NW; ng = 0
            for i in idx:
                x = rows[i]; k += x['known']; c += x['correct']; f += x['freq']; ng += 1
                for j in range(NW): w[j] += x['wit'][j]
                if k >= K: break
            recs.append(dict(tour=held, lecteur=r, k=k, ng=ng, acc=c / k, w=[v / k for v in w], fq=f / k))
    sims[K] = recs
    acc = [x['acc'] for x in recs]; wm = [max(x['w']) for x in recs]
    say(f'\n## K = {K} connus ({len(recs)} tirages ; groupes par tirage médiane {q([x["ng"] for x in recs], .5)})')
    say(f'accord réel : q05 {q(acc,.05):.3f} q25 {q(acc,.25):.3f} médiane {q(acc,.5):.3f} q75 {q(acc,.75):.3f}')
    say(f'max des 200 témoins : médiane {q(wm,.5):.3f} q95 {q(wm,.95):.3f} q99 {q(wm,.99):.3f} ; témoin fréquences médiane {q([x["fq"] for x in recs],.5):.3f} q95 {q([x["fq"] for x in recs],.95):.3f}')
    say(f'{"X":>5s} {"Y":>5s} | {"puissance":>9s} {"faux pos.":>9s} {"P(max tém.>=X)":>14s} | puissance par tour x lecteur')
    for X in XS:
        for Y in YS:
            pw = [x['acc'] >= X and x['acc'] >= max(max(x['w']), x['fq']) + Y for x in recs]
            fp = [x['w'][0] >= X and x['w'][0] >= max(max(x['w'][1:]), x['fq']) + Y for x in recs]
            pm = [max(x['w']) >= X for x in recs]
            per = {}
            for x, p in zip(recs, pw): per.setdefault(f'{x["tour"]}{x["lecteur"]}', []).append(p)
            say(f'{X:5.2f} {Y:5.2f} | {sum(pw)/len(pw):9.3f} {sum(fp)/len(fp):9.4f} {sum(pm)/len(pm):14.3f} | '
                + ' '.join(f'{t}:{sum(v)/len(v):.2f}' for t, v in sorted(per.items())))
# choix selon la règle écrite dans LOG.md avant ce run
recs = sims[N]; ok = []
for X in XS:
    for Y in YS:
        pw = sum(x['acc'] >= X and x['acc'] >= max(max(x['w']), x['fq']) + Y for x in recs) / len(recs)
        fp = sum(x['w'][0] >= X and x['w'][0] >= max(max(x['w'][1:]), x['fq']) + Y for x in recs) / len(recs)
        pm = sum(max(x['w']) >= X for x in recs) / len(recs)
        if fp <= 0.01 and pm <= 0.05 and pw >= 0.60: ok.append((Y, X, pw, fp, pm))
if ok:
    Y, X, pw, fp, pm = max(ok)
    say(f'\nCHOIX (règle du LOG) : X = {X:.2f}, Y = {Y:.2f}, N = {N} ; à K = {N} : puissance {pw:.3f}, faux positif {fp:.4f}, P(max témoins >= X) {pm:.3f} -> FAISABLE')
    crit = dict(X=X, Y=Y, N=N, puissance=pw, faux_positif=fp, p_max_temoins_ge_X=pm, faisable=True)
else:
    say('\nAucun (X, Y) ne satisfait la règle -> INFAISABLE'); crit = dict(faisable=False, N=N)
json.dump(crit, open(os.path.join(HERE, 'sortie', 'critere.json'), 'w'), indent=1)
open(os.path.join(HERE, 'sortie', 'simulation_faisabilite.txt'), 'w').write('\n'.join(out) + '\n')
