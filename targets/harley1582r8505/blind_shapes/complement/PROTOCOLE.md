# Protocole du complément : lecture aveugle, harley1582r8505, ff. 264r-264v

Écrit et haché le 24/12/2026, avant toute réponse à ce complément. **Décidé après le résultat du premier test**, à la suite d'une relecture hostile qui a relevé des mots de la base 552 portant un doute écrit et jamais testés. Le préparateur n'a ouvert ni les réponses ni le dépouillement du premier test. Aucun fichier du premier test n'est modifié. Images : DECODE R8010, P3 et P4 (copies locales, usage privé) ; rien de `aveugle/` ne doit être publié.

## 1. Portée
Ce test ne peut que **confirmer ou retirer** un mot déjà compté. Aucun gain n'est possible et aucun trou n'est testé.

## 2. Mots : 45 testés, 1 exclu
Liste établie par `work/liste_script.py` (sortie : `work/liste_script.txt`), détail dans `LISTE.tsv`.
- 12 mots demandés : pareillement 2.15, secours 2.20, causes 2.8, escose 3.23, reste 3.30, tant 3.39, ofrir et seruice 3.42, denier 3.43, moiens, renforcer et daliances 3.48. Pour causes 2.8, la transcription n'écrit aucun doute sur ce mot (le « E3/E? » de la ligne porte sur « les », déjà testé) ; son E3 final est testé parce qu'il a été demandé.
- 30 mots ajoutés : armee 3.27 et et 3.48 (un « ? » qui change la lettre) ; 28 mots de 3.38-3.46 dont un signe a changé de forme et de lettre depuis la transcription b28.
- 3 mots déjà testés, dont un autre signe changé était resté hors épreuve : leurs (2e) 3.40, recherchee 3.41, font 3.42. Ils sont comptés à part.
- **Exclu, compté non confirmé** : estats 3.11. Il finit par la barre seule, dont la valeur (e ou s) est douteuse : même règle que laissee et traitee au premier test.

Non testés, et pourquoi :
- que 2.9 : « cy/w0 ? » donne q dans les deux cas.
- Signes ajoutés là où b28 n'avait rien (de 3.40, uain, et, ne 3.41 ; b de personnes 3.40 ; 7 et wT de leur (2e) 3.38) : aucune forme concurrente n'est écrite. tele 3.40 est testé sur son seul Eb.
- Om de recherchee 3.41 : trop peu d'occurrences pour des contrôles. Le mot n'est donc testé ici que sur son J.
- tant 3.39 : le « c/-? » noté entre B et le signe suivant n'apparaît pas comme signe distinct sur l'image. Seul le signe qui suit est testé.
- 3.45 n'est pas dans la transcription chiffrée.

## 3. Épreuve
- 198 vignettes mêlées, identifiants neufs : 50 signes en cause, 148 contrôles ; 10 planches, lettres retirées au sort.
- Contrôles et références sont disjoints à l'intérieur du complément. Les contrôles sont des occurrences neuves, sauf 6 : F 2.9 et 3.5, Usq 2.13, 3.25 et 3.9, barre 2.24, faute d'autres occurrences. Les références reprennent pour la plupart celles du premier test.
- 12 des 50 signes en cause avaient servi de contrôle (8) ou de référence (4) au premier test. **Ce complément se lit donc avec un lecteur neuf**, qui n'a vu ni le premier lot ni ses résultats.
- Lecture forcée parmi les lettres de la planche, `ILLISIBLE` permis, une seule passe. Réponses incomplètes ou non permises : le script s'arrête ; seules les lignes fautives sont redemandées, sans rien révéler.

## 4. Règles (celles du premier test)
1. Une **paire** (forme attendue, forme concurrente) passe si les contrôles des deux classes réunies sont exacts à **>= 0,95**, avec au moins 8 contrôles et au moins 2 par classe. `ILLISIBLE` ou une lettre tierce est une erreur. Aucune paire n'a 20 contrôles : le seuil exige zéro erreur.
2. **Mot confirmé** : tous ses signes testés sont lus dans le sens attendu et leurs paires passent.
3. **Mot retiré** : un signe lu contre (toute autre lettre), illisible, ou dont la paire échoue. Il devient un trou.
4. Base corrigée = 552 - 1 (estats) - mots de la base retirés. Total final = total du premier test, moins ces retraits, moins chaque mot « déjà testé » retiré ici alors qu'il y était gagné.
5. Pas de seconde passe, pas de retrait de contrôle, pas de changement de seuil. Tout écart est publié tel quel.

Dépouillement : `python3 -I depouille.py`. Éprouvé seulement sur des réponses synthétiques (`work/SYNTHETIQUE_*.tsv`).

## 5. Limites
- Le préparateur connaît l'imprimé et la clé, et a choisi les cadrages. Les contrôles sont nets et peuvent être plus faciles que les cibles.
- Cadrages imparfaits : armee 3.27 (tache sous le point), esté 3.39 (boucle du signe voisin au-dessus du point), atendre 3.41 (hampe de la ligne du dessus qui touche le signe).
- Contrôles les moins nombreux : F, ancre des planches Q05, Q06 et Q09 (2 chacun) ; u, point seul, q, barre (3 chacun).
- L'épreuve porte sur la forme, non sur la valeur de la clé.
