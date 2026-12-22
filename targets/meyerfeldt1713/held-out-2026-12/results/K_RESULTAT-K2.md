# Résultat : 2e tentative, mesure sur portion tenue à l'écart, page 33d (pièce K, Douplet du 28 nov./8 déc. 1712)

**Classe : CRITÈRE ATTEINT pour le lecteur A et pour le lecteur B** (deuxième tentative ; la première, page 52 de la pièce N, a échoué et cet échec reste acquis).

Protocole : PREREG-K2.md (34be3b44…) et AVENANT-K2-1-REGLE-BS.md (0785f605…), appliqués sans changement ; sommes du gel vérifiées avant l'ouverture du clair (LOG.md). Outil : gel/mesure_I.py (d73c9d45…), non modifié. Clé gelée : key.tsv (756b750d…), non modifiée. Lectures : gel/pretraite/ (identiques aux brutes : aucun `|` noté). Clair : clair_K.txt (2b6219a4…), ma transcription de la copie moderne (p. 34d, 35g, 35d), hachée dans INPUTS.sha256 avant la mesure. Sorties : RESULTAT-brut-A.txt, RESULTAT-brut-B.txt. Une mesure par lecteur, aucune relance.

## Mesures officielles (faits)
| | Lecteur A | Lecteur B |
|---|---|---|
| Signes / jokers / caractères décodés | 476 / 3 / 484 | 478 / 3 / 484 |
| **S** (semi-global, HO = w, BS conservés) | **0,7975** (d = 98) | **0,8678** (d = 64) |
| 200 tables permutées : max / q99 / médiane / rang | 0,2785 / 0,2668 / 0,2247 / 1 sur 201 | 0,2783 / 0,2690 / 0,2252 / 1 sur 201 |
| 200 chaînes mélangées : max / q99 / médiane / rang | 0,2810 / 0,2789 / 0,2686 / 1 sur 201 | 0,2789 / 0,2789 / 0,2686 / 1 sur 201 |
| Meilleur témoin W ; W + 0,30 | 0,2810 ; 0,5810 | 0,2789 ; 0,5789 |
| S ≥ 0,65 ? / S ≥ W + 0,30 ? | oui / oui | oui / oui |
| **Verdict** | **critère atteint** | **critère atteint** |

Rappel de l'échec de la page 52 (pièce N, mêmes critère, outil et clé) : A 0,4592, B 0,5541, critère non atteint. Les deux lectures de K s'alignent sur le début du clair (positions 0 à 498 sur 1349), de « Man hat hier eine Zeit hero » à « …zwischen Stehnbok und Flemming auch mi[t] », ce que le PREREG annonçait (première moitié du chiffré).

Extrait (lecteur B, décodé brut / clair) : `nhderwaffensprechenwollenzwischen` / « [Stilsta]nt der Waffen sprechen wollen zwischen » ; `welcherwohrhagewonberlinschon` / « welcher vohr 11 Tage von Berlin schon ».

## DESCRIPTIF POST HOC, sans effet sur le verdict (descriptif/)
Calculé après le verdict ; ne peut pas le changer.
- (a) HO = v : A 0,8017 ; B 0,8719 (HO aligné 10 fois sur v, 8 fois sur w chez chacun).
- (b) BS (règle de l'avenant = conservés, BS = e) : BS est aligné sur e 72/72 (A) et 75/75 (B). Tous les BS retirés : A 0,5898 (W 0,2668), B 0,6626 (W 0,2652). BS traités comme séparateurs : chaîne de lettres identique à « retirés » (pas d'espaces dans la mesure), mêmes valeurs. Retirer les BS dégrade nettement S.
- (c) Accord A/B code à code : 430 identiques sur 478 positions alignées (90,0 %), 46 substitutions, 2 insertions/omissions ; par ligne de 75 % (L13) à 100 % (L9). Page 52 : 53 %.
- (d) Jokers : 3 par lecteur, tous à l'emplacement de « Ew. Majt. » dans le clair (abréviation, sans doute un signe propre).
- (e) Différences A/B : surtout NB→SB (20 fois) : A note NB là où B distingue SB (= d) de NB (= c) ; d'où « unccen » (A) contre « undden » (B). Autres : UL→TV (3), SB→MM (3). Variantes {a|b} : seconde lecture A 0,7996, B 0,8657.
- Remarque de diagnostic : RS (h dans la clé) s'aligne sur t 25-26 fois et sur h 31-32 fois chez les deux lecteurs (« hahmier » pour hat mier). Cela recoupe la pièce I (RS surtout t). Hypothèse à vérifier sur les images, sans retoucher la clé gelée.

## Écarts au protocole
Aucun sur la mesure. Choix d'interprétation faits avant la mesure : « Gott helffe Ew. Majt. balde zu uns; » gardé comme texte, formule « womit … Untertan: » et signature exclues ; ajouts entre crochets du copiste moderne ([ist], [etwas?], [sic!]) exclus. Sans effet ici, car l'alignement porte sur le début du clair.

## Limites
Page unique (≈ 480 signes, 15 lignes). Lecteurs non indépendants du protocole (même consigne, même liste de formes), mais indépendants entre eux. Le clair est une copie moderne d'époque, pas garantie sans erreur ; 4 mots douteux (Fridenshandel, Attenau, Pusansen, Guarnison), tous hors de la zone alignée. Lecture du clair faite par un agent (moi). Le résultat dit que le critère préenregistré est atteint sur cette portion ; il ne dit pas que la pièce est « déchiffrée » ni que la clé est « validée » au-delà de ce critère.
