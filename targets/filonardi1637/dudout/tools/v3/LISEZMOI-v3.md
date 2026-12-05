# Décodeur v3 et clé v3 — Ms 437 système A (03/12/2026, agent Opus 5.5, fil 🔓)

Écrit AVANT tout calcul de couverture v3. Aucune mesure : f. 188 est grillée depuis la mesure v2 ;
la fiche reste une LECTURE NON VALIDÉE. Seule source Fable : ../../../RESULTAT-fable-avance-0212.md
(DERIVES.tsv et KEY-PROPOSAL.json de Fable perdus).

## Clé v3 = clé v2 + propositions Fable (lecture Fable (API), indépendante, non relue par une personne)
- 70 = « la » (v2 : l) ; 72 = « da » (v2 : d) ; 78 = « gli » (v2 : r) ; 71 = « a » (nouveau, faible).
- 62 = « men » : le 6 n'est pas nul devant ce 2 (jeton spécial, pris sur le flux brut quand un 6 précède un 2).
- Nomenclateur : 338 = « Cardinal S. Honofrio » (graphie de 174v), 282 = « Ambasciatore »,
  341 et 314 = « Signor » (les deux graphies sont réelles d'après la planche 0212 : lapsus du chiffreur).
- Inchangés : tout le reste de v2 (dont 337, 339, 529, 294, 853, 934, 477 = chi). Inconnus : 41, 01, 51, 91, 19.
- logfreq des nouveaux codes : ln(n / 2105) comme v2, n = occurrences désignées par Fable (338 : 3, 341 : 1, 314 : 1, 62 : 11 « 2 isolés » ; les comptes de sous-chaînes sont gonflés) ; 282 (absent de la
  construction) reçoit la valeur d'un jeton vu une fois (−7,653).

## Décodeur v3 (m4.py) — défauts v2 relevés par Fable
1. Flux continu : `data.cipher_segments` concaténait déjà les lignes ; le défaut réel était le choix de découpage
   (parité) à la jonction. Il est traité par 2. et 3.
2. Modèle de langue de caractères (trigramme interpolé, poids λ = 1 fixé d'avance) appris SEULEMENT sur les
   déchiffrements d'époque des pages de construction (93r, 88r, 174v) ; f. 188v n'y entre pas.
   Score d'un chemin = Σ logfreq(jeton) + λ · Σ log P(lettre | 2 lettres précédentes). Faisceau de 40 états.
   But : ne plus prendre 337/529/853 au milieu de « evento », « proposito », ni 853 pour 338 ; choisir 477 = chi
   quand le contexte le veut (« richiesta »).
3. Les codes à 3 chiffres gardent leur logfreq ; pas d'autre réglage.
- Le décodeur ne voit jamais la référence de la page qu'il décode.

## Fiche (fiche3.py) — mêmes règles que fiche.py v2, plus la provenance
- sûr : lettre donnée par un jeton dont la valeur vient d'Opus (clé v2) ;
- {probable} : lettre exacte mais donnée par une valeur Fable seule (70→a, 72→a, 78, 71, 62, 338, 282, 341, 314),
  OU jeton présent avec une autre valeur (écart ≤ 2) comme en v2 ;
- [restitué] et ‹irrésolu› : comme v2.
- Pour 70 et 72, le « l » et le « d » restent sûrs (Opus et Fable concordent) ; seule la voyelle ajoutée est probable.

## Écart déclaré (03/12, après un premier essai, toujours sans mesure)
- Premier essai avec la forme écrite plus haut (λ · log P trigramme brut) : la couverture BAISSE sur toutes les pages de
  construction (ex. f. 174.1 0,753 → 0,623). Cause : chaque lettre émise coûte, et les jetons nuls ou inconnus
  n'émettent rien → le décodeur préfère les nuls.
- Correction unique, de principe : score de langue = log P(lettre | contexte) − log P(lettre) (rapport au modèle
  unigramme), λ = 1, rien d'autre de changé (`RATIO = True` dans m4.py). Pas d'autre variante essayée.
- Comparaison indicative (dev3.py, accord de caractères, pages de construction, DANS l'échantillon) : v2 / v3 =
  f92.0 0,868/0,882 ; f92.1 0,594/0,670 ; f92.2 0,799/0,824 ; f92.3 0,741/0,774 ; f87 0,649/0,704 ; f174.0 0,718/0,801 ;
  f174.1 0,753/0,865 ; f174.2 0,747/0,780.
- f. 188 (grillée, hors du modèle de langue) : 0,693 (v2) → 0,722 (décodeur v3, clé v2) → 0,787 (décodeur v3, clé v3).
  CE N'EST PAS UNE MESURE (f. 188 a déjà servi à la mesure v2 ; aucun PREREG).

## Défauts v2 : ce qui est corrigé et ce qui reste
- Corrigé : 853 pris pour 338 (174r.15 : 338 lu partout en f. 174), 62 = men pris, 70/72/78 en syllabes, Signor
  (341/314) lu, Ambasciatore (282) lu en f. 188.
- Reste : 337 encore pris dans « evento » (174r.12→13 : « 79 41 20 337 03 49 88 », la parité dérive plus tôt) ;
  « richiesta » encore lu « 04 77 » et non « 477 » ; 339 pris à tort dans « Cappelle Regie » (188) ; 62 donné « men » là
  où le clair a « bene » (188, « sebene ») — ces lettres restent non sûres dans la fiche.
