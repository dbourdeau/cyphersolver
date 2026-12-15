# Règle de sélection — planche 147 « tsk2423-2911 » (formes signe par signe), 29/11/2026
# Écrite et hachée AVANT la génération des vignettes de la planche et AVANT toute réponse.

## Origine
Demande de Brice (29/11) : « on lance un sous-agent sur cairo geniza recipe et recipe fragment pour améliorer la lecture et
faire une planche si nécessaire ». Cible cyphersolver `targets/tsk2423` (origin/main 66b67c2363) : « Two fragments of a Cairo
Genizah cipher recipe book » = Cambridge T-S K24.23 (la « recette », 1 feuillet) + JTS ENA 3211.2 (le « fragment de recette »).
Lecture IA (Codex, 22/11) avec la clé publiée par G. Bohak (2010) ; reading_review B par Codex, aucune relecture humaine.
Clé de Bohak NON consultée (PDF IAS : 403) : les valeurs des signes chiffrés ci-dessous viennent uniquement des groupes que la
lecture IA donne comme sûrs (titre « באב רמד », formules « אלעגל » l. 2 et 7, « אסרע » l. 3).

Images (PRIVÉES, jamais republiées ; la planche reste locale) :
- T-S K24.23 r : Cambridge University Library, CUDL, IIIF `MS-TS-K-00024-00023-000-00001.jp2`, pleine résolution 2096×4544
  (assemblée par régions 1024 px). Mention du manifeste : « Zooming image © Cambridge University Library, All rights reserved.
  This image may be used in accord with fair use and fair dealing provisions, including teaching and research. If you wish to
  reproduce it within publications or on the public web, please contact genizah@lib.cam.ac.uk. »
- ENA 3211.2 r : Library of the Jewish Theological Seminary (FGP/JTS), image NLI via genizahsearch.com (2000×2672). Licence non
  établie → privée.

## Présentation (règles de Brice)
- Une question = UNE forme encadrée en rouge ; voisines floutées et éclaircies (noyau `planche_core.py` v2, copie identique à
  celle de la 138, sha256 483ddf64…f989) ; une question par écran ; aucune lettre ni valeur visible.
- 4 formes par question, chaque forme montrée par 2 exemples de la MÊME main et du MÊME fragment (1 seul exemple pour ז, נ, א
  et ק en écriture ordinaire, et pour le petit o chiffré S : aucune autre occurrence sûre sur le fragment) ; plus « aucune / autre forme », « impossible à
  distinguer », « illisible », « pas un signe » et une remarque libre.
- Sosies hors clé : aucune forme hors clé n'est récurrente sur K24.23 (le cercle pointé et le crochet de la l. 6 n'apparaissent
  qu'une fois) ; « aucune / autre forme » couvre ce cas.
- Ordre des questions random.Random(**29471**), ordre des options random.Random(**29472**) (équilibrage v2).
- Aucun exemple ne recoupe un cadre de question ; les signes des contrôles ne servent pas d'exemples.
- Export : `reponses-tsk2423-2911.json`.

## Formes (codes ; valeur dans la clé privée seulement)
Signes chiffrés K24.23 : A, L, E, G, S, R (exemples : cA2 cA3 cA4 · cL1 cL2 cL3 · cE1 cE2 cE3 · cG1 cG2 · cS1 cS2 · cR1 cR2).
Écriture ordinaire K24.23 : hL hE hZ hV hH hA hQ hP hB. Écriture ordinaire ENA : eK eP eB eN.
Cadres : `scripts/boxes.py` (sha256 55efdcb5422a5a93a8fc4615b953eb850321f42e309fdcbde7f480cc977daddd) ; v2 du 29/11 : cR2 décalé de 8 px (chevauchait le cadre T5), corrigé avant toute vignette et toute réponse ; v1 d90c5ca0…de1. v3 (29/11, après contrôle à l'œil de la première planche-contact, AVANT toute diffusion et toute réponse) : eP1 recadré (le cadre montrait le yod, pas le pé), hH2 recadré (montrait un fragment), T8 resserré (touchait le ḥet) ; forme S réduite à 1 exemple (cS1 trop pâle, retiré). v4 (même soirée, même condition) : eP2 recadré (débordait sur le gimel et le waw).

## Cibles (9) et options
| code | lieu | options | ce que la réponse décide |
|---|---|---|---|
| T1 | K24.23 l. 1, signe barré après le titre | A E L G | initiale du mot après « באב רמד » (IA : א(?)) |
| T2 | K24.23 l. 1, signe suivant (bord) | R S G E | 2ᵉ lettre ; un signe connu exclurait « אהיה » (parallèle ENA) |
| T3 | K24.23 l. 2, mot 2, 2ᵉ signe | L R G A | « אל… » ? |
| T4 | K24.23 l. 2, mot 2, 3ᵉ signe (pâli) | E A L S | « אלע[גל] » (répétition, comme l. 7) ou « אלא… » |
| T5 | K24.23 l. 3, mot 2, 4ᵉ signe (au trou) | E A S R | « אסרע אסרע » complet ou non |
| T6 | K24.23 l. 4, mot après « קלבהא », 2ᵉ lettre | hL hE hZ hV | mot omis par l'IA : « ול… » ? |
| T7 | K24.23 l. 4, même mot, 3ᵉ lettre | hA hE hH hL | « ולא » ? |
| T8 | K24.23 l. 6, 3ᵉ mot, 3ᵉ lettre (déchirure) | hQ hP hB hH | « בח[ק] » (formule « בחק » de l'ENA) ? |
| T9 | ENA l. 11, lettre après « יכונו » | eK eP eB eN | « פי » de l'IA, ou « כ' » |

## Contrôles cachés (3)
| K1 | K24.23 l. 1, 2ᵉ signe du titre (X, cA1) | attendu A ; options A E L G |
| K2 | K24.23 l. 5, ל de « עלי » (hL3) | attendu hL ; options hL hE hZ hV |
| K3 | ENA l. 7, ב de « בחק » (eB3) | attendu eB ; options eB eK eP eN |
Total : 12 questions.

## Critères d'intégration (fixés avant toute réponse)
1. Contrôles : **3/3** justes, sinon rien n'est intégré.
2. Un signe ne compte que si la forme choisie est la forme de l'hypothèse ET donne, avec les lettres sûres voisines, un mot
   cohérent (judéo-arabe attesté ou formule répétée du même livret). « aucune », « impossible à distinguer », « illisible »,
   « pas un signe » : le signe reste douteux. Une remarque de Brice peut retirer un signe, jamais en ajouter.
3. T3 = L et T4 = E → l. 2 « אלעגל אלע[גל] » (probable, fin restituée par répétition). T3 = L et T4 = A → « אלא… » (lecture
   changée, à signaler). T5 = E → « אסרע אסרע » lu. T1 = A → « א » sans « ? ». T2 = forme connue → « אהיה » exclu à cet endroit.
4. T6 = hL et T7 = hA → mot nouveau « ולא » l. 4 (ajout à la transcription IA, qui l'omettait). T8 = hQ → « בח[ק] » probable.
5. T9 = eP → « פי » de l'IA confirmé ; T9 = eK → « פי » contesté (lecture « כ' » à signaler à Daniel, sens à revoir).
6. Rien n'est compté comme lu avant les réponses de Brice. Aucune fraction lue n'est recalculée (profil : « No defensible
   denominator »). Mention si intégré : « relecture humaine signe par signe, Brice Dudout, planche 147 tsk2423-2911 ».
