# RESULTAT — mesure unique f. 87 → f. 88r (PREREG-f87-v1, freetsa 2026-12-02 18:43:22 GMT)

Une seule exécution : `python3 -I tools/run_f87.py <ms437> mesure-f87/RESULTAT-f87-v1.json`. Détail (texte décodé, 200 témoins) dans le JSON.

| | valeur | critère |
|---|---|---|
| score | **0,564** | ≥ 0,85 → **NON** |
| témoins (200) | max 0,219, moyenne 0,131 | — |
| marge score − max témoins | **+0,345** | ≥ +0,30 → oui |
| **verdict** | **ÉCHEC** (seuil non atteint) | |

## Lecture du résultat
- La clé n'est **pas validée** au sens du PREREG : elle ne lit pas 85 % de la référence.
- Elle est en revanche nettement au-dessus du hasard, et le texte décodé suit la lettre sur toute sa longueur. Exemples (sortie brute, sans correction) :
  - « …dispensa in s[pagna] per … desidera di contra[h]ere con una … elettore … spedita … secretaria de brevi … spedita … saria seguito … instanza e benedit[tione] delle noze si promova… » ;
  - plus loin : « risposta … a vostra signoria … che creare espressamente… ».
- Le score suit la calibration (apprentissage 0,681, dans l'échantillon). L'écart restant vient de quatre causes :
  - environ 20 jetons sans valeur (00, 01, 10, 21, 39, 41, 50, 51, 55, 72, 81, 91, 98…) ;
  - des noms propres probablement codés par un nomenclateur (Sigismondo, Polonia, Henrico…) ;
  - les dérives de découpage ;
  - la référence très abrégée.

## Écart d'écriture dans le PREREG (déclaré)
Le PREREG dit « 72 jetons ont une valeur ». Le fichier gelé `cle/KEY-SYSA-v1.json` (sha256 3fc39f07…) en contient **66**. La clé mesurée est bien celle du manifeste. Seul le chiffre écrit dans le texte était faux. Aucun effet sur la mesure.

## Suite
- Conformément au PREREG, l'étape 5 n'est **pas** faite : pas de lecture des passages de Ms 437 sans déchiffrement d'époque.
- Toute nouvelle mesure sera une v2 :
  - clé complétée sur f. 92/93 seulement ;
  - nomenclateur à reconstituer ;
  - nouvelle paire de test encore vierge.
  - Ce résultat v1 reste publié.
