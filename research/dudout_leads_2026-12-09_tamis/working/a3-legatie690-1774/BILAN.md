# NA 1.02.20 inv. 690 — lettre chiffrée et glosée du 8 mars 1774 : quel chiffre ?

Date : 8 décembre 2026 (fil 🔓 Fable). Images NA privées (≈ 1 000 px), jamais republiées. Lecture par IA seule, sans relecture humaine.

## Réponse courte
1. **Ce n'est pas le livre de Weiler (inv. 686, 1775).** Verdict par la barre préenregistrée : **AUTRE CODE** (0 couple identique sur 21 comparables).
2. **Ce n'est pas non plus, d'après cette barre, « une autre édition du même dictionnaire »** (corrélation de rang −0,03) ; mais cette barre était,
   je l'avais écrit d'avance, mal adaptée à cette famille de livres : ne pas en tirer de conclusion sur la parenté.
3. **Piste forte, hors préenregistrement : c'est le chiffre de Dedel de 1764 (inv. 628)**, c'est-à-dire le chiffre « précédent » auquel renvoie le
   Berigt de 1775. Sur les 14 groupes de la lettre qui tombent dans les 509 entrées déjà transcrites de l'inv. 628, 6 donnent exactement un mot du
   clair de la même ligne et 3 un morceau de mot (témoin par décalage : 1 au mieux). À confirmer par un test préenregistré après transcription
   complète de l'inv. 628.
4. **Aucun autre passage chiffré dans l'inv. 690** : le volume est un registre de minutes en clair. Seules v0110 et v0111 portent des groupes.

## Ce qu'est la pièce
- Inv. 690 = registre des minutes de la correspondance secrète de la légation (lettres au greffier Fagel, aux pensionnaires Steyn puis Van Bleiswijk),
  de janvier 1768 à août 1774, **en clair**. En marge de beaucoup de minutes : « Secreet », « Cyffer » ou « in Cyffer » (avec accolade sur le passage) :
  la dépêche est partie chiffrée, le registre garde le clair. Liste de ces mentions non dressée (vues en miniature).
- v0110–v0111 : feuille volante insérée, **original reçu** : lettre de P. van Bleiswijk, « Hage den 8e Maart 1774 », « ontf. Pera 8 april 1774 »,
  mention au bas « aan den heer de Weiler ». 15 lignes, **200 groupes** (120 + 80) de un à trois chiffres, tous ≤ 999, séparés par des points, avec
  marques suscrites **+ ° " ~ <** ou sans marque ; un trait « — » à droite de sept groupes ; clair néerlandais écrit au-dessus, au fil de la ligne.
  Sujet : l'offre que la Porte voudrait faire à l'Angleterre et à la République (médiation), concert avec l'Angleterre et avec Murray.
  La réponse du 18 avril 1774 est en clair sur la page du registre que la feuille recouvre.
- Détail par vue : `PAGES-CHIFFREES.tsv`. Transcriptions : `transcriptions/C690-v0110.txt`, `C690-v0111.txt`, lecture suivie dans `LECTURE-COURANTE.md`.

## Mesure préenregistrée (une seule exécution)
- `validation/PREREG-690.md` + `mesure_690.py` : empreintes dans `PREREG-690.sha256`, horodatage DigiCert **8 déc. 2026, 11:24:49 GMT**.
- Transcription gelée (`GEL-690-transcription.sha256`) : DigiCert **8 déc. 2026, 11:32:01 GMT**, avant la mesure.
- Sortie brute : `validation/RESULTAT-690.txt`.

| grandeur | valeur |
|---|---|
| groupes transcrits | 200 |
| couples (groupe, glose) tenus pour lisibles | 26 |
| couples comparables (case du livre 686 non vide) | 21 |
| identiques au livre 686 | **0** → part = 0,00 |
| témoin, table décalée de 1 à 50 codes | q99 = 0,00 ; max = 0,00 |
| corrélation de rang code / mot | −0,03 (n = 26) |
| barres | ≥ 20 comparables : oui ; part ≥ 0,80 : non ; rang ≥ 0,9 : non |
| **verdict** | **AUTRE CODE** |

Les 5 couples non comparables sont 396", 135~ (cases vides du 686) et 399<, 385<, 371< : le livre 686 n'a **aucun chevron entre 109 et 499**, alors
que la lettre en porte beaucoup (399<, 476<, 151<, 393<, 447<, 385<, 371<, 389<, 316<, 306<, 390<…). C'est à soi seul un argument de structure
contre le 686, indépendant des gloses.

## Écarts et faiblesses déclarés
1. **Rattachement des gloses.** Le clair n'est pas écrit mot sous groupe mais au fil de la ligne ; en transcrivant, j'ai constaté qu'il glisse d'un à
   deux groupes (par exemple 32+ revient trois fois, chaque fois à un groupe de « bekomen », « volkomen », « voorgekomen »). J'ai donc mis « ? » sur la
   plupart des rattachements et gardé 26 couples que je croyais sûrs. L'exploration ci-dessous montre qu'au moins deux d'entre eux étaient faux
   (« welke » est 763~ et non 473~ ; « alhier » est 119° et non 560). Le « 0 sur 21 » surestime donc la force de la preuve : un mauvais rattachement
   donne aussi un échec avec la bonne table. Le verdict tient par les deux contrôles sans alignement (chevrons 109–499 ; décodage ligne par ligne).
2. **Chiffres 3 / 5 / 8 et marques** souvent indiscernables à 1 000 px : 19 codes portent un « ? » (hors mesure) ; d'autres erreurs sont probables
   parmi les codes tenus pour nets.
