# Écarts au protocole
- 24/12/2026 00:04 +0100 : essai.py (haché) plante aux modes « alphabets » et « ecart » (lecture d'arguments). essai-v2.py ne change que la ligne 59. Écrit après avoir vu les résultats n123 de A (M0, M1, M2) et de B M0, avant tout résultat d'alphabet et avant n124.
- Le protocole dit 2000 permutations pour les alphabets ; le script haché en fait plus (3 / seuil), pour pouvoir atteindre le seuil corrigé.
- 24/12/2026 00:09 +0100 : le mode « travail » s'est arrêté à l'alphabet LJS 456 (la valeur لا n'est pas une lettre du modèle) avant d'enregistrer les clés. suite.py recalcule les clés avec le même recuit déterministe, exige l'égalité avec le texte et le score journalisés dans sortie-n123.txt, et teste les alphabets fixés sans la valeur لا. Écrit avant la mesure n124.
