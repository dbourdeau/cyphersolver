# PREREG v2 — mesure unique, Ms 437 système A, f. 188r → déchiffrement d'époque f. 188v

Rédigé par Claude (🔓) le 2026-12-02, AVANT tout décodage de f. 188r avec une clé quelconque (ni v1 ni v2). Haché et horodaté par freetsa (MANIFEST-PREREG-f188-v2). Feu vert de Brice : « oui pour les cinq » (02/12).

## Choix du holdout (fait avant la construction de la clé v2)
- Paires chiffré ↔ déchiffrement d'époque disponibles pour le système A : f. 92/93r (apprentissage v1, holdout v1 vu), f. 87/88r (mesure v1, grillée), **f. 174r/174v** et **f. 188r/188v** (jamais décodées). f. 200-201r et f. 220v-221r sont en système B (autre chiffre) : hors champ.
- **Holdout v2 = f. 188r (Rome, 7 nov. 1637) ↔ f. 188v.** f. 174 sert à la construction.
- Vérification (agent R, qui seul a lu 188v) : 188v est le déchiffrement complet de 188r, ancres en clair n° 1-3 retrouvées dans l'ordre, 18 lignes, abréviations faibles à moyennes. Le parent n'a lu ni le texte de 188v ni aucun décodage de 188r.

## Ordre réel des gels
1. Chiffré f. 188r, transcription aveugle par l'agent E (ni clé ni clair) : `holdout-f188/E_f188r.txt` ; référence f. 188v transcrite par l'agent R avant toute clé : `holdout-f188/CLAIR-f188v-v1.txt`. Manifeste `MANIFEST-HOLDOUT-f188-v1.sha256`, **freetsa 2026-12-02 19:40:57 GMT**, AVANT la construction de la clé v2.
2. Clé `cle/KEY-SYSA-v2.json` et outils `tools/v2/*.py` : construits APRÈS le gel 1, gelés avec ce PREREG (sha256 dans le manifeste).

## Construction de la clé v2
- Matériau : f. 92r-92v ↔ 93r (entier, ex-holdout v1 compris) ; f. 87r-87v ↔ 88r (référence abrégée : alignement semi-global) ; f. 174r ↔ 174v (transcriptions agents T et R, 02/12). Le clair intercalé dans le chiffré sert d'ancre de découpage.
- Méthode (`tools/v2/align.py`, `rebuild.py`, `seed.py`) : 6 retirés ; alignement Viterbi jetons de 2 chiffres et codes de 3 chiffres ↔ clair (abréviations développées) ; ré-estimation des valeurs (≥ 2 occurrences) ; itérations.
- **Nomenclateur** (codes à 3 chiffres, établis par concordance, ≥ 3 occurrences concordantes) : 337 cardinal, 529 legato, 294 arcivescovo, 853 Sua Maestà, 934 Vostra Signoria, 339 card. Antonio ; 477 « chi » (appris). 338 (S. Onofrio / detta) écarté : indices contradictoires.
- Taille : **75 jetons de 2 chiffres avec valeur + 7 codes de nomenclateur** (v1 : 66 jetons, aucun code).
- Calibration dans l'échantillon (optimiste) : score de développement global 0,704 (v1 : 0,578) ; f. 174 seul 0,744, 200 témoins max 0,413. Pour mémoire, la clé v1 hors échantillon sur f. 174 : ≈ 0,53. **On s'attend à ce que le seuil de 0,85 ne soit PAS atteint** ; il est maintenu.
- Écarts déclarés : (a) les codes 853, 934, 339 viennent surtout de f. 174 ; (b) dev score calculé sur les paires d'apprentissage ; (c) j'ai vu à basse résolution l'image de 188r (chiffré seulement, pour vérifier le système) avant le gel ; je n'ai jamais vu 188v.

## Mesure (une seule exécution)
`python3 -I tools/v2/run_f188.py <ms437> mesure-f188/RESULTAT-f188-v2.json`
- Chiffré : lignes 188r.01-15 ; [..] retirés sauf [sus:] ; {a|b} → a ; segments numériques séparés par le clair intercalé (4 segments : 435, 466, 102, 199 chiffres).
- Décodage `decode3` : 6 retirés ; découpage par programmation dynamique (2 chiffres : logfreq/unseen ; 3 chiffres : seulement codes du nomenclateur) ; saut d'un chiffre −8 ; 1re valeur ; jeton inconnu → rien.
- **Adaptation de la métrique** : (1) le clair intercalé dans le chiffré est réinséré à sa place dans le texte décodé (il fait partie de la lettre reçue ; en v1 il comptait comme manqué) ; (2) référence = 188v avec abréviations **développées** (contenu des [ ] gardé), (?) retirés, mots biffés et interlignes retirés, accents ôtés, minuscules, j→i, v→u, lettres seules. Rien d'autre.
- Score : lettres doublées réduites dans les deux textes ; lettres appariées par `difflib.SequenceMatcher(autojunk=False)` ÷ longueur de la référence.
- Témoins : 200 clés par permutation des valeurs entre tous les jetons (2 chiffres et nomenclateur confondus), graine 1637, même décodage, même réinsertion du clair.
- **Critère (les deux)** : score ≥ 0,85 ET score − max(témoins) ≥ 0,30.
- Aucun réglage après la mesure. Si échec : pas d'étape 5 (lecture des passages sans déchiffrement d'époque) ; résultat publié tel quel.
