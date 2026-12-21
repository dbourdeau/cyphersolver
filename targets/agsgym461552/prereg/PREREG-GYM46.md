# PREREG-GYM46 — test pré-enregistré de la clé K5 (chiffre impérial 1544-1554, main de Gênes) sur GYM 46 img195-196

Rédigé le 2026-12-04 vers 00 h 05 CET, AVANT tout décodage des images 195-196 et avant toute lecture de leur clair d'époque
par l'orchestrateur. Horodatage RFC 3161 : `PREREG-GYM46.md.tsr` (freetsa.org ; sinon digicert).

## 1. Ce qui est testé
La clé **K5** du dossier `figueroa-1534` (K4 a456e5bb… + 8 étiquettes candidates), **inchangée** : aucune valeur n'a été
ajoutée ni modifiée pour GYM 46. Étalonnage fait AVANT ce plan, sur l'entraînement seulement (140 et 141, une passe aveugle
unique, contre les gloses marginales d'époque) : 0,746 (témoins intra max 0,493) et 0,789 (max 0,500) → la clé s'applique à
cette main, aucune valeur tirée de cet étalonnage (les étiquettes provisoires « ? » des passes n'étant pas communes, elles
ne pouvaient pas entrer dans la clé).

## 2. Portion tenue à l'écart
Blocs chiffrés de la lettre de Figueroa au prince, Gênes 21/5/1552, **img195 + img196** (51 lignes, 1022 jetons) : non
glosés sur la page. Transcription par deux passes aveugles indépendantes (sous-agents) + arbitrage sur l'image par un 3ᵉ
sous-agent, sans valeurs ni clair. L'orchestrateur n'a vu ces deux pages qu'en miniature (≤ 380 px, signes illisibles).
Référence = déchiffrement d'époque sur feuilles à part, img200-203 (« De la carta del embaxador de Genova de xxj de mayo
1552 »), transcrit par un 4ᵉ sous-agent qui n'a ouvert que 190-193 et 200-203. L'orchestrateur ne l'a pas lu (il en connaît
le résumé de 3 phrases donné par ce sous-agent : galères, suspension d'armes de Rome, crédits/changes, Salah Raïs à Alger).

## 3. Références figées (sha256)
| objet | sha256 |
|---|---|
| `K5.tsv` (copie de ../figueroa-1534/working/k5/K5.tsv) | 7c65d7011111ac0161e9847868b53a85b81fd539c2e02e9ede9c3c61453e0657 |
| `HELDOUT_195-196_ARB.txt` (T_ARB 195 + 196, lignes chiffrées seules, commentaires retirés mécaniquement) | 353c6e293a0f5d7232d33d3c5bf265a1e335f821baea8f0fb8764f188ee46f75 |
| `../transcriptions/T195_ARB.txt` / `T196_ARB.txt` (bruts de l'arbitre) | affe11c3… / 39b6ab05… |
| `REF_200-203.txt` (clair d'époque, lignes de texte seules, sans en-têtes ni marges) | 276cde90d80f4df2dacc439d11544a718521b49551fbf87141fc156d2beb3c07 |
| `score_atlas.py` (copie inchangée de ../figueroa-1534/cryptanalysis/p-atlas/) | 21ed80a2589f6474375ffae59133668da473ceadaa545a2fc9fef07e125cbaa7 |

## 4. Mesure unique
`/usr/bin/python3 -I score_atlas.py K5.tsv HELDOUT_195-196_ARB.txt REF_200-203.txt`
Métrique (celle de PREREG-ATLAS, figueroa-1534) : précision LCS caractères du décodage normalisé contre la fenêtre
Smith-Waterman du clair d'époque ; étiquettes hors clé = sautées (comptées à part).
Témoins : 200 clés à valeurs permutées À L'INTÉRIEUR des classes LETTRE / SYLLABE / CODE / NUL (graine 744).
**Réussite : score ≥ 0,85 ET score ≥ max des 200 témoins intra-classe + 0,30 ET hors clé ≤ 20 %.** Une seule exécution ;
résultat rapporté tel quel. Aucune correction de transcription après décodage n'entrera dans ce score.

## 5. Attendu / limites annoncées
- Le déchiffrement d'époque est un extrait qui peut résumer ou reformuler ; la précision LCS y est sensible.
- À ≈ 1100 px, les points (1/2) sont fragiles ; scores antérieurs sur cette main : 0,783-0,887 selon transcription.
- Les signes provisoires « ? » (24) et étiquettes absentes de K5 comptent hors clé.
