# PREREG-347b — Amendement A1 (avant mesure) — 09/12/2026

Fait APRÈS le gel de PREREG-347b (08:59:15 GMT) et AVANT toute mesure. Table v2, règle de comparaison et chiffre N° 29 inchangés.

## Fait nouveau
Le sous-agent juge a transcrit la copie en clair du N° 29 (`clair/CLAIR-N29.txt`, v0043 page droite, 26 lignes) mais elle est INCOMPLÈTE : la page s'arrête en milieu de phrase, sans réclame, et la suite n'est sur aucune des 38 vues HD (verso blanc en v0045 g ; v0044 non récoltée). Le chiffre transcrit (427 groupes) couvre donc un texte plus long que le juge : les plages de la fin du chiffre seraient comptées fausses faute de juge, quelle que soit la table.
La session principale n'a pas lu le clair : seuls le rapport du sous-agent (localisation, 26 lignes, ~934 lettres, derniers mots de la page) et le nombre de lettres normalisées (863, calculé par le script) sont connus.

## Amendement (mécanique, sans table ni alignement)
- Le chiffre est tronqué à ses k premiers groupes après la règle de cadre : k = ⌊0,9 × L₂₉ / r⌋, r = lettres normalisées du clair N° 30 / groupes du N° 30 après cadre (527/167 = 3,156) ; L₂₉ = 863 → k = 246. Marge de 10 % pour ne pas dépasser la fin du juge.
- `validation/tronque_n29.py chiffre/CHIFFRE-N29.txt clair/CLAIR-N29.txt clair/CLAIR-N30.txt chiffre/CHIFFRE-N30.txt > validation/CHIFFRE-N29-tronque.txt`
- Mesure unique : `/usr/bin/python3 -I validation/mesure_plages_v2.py validation/TABLE-V2-1803-mesure.tsv validation/CHIFFRE-N29-tronque.txt clair/CLAIR-N29.txt 29 > validation/RESULTAT-347b.txt`
  (le fichier tronqué commence après le <begin> déjà retiré ; la règle de cadre ne retire rien de plus sauf si un contrôle apparaît dans ses 10 premiers/derniers groupes, ce qui est accepté tel quel.)
- Barre inchangée : PASS si S ≥ 0,85 ET S ≥ max(témoins) + 0,30 ; NON CONCLUANT si moins de 8 plages ; sinon ÉCHEC.
