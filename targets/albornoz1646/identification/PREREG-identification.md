# PREREG — identification de la famille de clé, AHN ESTADO,1153 (Albornoz → Castel-Rodrigo, Rome 1646)
Écrit le 03/12/2026 avant tout calcul (agent Opus). Haché SHA-256 + horodatage RFC 3161 (freetsa.org).

## Question
Les blocs chiffrés glosés des vues 125 et 133–134 sont-ils dans le chiffre K2 (ambassade Albornoz 1648–49, hypothèse du coordinateur)
ou dans la famille K1/K3 (chiffre royal 1644–45) ?

## Données (gelées, SHA dans working/SHA256-transcr.txt)
- chiffré : working/transcr_v125.txt, working/transcr_v133_134.txt (transcription v1 ; la glose a été vue en même temps — écart déclaré : la transcription n'est pas aveugle) ;
- clair de référence : gloses marginales d'époque working/gloss_v125.txt, working/gloss_v133.txt.

## Clés testées (toutes gelées AVANT le 03/12, jamais vues sur ces images)
- K1 : targets/albornoz1648/key_K1.tsv (dépôt cyphersolver, commit 65086e9b, 28/10/2026)
- K2 : targets/albornoz1648/key_K2.tsv (même dépôt)
- K3 : philippe4-rome-1643/working/K3.tsv (SHA f64e1bd4…, 28/10/2026)

## Mesure (une seule)
Décodage mécanique jeton → valeur (correspondance exacte, sinon jeton sans marque, sinon rien) ; normalisation
minuscules, sans accents, lettres seules, v→u, b→u, j→i, y→i, ç→z. Score = LCS(décodé, glose) / longueur glose.
200 clés témoins par clé (valeurs permutées entre jetons de la clé, graines 0–199).
## Critère (fixé ici)
« Famille identifiée » pour une clé si score ≥ p99 des témoins ET ≥ max des témoins + 0,10.
Le seuil maison 0,85 / +0,30 est celui de la VALIDATION d'une clé complète ; il n'est pas l'objet ici
(les clés de 1644–45 ne contiennent pas les séries décalées de 1645–46) : il est rapporté, non décisif.
Aucune clé 1646 n'est validée par ce test ; la lecture de la vue 075 (sans glose) restera NON VALIDÉE.
