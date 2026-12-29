# Critère, écrit AVANT la mesure (29/12/2026)
Tables : frozen/v195-taiwan-table-xinmi.tsv (心密, 244 groupes distincts) et v195-taiwan-table-changmi.tsv (昌密), de 🔎, une passe, non relues ; seuls les groupes nets (4 chiffres sans « ? ») comptent. Cibles : frozen/cibles.txt (0478-077 通密 41 groupes, 0478-078 巡密 86, 真密 20, lectures retenues par 🔎 le 29/12).
Mesure : couverture = part des groupes de la cible présents dans la table. Témoins : 200 tables aléatoires de même taille (groupes tirés au hasard parmi 0000-9999, graine 20261229), même mesure. Réussite : couverture ≥ 0,85 ET ≥ meilleur témoin + 0,30 ET phrase plausible lue en chinois. Rien n'est changé après la mesure.
Écart à dire : 🔎 a signalé avant ce critère 3 groupes communs 心密/0478-077 (3167, 3827, 7420) ; la mesure ne peut donc pas être une surprise.

## Correction du script (même jour, avant tout commentaire des résultats)
Le premier passage de mesure.py recalculait l'échantillon de chaque témoin à chaque groupe et comparait des entiers à des chaînes : les témoins valaient 0 à tort. Corrigé (un échantillon par témoin, groupes en chaînes à 4 chiffres). Le critère n'est pas modifié ; la couverture des tables ne change pas. Nouveau SHA-256 de mesure.py ci-dessous.
