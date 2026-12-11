#!/usr/bin/env python3
"""integ_fable_0312.py — intégration des propositions Fable lot 5 (table 9933) dans la lecture de Z3-48 / Z3-53.
Pas une mesure : aucun témoin, aucun verdict. Recompte de lecture (règle de Daniel) seulement.
v1 = clé figée KEY-PROPOSAL.tsv (lecture du 11/11, reproduite).
v2 = v1 + entrées que Fable donne « pour la lecture » (KEY-PROPOSAL-large.tsv : faibles + restitués supplémentaires)
     + fusion 3865 = 9933 proposée par Fable (K3, KEY3865-R3.tsv) pour les groupes encore sans valeur.
Règle de classement v2 (brief 03/12) :
  - un mot sûr / probable en v1 garde sa classe ;
  - un mot restitué ou irrésolu en v1 que l'alignement v2 lit entièrement (statuts 2/3/4) devient {probable}
    (valeur hors clé mesurée = lecture Fable seule), sauf si TOUS ses caractères sont en statut 3 sous des valeurs
    où Fable (-large) et K3 (Opus, appris sur d'autres pièces, 3865) concordent à l'identique : sûr ;
  - une nouvelle valeur qui donne une lettre fausse (statut 1) sous un mot restitué en v1 contredit le clair d'époque :
    écartée, le mot reste [restitué].
Usage : integ_fable_0312.py <mesure9933_v3.py> <KEY.tsv> <KEY-large.tsv> <K3.tsv> <chiffre> <clair> <étiquette> [sansK3]
"""
import sys, importlib.util, collections, re
# (local numpy path line removed for the repository copy)
import numpy as np
spec = importlib.util.spec_from_file_location('m3', sys.argv[1]); m3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(m3)
key1, nulls = m3.load_key(sys.argv[2]); keyL, nullsL = m3.load_key(sys.argv[3])
k3 = {}
for l in open(sys.argv[4], encoding='utf-8'):
    if l.startswith('#') or not l.strip(): continue
    p = l.rstrip('\n').split('\t')
    if len(p) > 1 and p[1] != 'NUL':
        v = m3.nrm(p[1].split('|')[0])
        if v: k3[p[0]] = v
gs = m3.groups(sys.argv[5]); W = m3.clair_words(sys.argv[6]); lab = sys.argv[7]
T = m3.Text(W)

def charstat(key, nul):
    r = m3.measure(gs, key, nul, W, T)
    st = np.full(T.m, -9, dtype=np.int8); src = np.full(T.m, '', dtype=object)
    for sp, v, g in zip(r['spans'], r['vals'], r['kept']):
        if sp is None: continue
        a, b, s = sp
        if b > a:
            st[a:b] = s if v is not None else 0
            src[a:b] = g
    return r, st, src

def classify(st):
    out = []; p = 0
    for w in W:
        seg = st[p:p + len(w)]; p += len(w)
        if (seg == 3).all(): c = 'sur'
        elif np.isin(seg, (2, 3, 4)).all(): c = 'probable'
        elif not np.isin(seg, (1, -9)).any(): c = 'restitue'
        else: c = 'irresolu'
        out.append(c)
    return out

r1, st1, _ = charstat(key1, nulls)
c1 = classify(st1)
# clé v2
key2 = dict(keyL); origin = {g: ('base' if g in key1 else 'large') for g in keyL}
USE_K3 = len(sys.argv) < 9 or sys.argv[8] != 'sansK3'
for g, v in (k3.items() if USE_K3 else []):
    if g not in key2 and not m3.isnull(g, nulls):
        key2[g] = v; origin[g] = 'k3'
r2, st2, src2 = charstat(key2, nulls | nullsL)
c2raw = classify(st2)
final = []; p = 0; up = collections.Counter(); ecart_words = []; ex = collections.defaultdict(list)
newgroups_used = collections.Counter(); newgroups_bad = collections.Counter()
for sp, v, g in zip(r2['spans'], r2['vals'], r2['kept']):
    if sp is None or v is None or origin.get(g) == 'base': continue
    if sp[2] in (2, 3, 4): newgroups_used[origin[g]] += 1
    elif sp[2] == 1: newgroups_bad[origin[g]] += 1
