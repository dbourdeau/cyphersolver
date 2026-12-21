# LOG — mesure K, page 33d, 2e tentative (agent de mesure)

Horodatage UTC.

- 2026-12-21T16:50:24Z — Étape 1 : vérification des SHA-256 (`shasum -a 256`), AVANT toute ouverture du clair de K.
  - GEL-LECTURES-AVANT-CLAIR.txt contre GEL-LECTURES-AVANT-CLAIR.sha256 (6980e014…) : OK
  - PREREG-K2.md (34be3b44…) contre PREREG-K2.sha256 et contre le gel : OK (le .sha256 porte un chemin relatif à dechiffrements-europe/, la somme est identique)
  - AVENANT-K2-1-REGLE-BS.md (0785f605…) contre AVENANT-K2-1-REGLE-BS.sha256 et contre le gel : OK
  - gel/K_33d_lecteurA.brut.txt (309099b9…) et gel/pretraite/K_33d_lecteurA.pretraite.txt (309099b9…, identique au brut : aucun `|` à retirer) : OK
  - gel/K_33d_lecteurB.brut.txt (4e164f53…) et gel/pretraite/K_33d_lecteurB.pretraite.txt (4e164f53…, identique au brut) : OK
  - gel/mesure_I.py (d73c9d45125f2f9ebe71f2480c5d8cf36e1037c1c9573d7c5185191d9b2914a4) : OK
  - key.tsv gelée, scratchpad/meyerfeldt-blind/key-gele/key.tsv (756b750d2d489d6d59ad9035966d23a7b22f4e6654af4b02985a6854b5947e00) : OK
  - Entrées « (scratchpad) » du gel = scratchpad/meyerfeldt-blind/ : decode.py (b2f42c5e…) OK ; K/K_33d-33.jpg (50ff8139…) OK
  - ../lecture-K/lecteurA/pass1.txt, pass2.txt ; ../lecture-K/lecteurB/pass1.txt, pass2.txt : OK (4/4)
  - Résultat : aucune somme divergente ; on poursuit.
- 2026-12-21T16:50:56Z — PDF du lot (Pommeranica-vol149-Meyerfeldt-1713.pdf) vérifié contre le SHA256SUMS du lot (0994e6a8…) : OK. 52 pages. Tailles : p. 34 = 1164 x 672 pts ; p. 35 = 1153 x 680 pts. Les lectures n'ont PAS été décodées avant l'écriture du clair (l'outil n'a pas été lancé).
- 2026-12-21T16:51:14Z — Étape 2 : lecture du clair de K. Agrandissements pdftoppm (60 dpi vue d'ensemble, 180 dpi par morceaux, 300 dpi pour les mots douteux) dans le scratchpad privé meyerfeldt-clair-K/ uniquement. Page 34 : feuillet gauche = fin du chiffré (non transcrit) ; feuillet droit = début du clair. Page 35 : feuillet gauche = suite ; feuillet droit = 3 lignes (fin, formule, signature « Meierfelt. »), reste blanc.
- 2026-12-21T16:52:00Z — Étape 2 terminée : clair_K.txt écrit (41 lignes de texte mesuré ; en-tête, formule finale « womit in aller untertehniger Treu bin Ew. Majt. Untertan: » et signature exclues par % ; la phrase « Gott helffe Ew. Majt. balde zu uns; » est conservée comme texte, choix fait avant toute mesure ; ajouts entre crochets du copiste moderne [ist], [etwas?], [sic!] exclus). Mots douteux notés ? : Fridenshandel (F/T), Attenau, Pusansen, Guarnison. Lectures conservées telles qu'écrites mais remarquables : Unbstenden, Kinige/Kinig, gehelten, kinnen, abuschiren, Hulflos.
- 2026-12-21T16:52:15Z — Étape 3 : INPUTS.sha256 écrit (clair_K.txt 2b6219a4…, lectures prétraitées A et B, mesure_I.py, PREREG-K2, avenant, key.tsv) AVANT toute mesure. Aucune mesure ni aucun décodage lancés à ce stade.
- 2026-12-21T16:52:27Z — Étape 4 : mesure unique lecteur A puis lecteur B : `python3 -I -B gel/mesure_I.py key.tsv clair_K.txt gel/pretraite/K_33d_lecteurX.pretraite.txt > RESULTAT-brut-X.txt` (outil inchangé ; graines fixées dans l'outil, SEED_TABLES=1713070101, SEED_SHUFFLE=1713070102, 200 + 200 témoins, identiques au modèle N). Code retour 0 pour les deux ; aucun échec technique, aucune relance, aucun code inconnu.
- 2026-12-21T16:52:40Z — Verdict officiel (critère PREREG-K2 inchangé) : A S=0,7975 (d=98 sur 484 car.), meilleur témoin 0,2810 → seuil 0,5810 : critère ATTEINT ; B S=0,8678 (d=64 sur 484 car.), meilleur témoin 0,2789 → seuil 0,5789 : critère ATTEINT. Alignement sur le clair : positions 0 à 498 sur 1349 (début de la lettre) pour les deux.
- 2026-12-21T16:53:13Z — APRÈS le verdict : descriptif post hoc (descriptif/variantes.py, qui importe gel/mesure_I.py sans le modifier ; sortie descriptif/DESCRIPTIF-posthoc.txt ; table de confusion descriptif/CONFUSION-posthoc.txt). HO=v : A 0,8017, B 0,8719. BS retirés / séparateurs (identiques) : A 0,5898, B 0,6626. Accord A/B 90,0 %. Jokers 3 + 3. Sans effet sur le verdict.
- 2026-12-21T16:53:56Z — RESULTAT-K2.md écrit. Étape 6 : SHA256SUMS du dossier. Aucun rm, aucun mv, aucun réseau ; gel/, PREREG-K2, avenant et GEL non modifiés ; images uniquement dans le scratchpad meyerfeldt-clair-K/.
