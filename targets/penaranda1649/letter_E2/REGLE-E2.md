# PREREG E2 : lettre E (PARES 3939339, vues 64-69), relecture et valeurs glosées

Écrit le 23/12/2026 (heure UTC dans HASHES.txt), agent Opus 5.6, fil 🔓. Haché localement, pas d'horodatage tiers.

## Ce que je savais déjà (déclaré)
- La lecture publiée de E (76,0 % sûrs) et ses hypothèses de signes ; la table K2c gelée ; la lettre glosée du 5/04/1650 (transcription et clair publiés, déjà utilisée pour la mesure K2c : elle ne peut plus servir que d'apprentissage).
- Vus avant cette règle : la vue 02 du 5/04/1650 et la vue 64 de E en entier ; le relevé des signes hors clé du 5/04 (7, 11, dal, fol) et leur contexte ; les planches-contact des lettres du 16/04, 30/04 et 8/05/1650 (vignettes : début du clair du 8/05 lisible, chiffre non aligné ni décodé).
- Idée venue de E et non encore testée : `&` serait `f` (= o) et le signe isolé `5` serait x.

## Étapes
1. Transcriptions aveugles par la forme (sous-agents opus, CONSIGNE-LECTEUR.md, sans clé ni clair) : E entière, 5/04/1650 (vues 02-07), 8/05/1650 (vues 31-32). Clair d'époque du 8/05 (vues 33-34) transcrit par un autre sous-agent sans voir le chiffre.
2. Valeurs K2d : tirées SEULEMENT du 5/04/1650 aligné sur son clair. Table K2d gelée et hachée avant d'ouvrir les transcriptions du 8/05.
3. Mesure unique sur le 8/05/1650 (portion tenue à l'écart : toutes les lignes chiffrées, du premier au dernier jeton) avec tools/k2c.py inchangé (S = LCS / longueur du clair).
   - T1 : S(K2c+K2d) >= 0,85 ET >= meilleur de 200 témoins permutés + 0,30 (graine 20261223 ; deux autres graines, 1 et 2, données en contrôle). S(K2c seule) donné pour isoler l'apport de K2d.
   - T2 (par signe) : pour chaque signe nouveau, S avec sa valeur contre S avec chacune des autres valeurs distinctes de la clé. Rang 1 strict = appuyé.
4. Une valeur est « attestée » si (a) elle est au rang 1 strict sur au moins une lettre glosée, (b) avec au moins 2 occurrences dans 2 mots différents dont le clair d'époque est lu, (c) sans qu'une autre valeur explique plus d'occurrences. Sinon elle reste une hypothèse, et tout mot qui en dépend reste [restitué].
5. Transcription de E : jetons identiques entre la transcription publiée et la seconde lecture aveugle = acquis. En cas de désaccord, je tranche en rouvrant l'image, sur la forme ; si la forme ne tranche pas, le jeton est douteux et le mot au mieux {probable}.

## Règle de compte (mots)
- SÛR : tous les jetons acquis ou tranchés par la forme, toutes les valeurs dans K2c gelée ou attestées (4), et le mot sort tel quel (variantes d'orthographe d'époque admises), dans une suite qui se construit.
- {PROBABLE} : un jeton douteux, ou une syllabe à corriger, ou ambiguïté de clé (g = y/z, 551 = qua/qui, x final, etc.). Un mot qui dépend d'une ambiguïté DÉJÀ déclarée par K2c et que le clair du 5/04 atteste des deux façons compte sûr seulement si une seule des valeurs donne un mot.
- [RESTITUÉ] : valeur non attestée. ‹IRRÉSOLU› : le reste.
- Le compte est fait par script sur le texte marqué. Seuls les sûrs comptent. Dénominateur : tous les mots.
- « Lu » exigerait 95 % de sûrs et une seconde lecture aveugle ; sinon le statut reste « lu en partie ».
- Le résultat est rendu quel qu'il soit. Pas de seconde mesure sur le 8/05.
