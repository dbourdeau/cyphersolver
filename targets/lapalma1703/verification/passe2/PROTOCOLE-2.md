# Protocole de la seconde passe, lapalma1703 (25/12/2026), écrit et haché avant toute nouvelle copie
Ceci est une SECONDE PASSE. La première mesure (0,808 ; meilleur témoin 0,344 ; seuil 0,85 manqué) reste le résultat de la première passe et n'est ni effacée ni remplacée.
Ce qui change : images de 5 000 px par double page (au lieu de 1 100) pour NA 1.05.01.02 inv. 484 v.226-231 ; copies refaites entièrement.
Ce qui n'est pas neuf : la lettre B (23/04) a déjà servi à la première mesure, et l'agent principal connaît la clé et tous les clairs. B n'est donc plus une pièce tenue à l'écart pour lui ; elle l'est pour les copistes. L'agent principal ne touche à aucune copie du chiffre avant la mesure.
1. Copie : deux copistes neufs (sous-agents Claude Opus), sans clé, sans clair, sans se voir ni voir les copies de la première passe. Ils reçoivent CONSIGNE-COPIE.md, les bandes `bandes4/` (ligne chiffrée seule, interligne et notes de marge coupés ou blanchis ; il peut rester des bouts de lettres du clair en bord de bande) et `planche_signes.png` (signes isolés de la lettre A, code de forme, aucune valeur). La planche est faite par l'agent principal, qui connaît la clé.
2. Désaccords : un troisième sous-agent, sans clé ni clair, tranche d'après les mêmes bandes en voyant les deux propositions. Sa copie est la copie de mesure. L'accord brut entre les deux copies est rapporté.
3. Clé : programme `cle.py` de la première passe, inchangé, sur A seul avec `clair_A_principal.tsv` ; valeur majoritaire par signe. Pas de retouche à la main.
4. Gel SHA-256 des trois copies, puis une seule mesure sur B1.01-B2.10 contre la copie de Zélande (1284 v.6-7). Même normalisation, même référence, 2 000 clés à valeurs permutées, même graine. Seule précision : la formule ôtée reconnaît aussi « gqs » et « %3d » / « %3de », variantes d'une même abréviation.
   Critère inchangé : accord >= 0,85 ET >= meilleur témoin + 0,30.
5. Rapportés sans critère : la même mesure sur chaque copie seule (200 témoins) ; la clé de A sur C (08/03) contre son interligne (200 témoins).
6. Ensuite seulement : contrôle des valeurs signe par signe (c = w ou t en premier), table finale sur les trois lettres. Les corrections faites après la mesure sont dites telles et ne changent pas le chiffre.
Gel haché en local seulement ; rien n'est déposé hors de la machine avant la mesure.