for i, w in enumerate(W):
    a, b = p, p + len(w); p = b
    old = c1[i]; new = c2raw[i]
    if old in ('sur', 'probable'):
        final.append(old); continue
    if new in ('sur', 'probable'):
        gl = set(src2[a:b]) - {''}
        conc = all(origin.get(g) == 'large' and k3.get(g) == key2[g] for g in gl if origin.get(g) != 'base')
        if new == 'sur' and conc and any(origin.get(g) != 'base' for g in gl):
            final.append('sur'); up['->sur (Fable=K3)'] += 1
        else:
            final.append('probable'); up[f'{old}->{{probable}}'] += 1
            if len(ex['probable']) < 30: ex['probable'].append(w)
        continue
    if old == 'restitue' and (st2[a:b] == 1).any():
        ecart_words.append(w); eo = {origin.get(g) for g, s_ in zip(src2[a:b], st2[a:b]) if s_ == 1}; up['ecart ' + '+'.join(sorted(map(str, eo)))] += 1
    final.append(old)
cnt1 = collections.Counter(c1); cnt = collections.Counter(final); n = len(W)
print(f"## {lab}")
print(f"v1 (clé figée, reproduit) : mots {n} ; sûrs {cnt1['sur']} ; probables {cnt1['probable']} ; restitués {cnt1['restitue']} ; irrésolus {cnt1['irresolu']} ; S+P {(cnt1['sur']+cnt1['probable'])/n:.4f}")
print(f"clé v2 : {len(key2)} valeurs (base {sum(1 for g in key2 if origin[g]=='base')}, -large {sum(1 for g in key2 if origin[g]=='large')}, K3 {sum(1 for g in key2 if origin[g]=='k3')}) ; couverture {r2['couv']:.3f} (v1 {r1['couv']:.3f})")
print(f"occurrences des nouvelles valeurs : lues (statuts 2-4) {dict(newgroups_used)} ; fausses (statut 1) {dict(newgroups_bad)}")
print(f"v2 : sûrs {cnt['sur']} ; probables {cnt['probable']} ; restitués {cnt['restitue']} ; irrésolus {cnt['irresolu']} ; S+P {(cnt['sur']+cnt['probable'])/n:.4f} ; + restitués {(n-cnt['irresolu'])/n:.4f}")
print(f"passages : {dict(up)}")
print(f"mots restitués v1 où une nouvelle valeur contredit le clair d'époque (écartée, reste [restitué]) : {len(ecart_words)}")
print("ex. nouveaux {probable} : " + ' '.join(ex['probable']))
print("ex. écartés : " + ' '.join(ecart_words[:30]))
# détail par origine des groupes qui font passer un mot
det = collections.Counter(); p = 0
for i, w in enumerate(W):
    a, b = p, p + len(w); p = b
    if c1[i] in ('restitue', 'irresolu') and final[i] in ('sur', 'probable'):
        for g in set(src2[a:b]) - {''}:
            if origin.get(g) != 'base': det[origin[g]] += 1
print(f"groupes nouveaux sous les mots gagnés (par origine) : {dict(det)}")
# --- détail (ajout) : mots gagnés / écartés avec groupes et valeurs ; mots v1 sûrs/probables que l'alignement v2 dégraderait
print("### détail des mots passés à {probable} (mot du clair : groupe=valeur[origine,statut])")
p = 0
for i, w in enumerate(W):
    a, b = p, p + len(w); p = b
    gl = []
    for g in dict.fromkeys(x for x in src2[a:b] if x):
        ss = sorted(set(int(s_) for s_, x in zip(st2[a:b], src2[a:b]) if x == g))
        gl.append(f"{g}={key2.get(g)}[{origin.get(g)},{'/'.join(map(str, ss))}]")
    if c1[i] in ('restitue', 'irresolu') and final[i] in ('sur', 'probable'):
        print(f"  + {w} ({c1[i]}) : " + ' '.join(gl))
    elif c1[i] == 'restitue' and (st2[a:b] == 1).any() and any(origin.get(x) not in (None, 'base') for x, s_ in zip(src2[a:b], st2[a:b]) if s_ == 1):
        print(f"  x {w} : " + ' '.join(gl))
deg = sum(1 for i in range(len(W)) if c1[i] in ('sur', 'probable') and c2raw[i] not in ('sur', 'probable'))
print(f"mots sûrs/probables v1 que l'alignement v2 ne lirait plus : {deg} (classe v1 gardée : alignement mesuré)")
