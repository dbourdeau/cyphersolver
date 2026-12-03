#!/usr/bin/env python3
"""lecture_fable_lot5.py — décompte de lecture (règle de Daniel) d'une pièce 9933 par la clé Fable lot 5 FIGÉE,
écrit et haché AVANT la mesure (PREREG-FABLE-LOT5.md). N'est exécuté que si le verdict est VALIDÉ ou PARTIEL.
Classe chaque mot du clair d'époque d'après l'alignement de mesure9933_v3.py (aucun autre réglage) :
  sûr       = tous ses caractères sous des groupes dont la valeur est identique au clair (statut 3) ;
  probable  = tous ses caractères sous des valeurs identiques ou voisines (statuts 2/4 : une lettre près, même radical) ;
  restitué  = sinon, aucun caractère sous une valeur fausse (statut 1) ni hors de tout groupe : le reste vient de
              groupes sans valeur dans la clé (lus par le clair d'époque seulement) ;
  irrésolu  = le reste (au moins un caractère sous une valeur fausse, ou absorbé par aucun groupe).
Usage : lecture_fable_lot5.py mesure9933_v3.py KEY.tsv chiffre.txt clair.txt
"""
import sys, importlib.util, collections
import numpy as np
spec = importlib.util.spec_from_file_location('m3', sys.argv[1]); m3 = importlib.util.module_from_spec(spec); spec.loader.exec_module(m3)
key, nulls = m3.load_key(sys.argv[2]); gs = m3.groups(sys.argv[3]); W = m3.clair_words(sys.argv[4])
r = m3.measure(gs, key, nulls, W)
T = m3.Text(W); st = np.full(T.m, -9, dtype=np.int8)   # -9 = caractère sous aucun groupe
for sp, v in zip(r['spans'], r['vals']):
    if sp is None: continue
    a, b, s = sp
    if b > a: st[a:b] = s if v is not None else 0       # 0 = groupe sans valeur
cnt = collections.Counter(); p = 0; ex = collections.defaultdict(list)
for w in W:
    seg = st[p:p + len(w)]; p += len(w)
    if (seg == 3).all(): c = 'sur'
    elif np.isin(seg, (2, 3, 4)).all(): c = 'probable'
    elif not np.isin(seg, (1, -9)).any(): c = 'restitue'
    else: c = 'irresolu'
    cnt[c] += 1
    if len(ex[c]) < 25: ex[c].append(w)
n = len(W)
print(f"mots {n} ; sûrs {cnt['sur']} ; probables {cnt['probable']} ; restitués {cnt['restitue']} ; irrésolus {cnt['irresolu']}")
print(f"sûrs+probables = {(cnt['sur'] + cnt['probable']) / n:.4f} (règle de Daniel : ≥ 0,95) ; + restitués = {(n - cnt['irresolu']) / n:.4f}")
for c in ('probable', 'restitue', 'irresolu'): print(f"ex. {c} : " + ' '.join(ex[c]))