3. **Horodatage** : j'ai horodaté le fichier d'empreintes (`*.sha256`), qui couvre le PREREG et le script, et non chaque fichier.
4. **Vu avant le gel** : les 120 vues en miniature, dont v0110–v0111 (déclaré dans le PREREG) ; à cette échelle les marques ne se voyaient pas.
5. **Témoin** nul partout : il ne discrimine rien ici (aucune coïncidence, même par hasard).
6. **Trait continu au-dessus de certains groupes** : je l'ai transcrit comme « sans glose (nul présumé) ». L'inv. 628 donne pourtant 35° = « ac » et
   216° = « atie » de part et d'autre d'un de ces traits (ligne 7 de v0110, mot « acceptatie ») : le trait est donc parfois un simple tiret de
   liaison du glossateur, et tous ces groupes ne sont pas des nuls.
7. **Barre « autre édition »** : inadaptée (colonnes parallèles, six séries) ; réserve écrite dans le PREREG. Elle ne dit rien de la parenté.
8. **Exploration après coup** (ci-dessous) : non préenregistrée, écrite après avoir vu le résultat ; elle vaut piste, pas preuve.
9. `LECTURE-COURANTE.md` (gelé) dit « huit groupes » à trait « — » : il y en a sept (104, 962, 32, 681, 520, 217, 30).

## Exploration après coup, non décisionnelle (`validation/exploration_posthoc.py`, `EXPLORATION-POSTHOC.txt`)
Contrôle sans alignement : chaque groupe à code net (181) est décodé par une table ; succès si le mot obtenu est un mot du clair de la même ligne.

| table | groupes trouvés dans la table | mot exact dans la ligne | morceau de mot | témoin (décalage 1 à 50) |
|---|---|---|---|---|
| inv. 686, Weiler 1775 (table entière) | 166 | 2 | 5 | exact : 1,9 en moyenne, 6 au mieux → **niveau du hasard** |
| inv. 628, Dedel 1764 (509 entrées sur ≈ 5 400) | 14 | **6** | **3** | exact : 0,08 en moyenne, 1 au mieux |

Détail pour l'inv. 628 : 923< = januarij (clair « January ») ; 763~ = welke ; 119° = alhier ; 13° = en ; 294° = antwoord ; 193° = al ;
235° = bew (« bewuste ») ; 141° = at et 269° = aar (« delicaat », « aart ») ; en plus, hors comptage : 778° = de (code douteux), 30° = « aan Zijn Ed: »
(clair « aan zijn WelEd. »), 35° = ac et 216° = atie (« acceptatie »), 140" = case vide dans une suite sans glose, 948+ = « ontrent » d'après
`628/IDENTIFICATION.md` (clair « omtrent » sur la même ligne). Non expliqués : 30°— sur v0111 ligne 2, 173° = « w », 300+ = lettrine M.
Cela concorde avec la forme : six séries 1–999 à marques ° < + (rien) ~ ″, trait « Schrap » pour pluriel ou participe (681— sous « geschreven »,
962— sous « opzigten », 30°— sous « afgezonden »), cases vides servant de nuls. Et avec la date : le livre de Weiler est de 1775, la lettre de 1774 ;
le Berigt de 1775 dit ce chiffre « de même nature que le précédent ».

## Passages non glosés
Aucun passage chiffré non glosé dans l'inv. 690. Les seuls groupes sans glose sont les suites sous un trait et les trois derniers groupes de la lettre
(647+ 714~ 955<), nuls probables. La table tirée des gloses (26 couples, dont plusieurs mal rattachés) ne permettrait d'ouvrir aucun autre texte.
Le livre 686 n'ouvre pas cette lettre. Le livre 628, une fois transcrit en entier, devrait l'ouvrir, ainsi que les dépêches chiffrées de 1765 à 1775
de cette légation ; les minutes en clair de l'inv. 690 marquées « Cyffer » fourniraient alors des clairs connus pour ces dépêches. Rien de cela n'a
été tenté.

## Limites
- Vues de 1 000 px pour une double page : chiffres et marques à la limite du lisible, gloses lues par le sens.
- IA seule, sans relecture humaine ; deux passes de ma main (bandes 6x, puis recadrages 8x et 12x), pas deux lecteurs indépendants.
- L'inv. 628 n'est transcrit qu'au dixième, presque seulement dans la série « ° » : l'exploration ne porte que sur 14 groupes.
- Antériorité non vérifiée (pas de réseau) : je ne sais pas si cette lettre ou ce registre ont été étudiés.

## À demander / suite proposée
- **Pleine définition** : inv. 690 v0110 et v0111 (les deux faces de la feuille volante). Utile aussi : v0097 (note volante datée du 2 avril 1774, où je crois lire
  « Cyffer » ; vue seulement en miniature).
- **Test à préenregistrer** : transcrire les pages de table de l'inv. 628 (v0003 d à v0010 g, ≈ 5 400 cases), geler, puis décoder v0110–v0111 sans
  regarder les gloses ; barre sur la part de groupes dont le mot décodé est dans le clair de la ligne, avec témoin par décalage et par permutation.
- Corriger alors la transcription des rattachements (elle est gelée telle quelle ici).

## Fichiers
`PAGES-CHIFFREES.tsv` · `transcriptions/C690-v0110.txt`, `C690-v0111.txt`, `LECTURE-COURANTE.md` · `validation/PREREG-690.md`, `mesure_690.py`,
`PREREG-690.sha256` (+ .tsq, .digicert.tsr), `GEL-690-transcription.sha256` (+ .tsq, .digicert.tsr), `RESULTAT-690.txt`,
`exploration_posthoc.py`, `EXPLORATION-POSTHOC.txt`, `RESULTATS-690.sha256` · ce `BILAN.md`. Aucune image. Aucun fichier existant du dossier modifié.
