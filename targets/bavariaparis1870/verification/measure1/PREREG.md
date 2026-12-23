# Protocole — Paris 1534, vues 298 et 306 (juillet 1870). Écrit AVANT tout calcul sur ces textes.
Connaissance préalable : les cinq vues ont été regardées. En comparant à la main les gloses de 288 gauche, 321 et 287, une même table de 90 codes (10-99) est apparue, décalée d'une constante modulo 90 (321 = base - 30 ; 287 = base - 22 ; « französ » de 287 = base - 46). Aucun décalage n'a été essayé sur 298, 306 ni 288 droite.
- Clé : cle-base.tsv (42 codes sur 90), gelée. Transcriptions : chiffres.txt, gelées ; 298 et 306 lues par deux lecteurs.
- Hypothèse : chaque télégramme = même table, un seul décalage k inconnu (90 essais), découpage par deux depuis le début.
- Score : somme des log2 du modèle 4-lettres allemand (Gutenberg 5323 + 34811) sur le modèle 1-lettre, dans les suites de codes connus ; code inconnu = coupure, valeur 0.
- Témoins : 2000 clés à valeurs permutées (graine 1534), chacune avec le meilleur de ses 90 décalages.
- Contrôle positif : 288 droite (clair allemand sur la feuille).
- Décision, pièce par pièce : décalage retenu si score observé > tous les 2000 témoins. Sinon : non retenu, arrêt pour cette pièce.
- Un seul passage. Toute extension de clé faite ensuite est dite NON mesurée et tirée d'abord de 288 droite, puis du sens.
- Clés de Vienne et de Londres (codes à 4 chiffres, 1009-3792 et 2031-4789) : pas de mesure si les groupes de 4 sortent de ces plages.
- Gel local, sans horodatage extérieur.
