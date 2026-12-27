# Protocole, mssEC 23, écrit le 27/12/2026 avant l ouverture de toute page du lot

Rien du lot n a été vu par cet agent. Le nombre de mots par registre (`codewords.tsv` de cyphersolver, liste des mots les plus fréquents de tout mssEC 23) a été vu, ainsi que les 19 pages de v149, qui ont servi à la mise au point (31 télégrammes) et sont exclues.

1. **Lot.** Pages 3429-3477 (49 pages non vues) coupées en 7 blocs de 7 ; 5 blocs tirés au sort, graine = SHA-256 de la liste des pages (`gel/draw.json`). Les 2 autres blocs et les pages 3405-3409, 3411-3413, 3480-3482 restent fermés.
2. **Texte.** Transcription des bénévoles (champ `transc`), non modifiée pour la mesure. Un fragment en tête de bloc sans en-tête est écarté.
3. **Clé, qui n est pas la nôtre.** N° 9 : Plum 1882, pp. 372-377. N° 10 : table d Andrew Beling (22/12/2026) et ajouts de Joshua Farrow (26/12/2026), cyphersolver `targets/eckert1862`. Choix du livre par `book()` sur les mots seuls, sans regarder l imprimé.
4. **Mesure A (clé contre l imprimé), une fois.** Télégramme dit imprimé si au moins 55 % de ses mots en clair s alignent sur un passage des OR (I/25/1, I/25/2, I/27/1, I/27/3, I/51/1) et qu il a au moins 12 mots en clair. Chaque mot de code est jugé par `judge()`. Réussite : au moins 85 % de places justes ET au moins le meilleur de 200 mélanges de valeurs + 0,30. Les fautes sont ensuite relues à l oeil et rapportées à part, sans changer le chiffre.
5. **Mesure B (télégrammes sans imprimé trouvé).** Mots de code : sûr = n° 9 imprimé par Plum, ou n° 10 de classe « two or more telegrams » ou « draft » ; faible = « one telegram » ou « printed pair » ; ouvert = sans valeur. Un télégramme est lu si au moins 95 % de ses mots de code sont sûrs, sinon lu en partie. Aucun mot deviné par le contexte ne compte.
6. Mots de tous les jours pris pour du code, ou l inverse : corrigés à l oeil après la mesure, listés un par un ; les deux chiffres sont donnés.
7. Mots nouveaux du n° 10 : seulement s ils sont prouvés par un imprimé ; séparés de la mesure.

Non aveugle : l agent connaît les tables et les OR ; il lit le lot après la mesure A. Gel local seulement (rien n a été poussé) : c est un avis, pas un gel enregistré.
