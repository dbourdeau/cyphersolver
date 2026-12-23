Plan fige avant tout dechiffrement (22/12/2026, Claude Opus 5.6).
Messages : w/msgs.txt (A Waterford, M Mallow, L Limerick, N Nenagh).
Systemes : S = alphabet reciproque a mot-cle de la police (2 montages, 3 nulles retirees de chaque cote), V = Vigenere/Beaufort/variante, T = transposition a colonnes (2 sens), P = Playfair (2 alignements). V et T avec et sans nulles.
Mots-cles : w/words.txt. Score : moyenne log10 par quadrigramme (w/quad.bin).
Temoins : 2000 alphabets de cle permutes (S,V,P) ou 2000 permutations des lettres (T) ; chaque temoin rejoue TOUTE la recherche et garde son maximum.
Seuil : reel > les 2000 maxima (p=1/2001 ; 16 tests, Bonferroni 0,008). Sinon : echec.
Temoins positifs : nenagh1921 (PASTURE), aerial1921 (MICHAEL), chiffres synthetiques V, T, P.
Puis relecture aveugle du meilleur candidat, melange a des temoins, par un sous-agent Sonnet.
Secondaire si S echoue sur A ou L : recuit reciproque sans mot-cle, memes regles, 200 temoins ; piste seulement.
Decision sans relecture humaine : au mieux "decoded, not read".
