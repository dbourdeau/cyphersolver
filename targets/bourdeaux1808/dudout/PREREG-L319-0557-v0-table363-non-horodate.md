# PREREG L319-0557 — NA 2.01.08 inv. 319 — lettre de réserve (Bourdeaux, Saint-Pétersbourg 1808) — rédigé le 05/12/2026

Statut : **brouillon à hacher et horodater (freetsa) par Brice AVANT le retour du passage API sur inv. 319.** Rien n'est mesuré.

## Contexte
Table validée de justesse sur L0198 (inv. 363) : TABLE-fusion-v3-fable.tsv, score 0,8571 (36/42 mots), RESULTAT-PREREG-R4.md.
Question ouverte : le code de légation de 1808 (inv. 319, St-Pétersbourg) est-il celui de 1799-1800 (inv. 363, Berlin) ?
Un passage Opus API (opus-319-0512/) reçoit les scans 0537-0556 d'inv. 319 (paires chiffre / copie au net) ; cette lettre-ci n'y est pas.

## Lettre de réserve (choisie AVANT tout envoi et toute lecture)
**L319-0557** = chiffre : scan 0557 page droite (en-tête de lettre puis lignes de groupes) et scan 0558 page gauche (suite) ;
copie au net attendue : scan 0558 page droite, suite éventuelle scan 0559 page gauche. Repérée sur vignettes 230 px illisibles ;
aucun groupe ni mot lu. Fichiers 1000 px : v0557 sha256 a9c9f8c955a3f0681dddc928f50d18e6d46ee3a3bd2e3ef6709b194e612c5a5c ;
v0558 fa4ae1555f8c27b1ce9382cedd333af606e9a003b593a807f10c1407377897b5 ; v0559 057983d0cb63a9d904d9e70c2b16a255d9165cd93402397cac620723b2985e2d.
Si la copie est introuvable, < 300 caractères ou ne correspond pas au chiffre : « non concluant », aucune substitution sans nouveau PREREG.
Transcription : chiffre en double passe aveugle (2 agents + arbitre C, notation de inv. 363 : nombre + marque suscrite), à partir
d'images **haute définition** de 0557-0559 (à télécharger avec l'accord de Brice ; les 1000 px ne suffisent pas pour les marques) ;
chiffre gelé (sha256) AVANT l'ouverture de la copie ; copie transcrite en 2 passes indépendantes ensuite, gelée avant la mesure.

## Règle de clé (fixée d'avance, avant le retour du passage API sur 319)
« TABLE-fusion-v3-fable.tsv gelée (sha256 1daded0d107f130c42815d0c0f2dcfc654c7d436d8823493c1700aaa35abb5ab, 509 codes),
intégralement conservée, + les codes classés HIGH (ou « sûr ») de la KEY-PROPOSAL du passage API sur inv. 319 ; MED, LOW et
hypothèses ignorés ; en cas de doublon, la valeur du passage 319 prévaut. »
- Fusion mécanique par une copie de scripts/fusion_v3_fable.py (sha256 1952fc50d99a65ae0214bfbb33262cbb686deb464006f46c842fd601574df3f1)
  ne changeant que les chemins ; sortie TABLE-fusion-319.tsv, hachée et gelée AVANT la transcription du chiffre de L319-0557.
- Si le passage 319 ne livre pas de clé exploitable (pas de colonne de confiance, HIGH vide) : la mesure porte sur
  TABLE-fusion-v3-fable.tsv seule.
- Pas de choix a posteriori ; aucune autre variante n'est mesurée.

## Métrique et seuils (inchangés depuis PREREG-R4)
`/usr/bin/python3 -I scripts/mesure_v3.py TABLE-fusion-319.tsv transcriptions/L319-0557-chiffre.txt clairs/L319-0557-clair.txt 1799 200`
(mesure_v3.py 7f2816ee8afdab5c3cb76d364668268b536cda278b470a4144e6e498b35c974e ; outil.py cc4659d918ea0cd550f76c44788a66519bfb30f5576feaf448a7f22dbaa8c984).
Score = LCS(mots décodés, mots du clair) / nb de mots décodés ; contrôles = 200 permutations des valeurs, graine 1799 ;
normalisation de flexion et assemblage d'affixes comme dans PREREG-L0127 ; clair = corps sans en-tête, adresse ni signature.
**Validé seulement si score ≥ 0,85 ET score − max(contrôles) ≥ 0,30, avec ≥ 40 mots décodés** ; sinon échec (ou « non
concluant » si < 40 mots décodés ou copie < 300 caractères). Une seule exécution, jamais assouplie ni refaite ; après la mesure,
L319-0557 est brûlée quel que soit le résultat.

## Interprétation fixée d'avance
- Validé : la table (363 + apport 319) lit le code de 1808 sur une lettre neuve.
- Échec avec score − max(contrôles) ≥ 0,30 : même famille de code, table insuffisante.
- Échec avec score − max(contrôles) < 0,30 : pas de preuve que le code soit le même (code changé ou table inadaptée).

## Déclaration
Rédigé avant le lancement du passage API sur inv. 319. Aucun fichier de 0557-0560 n'est dans le paquet opus-319-0512/.
