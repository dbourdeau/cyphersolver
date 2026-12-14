# PREREG A2-a117 — Aerssens → Villeroy, La Haye, 13 mars 1607 (BnF fr. 15952, f. 96v-97, vue Gallica 117) — rédigé le 07/12/2026

Statut : hacher et horodater (freetsa) AVANT l'exécution de la mesure. Rien n'est mesuré à la rédaction.

## Contexte
Chiffre A2 (Aerssens → Villeroy, mars 1607) : substitution homophonique de lettres (signes) + nomenclature de nombres (souvent surlignés).
Corpus : lettre du 9 mars (vues 112-114) et du 13 mars (vues 116-118), entièrement glosées par le déchiffreur d'époque (glose au-dessus).
Transcriptions aveugles séparées (sous-agents Opus) : chiffre seul (a2/chiffre/aNNN.tsv, révision v2 9/q, y/eta) et glose seule
(a2/glose/aNNN.tsv). Table reconstruite par alignement EM (tools/align_em.py, contrainte de position x) sur les vues 112, 113, 114, 116, 118
SEULEMENT ; la vue 117 n'a servi à rien dans la construction de cette table.

## Note de transparence
- Avant ce PREREG, une table construite sur les six vues (117 comprise) a été scorée en interne : score page 117 = 0,913 (in-sample),
  0,79-0,89 sur les autres pages. Le choix de 117 comme portion de mesure a donc été fait en connaissant cette valeur in-sample (biais
  possible, signalé). Deux rangées non glosées de 117 (r17, r24, quasi tout en clair) ont été vues décodées. Aucune autre lecture de 117
  avec la table n'a été regardée.
- La glose de 117 a été transcrite par un agent qui ne voyait pas la table ; elle contient des erreurs de transcription, qui comptent
  contre le score.

## Portion de mesure
Vue 117 entière : chiffre a2/chiffre/a117.tsv (sha256 3d40cd9da575ddb6a5e73db2789787d3db652e824dea08dfeaca737b087af11a),
glose a2/glose/a117.tsv (sha256 3a9d886e9e6f106687fdbcb24d23c32cb3509614e6ba696900f4596f101fd6a8). ≥ 300 caractères attendus (~720).

## Table mesurée (gelée)
a2/mesure/TABLE-A2-mesure.tsv — sha256 031d9187649436efe6ed3ee742c00c2b86241fe3b922cbb73e3ce3ff3c75d083 — 64 codes (valeur majoritaire,
≥ 2 attestations). Aucun ajout ni retouche après horodatage.

## Métrique et seuils
`python3 -I a2/mesure/mesure_a2.py a2/mesure/TABLE-A2-mesure.tsv a2/chiffre/a117.tsv a2/glose/a117.tsv`
(mesure_a2.py sha256 4b3388f50bf2fef0c380799f68688ab04b0ef3922ad48b4d5cfa789de519b2be ; règle de décodage et de normalisation dans l'en-tête).
Score = LCS(caractères décodés, caractères de la glose) / nb de caractères décodés ; contrôles = 200 permutations des valeurs, graine 1607.
**Validé seulement si score ≥ 0,85 ET score − max(contrôles) ≥ 0,30, avec ≥ 300 caractères décodés** ; sinon échec ; « non concluant »
si < 300 caractères décodés. Une seule exécution, jamais assouplie ni refaite ; la vue 117 est brûlée après la mesure.

## Interprétation fixée d'avance
- Validé : la table A2 (sans 117) relit une page neuve conformément à la glose d'époque → table publiable (classe sûre) et lecture des
  passages non glosés défendable.
- Échec avec écart ≥ 0,30 : bonne clé, table ou transcription encore trop imprécise.
- Échec avec écart < 0,30 : pas de preuve que la table lise ce chiffre.
