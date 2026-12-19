# PROTOCOLE-EXTENSION — application de la Clave No. 1 validée à des nombres jamais essayés (18/12/2026)
Écrit et haché AVANT tout décodage nouveau. Statut au moment de l'écriture : l'inventaire (scripts/inventaire_nombres.py) trouve 0 nombre jamais essayé dans les transcriptions locales ; ce protocole s'applique donc à toute pièce numérique FUTURE, transcrite puis gelée avant décodage. Il n'autorise aucune mesure rétroactive sur Of. 13 / No. 358 (déjà décodés le 16/12, vus avant mesure).

1. Périmètre : seulement des nombres d'une pièce dont la transcription (sha256) est gelée AVANT le décodage et jamais décodée. Pièces déjà décodées exclues (No. 143, Pasto No. 17, No. 359, Of. 13, No. 358).
2. Acceptation d'un groupe : il est décodé si et seulement si le nombre figure dans key_minguerra_clave1.tsv (valeur de la clé existante telle quelle). Jamais de valeur déduite du sens, jamais de correction de clé.
3. Hors clé (nombre absent ou case 166/178, ou illisible) : listé avec sa position, non décodé, non deviné ; il ne compte pas comme couvert.
4. Mesure unique : accord de caractères du texte décodé (portion nouvelle ENTIÈRE, sans choix après décodage) contre ≥ 2 000 clés permutées de même structure (valeurs-lettres des nombres < 100 permutées, graine fixée 20261218), score = modèle de lettres lm-es1900 (4-grammes Witten-Bell) comme scripts/cles_melangees.py. Seuil : observé ≥ meilleur témoin + 0,30 (en accord de caractères contre un clair de référence si un clair existe ; sinon log-vraisemblance moyenne, écart de 0,30 nat). Accord sur les mots lisibles rapporté, non décisif.
5. Statut : « decoded, not read ». « read » seulement avec lecture prouvée : ce protocole + mesure unique + feuille de relecture aveugle par un second lecteur si le texte est court.
6. Cas « 01 = 91 » et autres lectures proposées à Daniel : signalés, non décidés ici.
7. Écarts au protocole dits tels quels dans le résultat.
