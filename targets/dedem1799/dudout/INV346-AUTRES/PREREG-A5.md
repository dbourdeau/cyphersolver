# PREREG — A5 (inv. 346, Lit. A n° 5, 0508-0509) × clair néerlandais de 0509 p. droite (une seule passe)

Rédigé le 01/12/2026 (Claude Opus) AVANT toute lecture ligne à ligne du clair de 0509 p. droite. Haché (PREREG-A5.sha256)
avant la lecture. Entrées gelées : `A5-0508-chiffre.txt` (GEL-A5-0508 : 83b2ad64…9e34e07, vérifié ce jour, 354 groupes,
259 distincts), `../N24/table-N24-v2.tsv` (partie française), `../R1895/R1895-chiffre-v2.txt`.

## Déjà vu avant ce PREREG (déclaré)
- Le clair de 0509 droite n'a été vu qu'en vignette lors du gel de A5 : en-tête « Pera 3/12/1798 », adresse « aan de Leden
  uitmakende het Uitvoerend Bewind », « reçue 9/01/1799 », « Secr. N° 1 » (le chiffre porte « N° 2 »), incipit « Met de uiterste
  aandoening bevindende… ». Rien d'autre.
- J'ai calculé les fréquences des groupes de A5 (pas de valeur appliquée) : 472~ ×7, 489= ×6, 397~ ×6, 740x ×6, 41~ ×5, 816x ×5,
  658~/357~/44"/39~ ×4. Dans la table française N24 v2 : 41~ = de/dé (sûr, 9 att.), 964= = de (A5 ×3), 888= = de (A5 ×1).

## Hypothèse H
0509 p. droite (et sa suite éventuelle en 0510) est le clair (ou la minute) du chiffre A5.

## Critères prédéclarés (tous calculés une fois, après lecture complète du clair)
C1 — **Longueur.** N24 : 589 groupes pour ≈ 590 unités alignées et ≈ 380 mots de clair (≈ 1,5 groupe/mot, français). Pour A5
(354 groupes), H attend un clair de **160 à 350 mots** (1,0 à 2,2 groupes/mot ; le néerlandais a des mots plus longs). Si le
clair complet fait < 120 ou > 450 mots → échec C1. Si le texte chiffré n'est qu'une partie de la lettre (passage en clair puis
passage chiffré), C1 s'applique à la partie que le clair désigne comme chiffrée, si on peut la délimiter ; sinon à tout le clair.
C2 — **Groupes français connus.** Les groupes de A5 présents dans la table N24 v2 avec certitude **sûr** et une valeur qui est
aussi une syllabe/un mot néerlandais plausible (de, en, ma, la, re, si, ment→men…) doivent, dans l'alignement monotone, tomber
sur cette valeur ou une syllabe compatible. En particulier **41~ et 964= (de)** : au moins 5 des 8 occurrences sur « de » (article,
préfixe ou syllabe). Échec C2 si < 3/8.
C3 — **Cohérence des répétitions** (code à homophones : un groupe → une valeur ; une valeur peut avoir plusieurs groupes). Sur
les groupes répétés de A5 (≥ 2 occurrences, ch+marque), dans l'alignement monotone, **≥ 60 %** des occurrences doivent porter la
valeur majoritaire de leur groupe. Échec C3 si < 40 %. Entre 40 et 60 % : indice seulement.
C4 — **Ancres.** Les noms propres / mots rares du clair (Porte, Engelschen, Bataafsche Republiek, Fransche, noms de personnes,
dates, nombres) doivent tomber, à l'ordre près, à des positions de A5 où leur groupe est soit unique (mot de code) soit cohérent
avec ses autres occurrences ; au moins 2 ancres placées sans contradiction. Les mots de code français connus (581" la Porte,
412 la France, 82 la République) : s'ils figurent dans A5, ils doivent tomber sur l'équivalent néerlandais.

## Décision
- **Confirmé** : C1 et C3 satisfaits, et C2 ou C4 satisfait sans échec de l'autre.
- **Indice** : C1 satisfait, C3 entre 40 et 60 %, pas d'échec C2/C4 → table NL publiée seulement en « probable/douteux ».
- **Échec** : C1 échoue, ou C3 < 40 %, ou C2 échoue (< 3/8 « de ») → 0509 droite n'est pas le clair de A5 (lettre distincte du même
  jour) ; pas de table NL ; arrêt et rapport.
Hasard : un alignement monotone forcé sur un texte sans rapport donne C3 ≈ fréquence d'un mot par groupe, typiquement < 30 %
pour des groupes répétés 2-7 fois ; 41~/964= sur « de » ≈ 10-15 % (fréquence de « de » en néerlandais), soit ≈ 1/8.

## Si confirmé (prévu ici, une fois)
1. Alignement A5 ↔ clair (`A5-alignement-v1.txt`), table `table-NL-v1.tsv` (sûr = ≥ 2 occurrences sur la même valeur, ou 1 + accord
   avec N24 ; probable = 1 occurrence nette ; douteux = découpage incertain).
2. Fusion `table-346-v1.tsv` = N24 v2 (source FR) + NL v1 (source NL), source indiquée par ligne ; conflits signalés, pas tranchés.
3. Couverture (groupes ch+marque seulement, sans valeur) sur R1895 v2 et les 7 autres lettres NL gelées. Si R1895 ≥ 30 % :
   PREREG-R1895-v3.md haché, application unique, RESULTAT. Sinon : bilan. Les {probables} tirés des répétitions entre lettres NL
   sont rapportés à part, hors mesure.
