# PREREG-253 — NA 2.01.08 inv. 253 (Bourdeaux, Berlin, 1797) : même code que la table de Berlin 1799-1800 ? (07/12/2026, fil 🔓 Fable)

Question de TAMIS-Fable, une seule mesure, comme PREREG-254b. Écrit avant toute transcription.

## Pièce
Lettre N° 13, Berlyn, 25 février 1797 (« Burgers Representanten »). Chiffre : v0043 droite (sous l'en-tête), puis les
pages chiffrées du même original dans v0044 s'il y en a, puis v0045 gauche jusqu'au début du passage en clair.
Clair : copie du commis « Missive van den Secret. Bourdeaux, N° 13, Berlyn 25 February 1797 », à partir de v0045
droite, jusqu'à « (get.) Bourdeaux » exclu (pages suivantes comprises).
Exposition déclarée : j'ai vu v0043 et v0045 à 1000 px (groupes illisibles à cette taille pour l'essentiel ; début de
la copie lisible : « De jongste voordeelen der Fransche troupes in Italien … »). Rien n'a été décodé.

## Méthode
Chiffre : un agent, à l'aveugle, CONSIGNE-PASSE-BERLIN, sans table ni clair. Clair : un autre agent, CONSIGNE-CLAIR-BERLIN.
Les deux fichiers sont gelés (sha + RFC 3161) avant la mesure. Table : TABLE-BERLIN-H.tsv d'Opus (sha c6d91053…71d8),
script mesure_berlin.py (sha 7b1943e1…cb48), copies inchangées.
  /usr/bin/python3 -I validation/mesure_berlin.py validation/TABLE-BERLIN-H.tsv transcriptions/L253-N13-chiffre.txt clairs/L253-N13-clair.txt 1797 200

## Critères (fixés ici)
MÊME CODE : score ≥ 0,85 ET écart au meilleur des 200 témoins ≥ +0,30 ET ≥ 40 mots décodés.
CODE DIFFÉRENT (ou appariement faux, ou transcription inutilisable) : écart < +0,10.
Sinon INDÉTERMINÉ ; < 40 mots décodés = INDÉTERMINÉ. Une seule exécution, rien n'est retouché après.
Rappel utile à la lecture du résultat (connu avant) : sur les lettres de 1797-1798 de l'inv. 254 transcrites à une passe,
la même table donne 0,79 à 0,89 avec des écarts > +0,5 ; un score entre 0,70 et 0,85 avec écart ≥ +0,30 sera donc
rapporté « INDÉTERMINÉ selon la barre, même code très probable », sans changer le verdict formel.
