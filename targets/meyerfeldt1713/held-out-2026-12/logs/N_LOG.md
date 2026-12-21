# LOG — mesure N, page 52 (agent de mesure)

Horodatage UTC.

- 2026-12-21T16:28:49Z — Étape 1 : vérification des SHA-256 (shasum -a 256 -c), AVANT tout chargement du clair de N.
  - GEL-LECTURES-AVANT-CLAIR.txt (via .sha256 a53d3348…) : OK
  - lecture-N/lecteurA/N_52.txt (06e569a7…) : OK
  - lecture-N/lecteurB/N_52.txt (401006a8…) : OK
  - mesure-I-etalonnage/PREREG-N.md (0c819fb5…) : OK (aussi via PREREG-N.sha256 : OK)
  - mesure-I-etalonnage/mesure_I.py (d73c9d45…) : OK
  - key.tsv gelée (756b750d…, scratchpad key-gele) : OK
  - PREREG-I.md et mesure_I.py via PREREG-I.sha256 : OK
  - Résultat : aucune somme divergente ; on poursuit.
- 2026-12-21T16:29:09Z — Étape 2 : début de la lecture du clair moderne de N. Pages 49, 50, 51 seulement (SHA-256 vérifiés contre SHA256SUMS-pages.txt : OK). Les lectures de la page 52 n'ont PAS été décodées avant l'écriture de clair_N.txt.
- 2026-12-21T16:30:03Z — Étape 2 terminée : clair_N.txt écrit (pages 49d, 50g, 50d, 51g ; formule finale et en-tête exclus par %, post-scriptum conservé) et haché dans INPUTS.sha256 avec les autres entrées, AVANT toute mesure. Mots douteux : Fenrich?, wotten? [(wollen?)], Coniungtur?, gemehs?, gewis?.
- 2026-12-21T16:30:08Z — Étape 3 : mesure unique lecteur A puis lecteur B (python3 -I -B mesure_I.py key.tsv clair_N.txt N_52.txt) -> RESULTAT-brut-A.txt, RESULTAT-brut-B.txt.
- 2026-12-21T16:30:51Z — APRÈS les mesures officielles : diagnostics descriptifs (confusions, accord A/B) et variante DESCRIPTIVE D1 (formule finale incluse dans le clair) -> descriptif/. Aucun changement de critère ni de règle.
- 2026-12-21T16:31:46Z — Verdict officiel : A S=0,4592 (W=0,2804) non atteint ; B S=0,5541 (W=0,2922) non atteint. RESULTAT-N.md écrit ; diagnostic descriptif et scripts copiés dans descriptif/. Étape 7 : SHA256SUMS du dossier. Aucun rm, aucun réseau, aucun fichier existant modifié.
