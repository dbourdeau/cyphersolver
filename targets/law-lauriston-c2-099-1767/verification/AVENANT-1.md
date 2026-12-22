# AVENANT 1 au PREREG (21/12/2026), écrit APRÈS la transcription de A (gelée, transcription/A.sha256) et AVANT toute construction de clé, toute transcription de la vue 088 et tout calcul.

## 1. Constat sur la glose
La glose d'époque est écrite SOUS chaque rangée, au niveau de la ligne, pas nombre par nombre. Le code est syllabique (un mot = 1 à 3 nombres). Un alignement « explicite » nombre → glose, comme prévu au PREREG pour H2, n'existe donc pas sur l'image.

## 2. Changement de méthode pour H2 (seul changement)
K_A est construite automatiquement, sans intervention à la main, par `scripts/em_win.py` (copie à l'identique de `missions-f5a45/cryptanalysis/em_win.py`, Hard-EM glose ↔ groupes, fenêtre par ligne), lancé sur A seul :
- SANS fichier de graines (aucune valeur venue de F5A 45 ni de C2 95) ; paramètres par défaut du script : SPILL=14, LOGSKIP=-5.5, ITERS=15 ;
- entrée : `transcription/A_train.txt`, dérivée mécaniquement de A (accolades retirées, `‹…›` retiré, codes marqués `?` retirés) par `scripts/derive_train.py` ;
- valeur = colonne `value` du fichier `_key.tsv` produit ; gel SHA-256 avant transcription de 088.
H1 et H3 inchangées.

## 3. Contamination à déclarer (honnêteté)
- En recadrant le bord droit de la vue 087 (pli), j'ai vu malgré moi le DÉBUT de plusieurs lignes de glose de la vue 088 (portion H), par exemple « de l'Inde », « sommes ouvr… », « fermentation », « aux troubles », « jeunes gens », « de la tête, d… », « ne s'en échappe… », « J'ai pris… », « …pas possible », « jalousie angl… », « les précautions », « en commun : … », « anglois aux… », « par grâce… », « ne se défend… ». Ces fragments ne sont PAS entrés dans A ni dans aucune clé. K_V5 et K_F5A sont des fichiers externes déjà existants : non touchés. Pour K_A la méthode est automatique sur A seul : aucune voie d'entrée.
- En relisant l'antériorité, j'ai consulté les valeurs de K_AB (F5A 45) pour une soixantaine de codes de la vue 086 (constat qualitatif : 779 = les, 335 = anglois, 308 = dans, 845 = pour, 774 = leur, 14 = que, 832 = un…). Cela ne modifie aucune clé ; c'est la raison pour laquelle K_A est faite par EM sans graines plutôt qu'à la main.

## 4. Date
En-tête vue 084 lu « Pondichéry le 30. 8.bre 1767 » (le 3 est probable, le README de 🔎 disait « 20 8bre ? »).
