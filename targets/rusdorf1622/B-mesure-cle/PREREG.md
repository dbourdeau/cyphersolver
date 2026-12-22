# PREREG — clé des nombres 1-70, lettre glosée des vues 497-503 (22/12/2026)
Écrit avant tout calcul et avant de connaître le partage.

**Déjà vu** : l'opérateur (un modèle, Claude) a relu toutes les paires sur image et a vu, en lisant, que des nombres se répètent avec la même lettre. Le test n'est donc PAS en aveugle : il mesure la cohérence interne nombre/lettre, pas une prédiction faite par quelqu'un qui ignorait la réponse. La correction 501-19 « esprit » → « escrit » est faite sur l'image et le contexte (« par … et de bouche »), mais 8 = c était déjà vu ailleurs. Vues 73-77 et dossier A-v73-77 (sauf noms et tailles de fichiers) : non ouverts.

**Données** : paires-relues.tsv. Mots épelés dont le nombre de nombres égale le nombre de lettres de la glose ; i=j, u=v. Sont donc exclus par longueur 501-14 (vint) et 501-16 (souffrir), et 501-6 (glose illisible). Les nombres-mots (codes) ne sont pas testés.
**Partage** : tri par SHA-256 de « rusdorf-A|vue-ordre » ; premiers 2/3 (arrondi haut) = apprentissage, reste = test. Pas d'autre partage essayé.
**Clé** : lettre majoritaire par nombre ; égalité = nombre retiré. Gelée (SHA-256) avant mesure.
**Mesure unique** : part de lettres justes sur les positions du test couvertes par la clé. Témoins : 5000 clés aux lettres mélangées entre les mêmes nombres.
**Critère (tous requis)** : couverture ≥ 0,50 et ≥ 15 positions ; accord ≥ 0,85 ; accord ≥ meilleur témoin + 0,30.
**Si réussite** : clé étendue = tous les mots de même longueur + codes glosés, gelée AVANT d'ouvrir A-v73-77/transcription.txt ; 20 = f (tiré de « souffrir ») noté à part. Application : couverture et sortie brute, sans annonce de lecture.
**Si échec** : arrêt.
