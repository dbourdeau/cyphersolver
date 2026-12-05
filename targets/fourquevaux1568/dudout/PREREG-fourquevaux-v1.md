# PREREG pau-fourquevaux-1568 v1 — 02/12/2026, AVANT tout décodage de la portion de test
Objet : mémoire chiffré de Charles IX pour Philippe II, porté par Fourquevaux, janv. 1568 (Musée national et domaine du château de Pau, P.67.52.7.1-2 ; photographies B. Lécussan). Le clair est connu (transcription d'époque jointe ; texte imprimé par C. Douais, Lettres de Charles IX à M. de Fourquevaux, 1897, n° LXXIII, p. 139-143) → pièce EXISTING ; le test ne sert qu'à valider la clé reconstituée.
- Relevé aveugle : transcription/RELEVE-P1.txt (L01-L30 de la page 1, sous-agent sans accès au clair), gelé par transcription/SHA256-RELEVE.txt avant tout alignement.
- Entraînement : L01-L14 alignées sur le clair imprimé (de « Il est sans doubte » à « ce qui s'ensuyt où est ») → KEY-v1.json.
- Test (portion tenue à l'écart, jamais décodée avant la mesure) : L15-L30 (≈ 780 signes). Référence : REF-HOLDOUT.txt = suite du texte imprimé à partir de « descript à la vérité… » (fautes d'OCR corrigées à la main, ≈ 1 300 lettres, plus long que nécessaire).
- Métrique (tools/mesure.py) : décodage par la première valeur de chaque signe ; signe absent de la clé → « # » ; mots en clair du relevé repris tels quels ; normalisation minuscules, sans accents ni ponctuation ni espaces, u=v, i=j=y, lettres doublées réduites ; alignement semi-global (début fixé, fin libre dans la référence) ; accord = (n − Levenshtein)/n, n = longueur du préfixe de référence le plus favorable.
- Témoins : 200 clés obtenues en permutant les valeurs entre signes (graine 1568), même métrique.
- Critère : RÉUSSITE si accord ≥ 0,85 ET ≥ meilleur témoin + 0,30. UNE seule mesure :
  python3 -I tools/mesure.py KEY-v1.json transcription/RELEVE-P1.txt REF-HOLDOUT.txt --mesure
- Accord en mots : non calculé (le relevé n'a pas d'espaces fiables) — écart déclaré.
