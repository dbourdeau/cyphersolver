# Écart 2, écrit le 2026-12-24 01:12 CET, avant le gel de la clé ; aucun score connu
Fait : l'agent principal a lu le clair d'apprentissage (minute 0166 D - 0169 G de L1_corps et L2_corps ; L1_A et L2_A lignes 1-172). Il n'a pas lu L1_A/L2_A au-delà de la ligne 172, ni L1_corps/L2_corps hors 0166 D - 0169 G.
Analyse : le corps chiffré (0179 D - 0180 D) répond à la minute 0167 D - 0169 G ; l'annexe A chiffrée semble répondre aux articles de L1_A. L'annexe tient 880 mots, et les lignes 1-172 en tiennent déjà environ 640 : il ne reste qu'environ 245 mots pour B, C et D (environ 740 groupes). Le clair de D peut donc manquer dans les vues 0160-0173.
Règle fixée maintenant :
1. La clé est tirée des seules paires d'apprentissage, puis gelée (SHA-256).
2. B, C et D sont déchiffrés avec la clé gelée. Ensuite seulement, les lignes 173 et suivantes de L1_A et L2_A sont ouvertes.
3. Si le clair de D s'y trouve : mesure sur D, comme au PROTOCOLE.
4. Sinon : pas de mesure sur D. La mesure porte alors, une fois, sur la portion chiffrée qui répond aux lignes 173 et suivantes (non vues), avec le même critère et les mêmes témoins. Le rapport le dira comme écart.
5. Si aucune portion chiffrée ne répond à ces lignes : aucune mesure, clé « proposed, not validated ».
