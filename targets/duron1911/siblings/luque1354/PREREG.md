# PREREG-2512 — balayage de clés numériques sur CMXV.14.1354.1 (Luque) et CMXV.18.1770.1-4 (Canobbio)
25/12/2026, agent Claude Opus 5.6. Gelé avant tout calcul par script. Rien n'est validé par ce protocole si le critère manque.

## Déjà vu (biais déclaré)
- Clave No. 0 sur 1354.1 (C06 ; Beling, plan du 25/11) : échec. Cinq valeurs de guerra1911 vues à la lecture de la clé
  (149 114 150 13 127 = co el no u di : pas de mot).
- Essai à la main AVANT ce gel, sans table : 149=o 114=pu 150=e 13=s 127=ta 49=l 44=da 88=do 7=s 37=a 134=ta 42=ca 5=r 78=no
  (« opuesta », « soldados », « atacarnos »). Hypothèse HM. Elle ne sert ni à choisir une clé ni au score du balayage ;
  l'accord de chaque clé avec HM est rapporté à part.

## Clés
Tout fichier targets/**/*key*.tsv|txt|csv, *clave*.tsv, keys/*.tsv d'origin/main (liste keyfiles.txt) et les fichiers de clé des
PR ouvertes mexicaines numériques, plus les fiches 1557.1 (Clave No. 0 complète, grilles A1, A2, REY en RC et CR, alphabets 21 I/II).
Lecture générique : 1re colonne = entier 1-999, 2e colonne = valeur alphabétique (1-14 lettres). Au moins 15 entrées.
Les clés non espagnoles restent dans la liste : elles servent de témoins naturels.

## Mesure
Couverture C = part des groupes ayant une valeur. S = log-probabilité moyenne par lettre (modèle de caractères d'ordre 5, espagnol
de télégrammes militaires mexicains du dépôt, sans les textes 1354/1770) des suites décodées, mots clairs voisins en contexte ;
groupe sans valeur = lettre inconnue, pénalité fixe (score du pire centile).
Témoins : 1000 permutations des valeurs entre les numéros de la même clé.
Retenue : C >= 0,70 ET S > tous les 1000 témoins ET S > 2e meilleure clé. Sinon « no key ».
Témoin positif : la même procédure sur guerra1911 t4 et saltillo1912 doit retrouver leur propre clé en tête.
1770 : 10 paires seulement ; déclaré d'avance qu'aucune validation n'est possible ; essais rapportés, sans lecture revendiquée.
Statut : « read » seulement à >= 95 % de mots chiffrés sûrs ; sinon « read in part » ou « decoded, not read ».
ADDENDUM 1 (25/12/2026, après SWEEP.txt, avant tout calcul sur ces clés) : mêmes mesure, témoins et critère que PREREG-2512
(SHA dans PREREG-2512.sha256), sur toutes les clés x-claves/claves/*.json de Zenodo 10.5281/zenodo.25595075 (CC BY 4.0).
ADDENDUM 2 : famille « formulaire renuméroté » (5 listes connues ; largeur 1-20, 2 sens, tous décalages) sur 1354.1 ; 30 listes mélangées par clé ; retenue si le meilleur dépasse les 30 témoins ET donne une phrase dans le cadre clair. Script run2.py.
# Crib test, frozen before the run (25/12/2026)
Hypothesis found by hand from the context (AHSEDENA XI/481.5/63 part 2, PDF p. 331, Luque's own siege diary: enemy camp in line with the
"Oficinas Americanas" at Presidio, so that his fire would have gone "precisamente sobre las Oficinas Federales"):
runs "13 149 49 44 88 7" and "37 83 117 42 88 7" after the clear words "fuego sobre" = o-fi-ci.. "oficinas" "americanas".
It is post hoc; this test measures only how special the fit is.
Test A. Every pair of consecutive words in the siege diary (OCR of PDF pp. 329-342): can the pair be cut into 6 + 6 units (inventory: single
letters, ch ll rr, CV and CCV syllables, en an in on un al el es ar er or as os con cion ente que) so that units 5 and 6 of both words are equal,
unit 6 = s, and all distinct groups have distinct cuts positions as in the cipher (the ten different groups may share values: homophones allowed)?
Report the share of pairs that pass.
Test B. Joint search: with "americanas" or any second word, count the vocabulary words W1 W2 (frequency >= 3) that pass, and for each the number of
completions of run "37 134 42 5 78 7" (after "y para") and of "149 114 150 13 127", "1 128 99 77 150 118" (after "no halla") that agree on shared groups.
No reading is validated by this test: the telegram has 44 groups and 30 different numbers.
ADDENDUM (after CRIB.txt, before the control run). Control of the cross-check: 5000 random pairs W1 W2 drawn from the vocabulary words that fit runs 1
and 2 together (same rule); for each, does the run after "y para" admit at least one infinitive + los/las/nos/les? Also: same with W2 = americanas/os.
