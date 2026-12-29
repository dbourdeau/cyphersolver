# Critère (écrit avant d'ouvrir les p.10-14) — AHSEDENA XI/481.5/75
- Date : 2026-12-28. Rien des p.10-14 ni p.21-27 n'a été ouvert. La table de la PR #4703 (exp. 481.5/317, même « Clave 43 ») existe ; elle n'a pas été ouverte. Seul le corps de la PR a été lu.
- Clé gelée : key.tsv, SHA-256 5a06ad14e9db7692119aae9acb280897be79a4e9946430db6018936fdc3ceb71, faite UNIQUEMENT de la glose d'époque des p.5-7 (lecture non aveugle) : 44 codes lus dans la glose (majorité si désaccord), 8 codes complétés par la règle des paires de dizaines (0/5, 1/2, 3/7, 4/8, 6/9), observée sur 17 paires concordantes contre 1 discordante (37/77).
- MESURE PRINCIPALE : clé entière (44+8), une fois, sur la transcription des p.10-14 ; mesure = part des nombres couverts par la meilleure découpe en mots du lexique. Une copie répétée du même texte n'est comptée qu'une fois (la plus complète).
- Lexique : lang/lexicons/es.json.gz du dépôt cyphersolver (origin/main 18de344c), mots de 4 lettres et plus de fréquence >= 5, j ramené à i, plus la liste courte et la liste de noms propres écrites dans measure.py.
- Témoins : 200 permutations des valeurs de la clé (graine 481575).
- SEUIL : couverture >= 0,85 ET >= meilleur témoin + 0,30.
- Mesures secondaires déclarées : (a) sans noms propres (liste ôtée du lexique) ; (b) codes de la glose seuls ; (c) table de 481.5/317 (PR #4703) telle quelle ; (d) Campeche p.21-23, clé principale. Aucune ne remplace la principale.
- Règle des 95 % : « lu » seulement si clé validée ET >= 95 % des mots lus par le sens.
- measure.py SHA-256 df074d8780e01a230f0f75021e744874f926369218059222d2ae7256f94d4492
