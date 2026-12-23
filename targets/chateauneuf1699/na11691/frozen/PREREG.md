# PREREG : Châteauneuf → Louis XIV, 1693, copie interceptée (NA 1.01.02 inv. 11691, scan 0247)

Écrit et haché avant l'ouverture des fichiers lecteur-A.txt et lecteur-B.txt par l'auteur du test, et avant tout calcul.
Contamination déclarée : l'auteur a vu l'image 0247 en réduction et connaît les deux clés ; un sondage antérieur (texte HTR)
avait mesuré la couverture de K91 sur 0247. Les lecteurs n'ont reçu ni clé ni HTR. Page retenue : la plus dense en chiffres.

- Transcription : consensus des deux lecteurs. Alignement par ligne ; un groupe est gardé si A = B (le « ? » est ignoré), sinon il
  devient un trou. Un « | » coupe la suite. Les suites continuent d'une ligne à l'autre.
- K91 : _shared/cyphersolver/targets/chateauneuf1691/key.tsv, statuts KEY_v1 et KEY_v2 seulement, valeurs non vides.
- K99 : cle-1699.tsv, tirée de targets/chateauneuf1699/alignment.tsv et NOTES.md (R = valeur obtenue par reste dans un mot glosé).
- Score S : sur chaque paire de groupes adjacents tous deux connus de la clé, log P(1re lettre du groupe droit | 2 dernières lettres du
  gauche) - log P(1re lettre) ; moyenne des paires. Trigrammes lissés, français ~1700 sans espaces, v→u, j→i (corpus Rákóczi local).
- Témoins : 9 999 permutations des valeurs entre les codes de la même clé, graine 1693. p = (1 + nb S_témoin >= S)/(10 000).
- SUCCÈS d'une clé : p <= 0,005 (0,01 corrigé pour deux clés) ET au moins 40 paires. Sinon échec, ou non concluant si < 40 paires.
- Contrôle positif (doit passer, sinon mesure sans valeur) : K91 sur sa propre transcription (targets/chateauneuf1691).
- Puissance : 50 tirages de K91 réduite à autant de codes que K99, sur sa propre transcription ; part de p <= 0,005 (999 permutations).
- Descriptif seulement : couverture ; un succès dit « même code ou code apparenté », pas « lu ».
- Une seule mesure. Pas de révision des clés ni de la transcription après.
