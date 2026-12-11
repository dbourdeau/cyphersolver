# PREREG-BENAKI-4 — test de la clé v3 sur la pièce 1/30 (07/12/2026, demandé par Brice : « Oui, teste 1/30 »)

Écrit avant toute ouverture des images de 1/30 dans ce second cycle.

## Ce que l'on sait déjà de 1/30 (exposition déclarée)
- Au premier jour du dossier, le recto de 1/30 a été transcrit (inventaire v1) et décodé avec la clé v1 : « ne se lit pas » ; main différente, signes propres notés S26–S28.
  Ce décodage v1 a été vu par l'opérateur. Les fichiers `transcriptions/2338_1.30-1*.txt` et `lecture/` existent : personne ne les ouvre d'ici la mesure.
- 1/30 n'a servi à bâtir ni la clé v2 ni la clé v3 (l'agent v3 ne l'a pas ouverte).
- Le musée donne auteur, destinataire, date et nature de la pièce.
Donc : pièce neuve pour la clé v3, pour le transcripteur et pour le lecteur ; pas vierge pour l'opérateur. La question « même système ? » est ouverte.

## Procédure (clé v3 et inventaire v3 gelés le 07/12 à 22:24:12 GMT, inchangés)
1. Transcription aveugle du recto et du verso de 1/30 par un agent neuf (INVENTAIRE-V3.md + ref/ + images seulement). Une forme absente de l'inventaire est notée « ?? » et décrite. Gel.
2. Décodage mécanique `v3/dec_v3.py` (les lignes du verso reçoivent une étiquette en « L » : L51, L52…, le décodeur ne lisant que ces étiquettes). Gel.
3. Lecteur neuf (chaîne seule, mêmes consignes que lecteur3). Gel.
4. `validation/score_benaki.py`, une exécution ; si le lecteur recopie des « [?] » dans ses segments, ils sont retirés avant le compte (correction de forme connue).

## Critères (fixés ici)
- Préalable « même système » : si plus de 15 % des signes transcrits sont « ?? » (formes hors inventaire), le test conclut « autre système ou autre répertoire de signes : la clé v3 ne s'applique pas à 1/30 », sans score.
- score = signes des mots LUS / signes décodables. ≥ 0,95 : lecture au sens des 95 % ; 0,80–0,95 : clé v3 VALIDÉE comme clé sur pièce neuve, lecture partielle ; 0,50–0,80 : même système probable, clé non validée, lecture partielle exploitable ; < 0,50 : la clé v3 n'ouvre pas 1/30.
- Moins de 150 signes décodables : résultat indicatif seulement.
Une seule mesure. Rien n'est retouché après gel.
