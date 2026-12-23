# PREREG — B1 (Russy 1609), lead 7047, 22/12/2026, écrit AVANT d'ouvrir les vues 92 et 93
- Portion tenue à l'écart : toutes les rangées chiffrées des vues 92 et 93 de BnF fr. 15954 (lettre du 5/12/1609). Jamais transcrites ; l'agent n'a pas ouvert ces deux vues en grand. Réserve : deux ou trois codes de 92-93 ont été contrôlés à l'œil le 07/12 (AUTRES-LETTRES.md), sans entrer dans la table.
- Table gelée : TABLE.tsv (build.py sur dev.txt : vues 64, 88-91, 95 ; prior.txt = codes sûrs du 07/12).
- Transcription du chiffre par l'agent principal, gelée (SHA-256) avant toute lecture de la glose par lui en tant que texte. Réserve : la glose est entre les lignes de la même image, l'aveugle n'est donc pas complet. Glose lue par un second agent (sonnet) qui n'a ni table ni transcription.
- Un signe absent de la table est noté tel quel et compte comme erreur. Aucun changement de table ni de transcription après mesure.
- Mesure unique : measure.py, accord en caractères (1 - Levenshtein / longueur max, par passage, i=j=y, u=v, doubles réduites), 200 clés permutées, graine 20261222.
- Critère : >= 0,85 ET >= meilleur témoin + 0,30.
