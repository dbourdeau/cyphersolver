# RESULTAT v2 — mesure unique f. 188r → f. 188v (PREREG-f188-v2, freetsa 2026-12-02 19:59:41 GMT)

Une seule exécution : `python3 -I tools/v2/run_f188.py <ms437> mesure-f188/RESULTAT-f188-v2.json`. Détail (texte décodé, référence, 200 témoins) dans le JSON.

| | valeur | critère |
|---|---|---|
| score | **0,693** | ≥ 0,85 → **NON** |
| témoins (200) | max 0,399, moyenne 0,313 | — |
| marge score − max témoins | **+0,294** | ≥ +0,30 → **NON** (de 0,006) |
| **verdict** | **ÉCHEC** | |

## Lecture
- Progrès net sur v1 (0,564 sur f. 87/88) et sur la clé v1 hors échantillon (≈ 0,53 sur f. 174) : +0,13 à +0,16, sur une lettre jamais décodée. Le décodage brut suit la lettre presque mot à mot (ex. « sopra il punto di muovere la pre[te]nsione del [N]un[tio] di precedere alli fratelli [del Re] con l'esempio … concesso … V. S. … potrebbe senza impegnarsi informale … »).
- La marge manque de peu parce que les témoins montent (moy. 0,313 contre 0,131 en v1) : (1) les codes de nomenclateur longs (« cardinalantonio », « uostrasignoria ») et (2) le clair intercalé réinséré, commun à la clé et aux témoins (≈ 90 lettres de la référence). C'est un effet de la métrique adaptée, déclarée d'avance ; aucun réglage après coup.
- Pertes restantes : noms et termes absents du nomenclateur reconstitué (Danimarca, ambasciatore, Re, ministri, Santo Offitio, Congregatione, heretici…), jetons rares sans valeur, dérives de découpage après un chiffre mal lu.

## Conséquences
- Conformément au PREREG, **pas d'étape 5** : aucune lecture des passages de Ms 437 sans déchiffrement d'époque.
- f. 188 est désormais grillée. Il ne reste **aucune paire vierge en système A** dans la livraison (92, 87, 174, 188 toutes utilisées). Une v3 demanderait une nouvelle paire (autre volume de la nonciature, minutes BAV) ou un critère sans référence (ex. lecture à 95 % par le sens sur un passage sans déchiffrement, règle de Daniel) — à décider par Brice.
- Contenu de 188v (connu après la mesure seulement) : Rome, 7 nov. 1637 — prétention du nonce à précéder les frères du roi de Pologne, sur l'exemple de ce qui a été concédé à l'ambassadeur de Danemark ; le nonce doit s'informer sans s'engager ; consignes de prudence ; question des hérétiques admis aux chapelles royales renvoyée par le pape à la Congrégation du Saint-Office. Contenu EXISTING (déchiffrement d'époque sur la pièce).
