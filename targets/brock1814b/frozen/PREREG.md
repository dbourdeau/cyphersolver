# PREREG — brock-hindsgavl-1814, cible 11406 (rapports en groupes de 4 chiffres, 9 et 10/1/1814), 2026-12-22 ~09:40 +0100

Document : Riksarkivet Oslo, RA-EA-5938/F/Fc/L0219/0009, PDF p. 22-27 (rapports de Hindsgavl, Brock, 9 et 10 janvier 1814).
Clé : livre de code 4000-4592 de RA-EA-5938/F/Fc/L0221/0003 (Christian Frederik, « Siffer- og kodenøkler »), PDF p. 61-64,
alphabétique, transcrit dans KEY-4000.tsv et gelé (KEY-4000.sha256, 09:38:19). Clé d'époque, non reconstruite ; une partie des
glyphes douteux du livre de code a été tranchée par le contexte de la p. 22 (marqué dans la colonne note) : la p. 22 est donc
la portion d'apprentissage et n'est pas mesurée.

- Portion d'apprentissage : p. 22 (10 lignes, transcrites et décodées à la main : r11406/p22-apprentissage.txt).
  Vue aussi, en réduction seulement (non transcrite) : p. 23.
- **Portion tenue à l'écart : p. 24 et p. 25 entières (tous les groupes chiffrés), puis p. 27 si l'ensemble fait moins de 400 groupes.**
  Jamais ouvertes à ce jour. Transcription faite APRÈS ce PREREG, gelée par SHA-256 (r11406/H-CHIFFRE-11406.sha256) AVANT tout décodage.
  Aucune correction de la clé après ce gel ; les groupes illisibles sont notés 9999 (inconnus, hors mesure).
- Métrique (scripts/measure4.py, SHA ci-dessous) : pour chaque groupe syllabique de la portion, log-probabilité d'un modèle de
  caractères 5-grammes (interpolé, entraîné sur l'édition C. J. Anker 1914, tekster.kb.dk, 515 fichiers, SPOF_2) sur la fenêtre des
  groupes i-3..i+3 décodés, valeur vraie contre 30 valeurs syllabiques tirées au hasard (graine 12345) ; score = part des
  remplacements battus, moyenne sur les positions. Témoins : 200 permutations des valeurs syllabiques de la clé (graines 1..200).
  Étalonnage (fait AVANT, sur portions déjà grillées) : 11407 p. 28 l. 5-8 (autre clé) réel 0,870 / témoins max 0,614 (n = 103) ;
  p. 22 de 11406 (apprentissage, optimiste) réel 0,874 / max 0,597 (n = 199). Le critère n'a pas été atteint à l'étalonnage : le
  résultat de la mesure est incertain d'avance.
- **Critère fixé avant : réel ≥ 0,85 ET réel ≥ meilleur témoin + 0,30.** Une seule mesure, sans recalcul.
  Accord en mots : non applicable (aucun clair d'époque) ; le compte sûrs / probables de la fiche de lecture est rapporté à part.
- Écart déclaré à la convention de Daniel (PR #1014) : le manifeste de gel ne quitte pas la machine avant la mesure (consigne de ce
  lot : aucun push). Gel local SHA-256 + horodatage seulement.

SHA-256 :
213ddc3455ecf1bd8c36391a420a874d60c9403403b01cffe37f4942a283c874  KEY-4000.tsv
d21c9851354e4610c97eb669db2139c3dbeb7a1fa4e9ac75d243c33032839218  scripts/decode4.py
4132b961b29112a5abf11328f3098b72fb8702d2287d13995db05daa84d67eb7  scripts/measure4.py
3d286e1e2545a12d704d065fbdd1ea4cd49b2f4487415389313ecf6014ddaac0  r11406/p22-apprentissage.txt
2026-12-22T09:38:32+0100
