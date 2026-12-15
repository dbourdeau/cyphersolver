# PREREG système A (Lasocki → Wessel) — 08/12/2026
Table v1 = table_v1.json, construite SEULEMENT sur s067 lignes 1-12 (« la Porte n'a rien répondu… » à « a la cour de Vienne »).
Contrôle = s067 lignes 13-19 (« la fran en voit ici un bâtiment chargé de poudre… » à « et ce »), 55 paires (nombre, valeur du clair) fixées dans control_pairs.txt.
Mesure unique : couverture = part des paires dont le nombre est dans la table ; accord = part des paires couvertes dont la valeur de la table = valeur du clair.
Critère de passage : couverture >= 60 % ET accord >= 85 %. Témoins : 2000 permutations des valeurs de la table (clés fixes) ; l'accord attendu doit rester < 15 %.
Limite avouée : les lignes de contrôle ont été regardées (non alignées) avant le gel ; l'alignement a été posé après.
