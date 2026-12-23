# Avenant 1 (ecrit avant tout calcul sur le vrai chiffre ; seuls les faux chiffres ont ete vus)
- `solve.c` : puissance nulle (0 a 30 % de lettres justes sur 6 faux chiffres), car le score favorisait l'entassement des homophones. `solve2.c` ajoute la vraisemblance du choix des homophones (Dirichlet uniforme).
- Puissance de `solve2` (graine 1, 10 x 6 x 1 500 000) : 6 sur 10 faux chiffres a 85-99 % ; 4 echecs (11 a 34 %). Reussites entre -701,7 et -738,0 ; echecs entre -740,3 et -752,2.
- Ajustement reel : graines 1, 2, 3, meilleur score garde. Temoins : 20 melanges, graine 1. Test a l'ecart inchange (mode `key`, sans le terme d'homophones, 200 permutations, graine 1).
