# PREREG — brock-hindsgavl-1814 (cible 11407), 2026-12-22 05:51 +0100

Document : Riksarkivet Oslo, RA-EA-5938/F/Fc/L0219/0009, PDF p. 28 (Hindsgavl, 10/1/1814, signé Brock), 8 lignes de groupes de 3 chiffres.
Clé : clé d'époque du même dossier (p. 34-36), transcrite dans KEY.tsv, gelée (KEY.sha256 = 8eca3e78…2d35, 05:50:39).
Nature du test : la clé n'est pas reconstruite (clé d'époque). Le test vérifie que clé transcrite + transcription + règles des traits
donnent du danois, sur une portion que je n'ai pas encore transcrite.

- Portion d'apprentissage / lecture préalable : lignes 1-4 (déjà décodées à la main ; la ligne 2 l'avait aussi été par la fiche de Daniel).
- **Portion tenue à l'écart : lignes 5-8** (non transcrites, non lues à ce jour ; seule une vue réduite illisible de la page entière a été vue).
- Transcription des lignes 5-8 : faite APRÈS ce PREREG, gelée par SHA-256 (H-CHIFFRE.sha256) AVANT tout décodage.
- Métrique (scripts/measure.py, SHA ci-dessous) : couverture lexicale = part des lettres décodées (codes syllabiques 247-359 seuls ;
  noms 200-246 et ponctuation = coupures, exclus) couverte par une segmentation optimale en mots de ≥ 3 lettres d'un lexique danois
  de l'époque (formes vues ≥ 2 fois dans l'édition C. J. Anker, Danmarks Breve letters-002155169, 260 lettres, SPOF_2).
- Témoins : 200 permutations aléatoires des valeurs des codes 247-359 (graines 1..200), mêmes jetons, mêmes traits.
- **Critère fixé avant : réel ≥ 0,85 ET réel ≥ meilleur témoin + 0,30.** Une seule mesure. Accord en mots non applicable
  (aucun clair d'époque de cette lettre) ; le nombre de mots sûrs de la lecture est rapporté à part, non décisif.
- Écart déclaré à la convention de Daniel (PR #1014) : le manifeste de gel ne quitte pas la machine avant la mesure (consigne de ce
  lot : aucun push ni commentaire). Gel local SHA-256 + horodatage seulement.

SHA-256 :
8eca3e786b9d6c08c1424bbbe34c36bf9e10848757471c33157f7ce5bf872d35  KEY.tsv
a65de2f512f3bac8c123759c72ffa3fc9d6430712ee9d21932d5e81881f6991b  scripts/decode.py
5775ce03fa9727b8167538d05b7b663852ab5845bac88f11b424250f72be6af3  scripts/measure.py
