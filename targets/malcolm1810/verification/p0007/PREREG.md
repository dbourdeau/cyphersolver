# PREREG : réplication indépendante sur P0007 (f. 4r) de la mesure du chiffre de Malcolm (Tabriz, 15 juillet 1810, IOR/L/PS/9/67/88) avec la clé de Morier 1808 étendue

Rédigé le 22/12/2026 (2026-12-21T23:23:14Z), avant tout calcul de K1', avant tout décodage de P0007 (haché dans `PREREG.sha256`). Rien n'est publié ; images privées non rouvertes ; transcriptions des lecteurs aveugles non modifiées.
Il s'agit de la **même méthode** que `../mesure/` (premier agent : P0010 tenue à l'écart, ATTEINT 0,729 / 0,734 mais fragile à cause du dictionnaire), répliquée sur **une autre page tenue à l'écart**, avec un **dictionnaire propre**.

## 0. Déclarations (ce qui a été vu avant ce fichier)

- J'ai lu `../mesure/PREREG.md`, `RESULTAT.md`, `GEL.sha256`, les scripts et un `head` de `mesure/sorties/phase0_check.out`. **Ce dernier contient le score de P0007 avec K0 seule (0,657 / 0,709, A/B)**, obtenu par le premier agent quand P0007 était page d'APPRENTISSAGE. Je l'ai donc vu ; il n'a servi à régler aucune figure ni aucun paramètre ; la sensibilité au dictionnaire propre est inconnue.
- **Incident** : une première exécution de `phase0_check.py` (sed refusé, script non patché, importait l'ancienne `mlib` et l'ancien dictionnaire) a décodé P0007 avec K0 seule et imprimé les mêmes chiffres (0,657/0,709, témoins ≤ 0,157), identiques à ceux déjà publiés par le premier agent. Sortie conservée sous `sorties/INCIDENT_phase0_check_ancienne_mlib.out`. Aucune figure ni aucun paramètre n'en est dérivé ; le seuil (0,65) est celui du premier PREREG, fixé avant.
- **P0007 n'est pas vierge** pour le projet : sa lecture figure dans `../mesure/LECTURE.md` et dans la clé K2 (toutes pages) du premier agent. Je n'ai **ni ouvert ni utilisé** `LECTURE.md`, `K2.json`, `cle_K2.tsv`, `lecture_data.json` avant la mesure ; ils ne sont lus qu'en PHASE 3.
- Pour P0007 je n'ai calculé que la taille (parseur) : lecteur A 150 mots chiffrés / 599 nombres ; lecteur B 147 mots / 599 nombres. Aucun décodage, aucune fréquence de figure.
- Le premier agent avait inclus P0007 dans l'apprentissage de sa K1 : **sa K1 ne peut donc pas servir ici** ; on ré-estime K1' sans P0007.

## 1. Portions

- **Tenue à l'écart** : P0007 (f. 4r, ≈ 599 nombres, accord A/B 0,990), lecteurs A et B. Jamais utilisée pour estimer une figure, un paramètre ou le dictionnaire (le dictionnaire est construit sans aucune page de la lettre ; les mots en clair de P0007 ne sont pas utilisés, même pour le contrôle de couverture).
- **Apprentissage** : P0002, P0003, P0004, P0005, P0006, P0008, P0009, **P0010**, P0011 (A et B). **P0010 est ici une page d'apprentissage alors qu'elle a déjà été mesurée par le premier agent** (RESULTAT.md : 0,729 / 0,734) ; elle contribue donc à K1' avec ses figures. P0001 et P0012 : pas de chiffré.

## 2. Parseur

Identique à `../mesure/` (`scripts/mlib.py` ne diffère que par LEARN/HELD, un chemin de sortie REP et le chemin du dictionnaire ; diff vérifiable contre `../mesure/scripts/mlib.py`, SHA-256 d'origine 329fe68d…). Nomenclateurs 8674 et 4087 exclus ; numéral 24 exclu.

## 3. Clés

- **K0** = `map` de `_shared/cyphersolver/targets/morier1808/key.json` (62 figures), SHA-256 270fb39390488181f430d47463c2d9091a9fca3f029a7428aa6a77fefda58466.
- **K1'** = K0 + figures nouvelles estimées sur l'apprentissage seul par `scripts/learn_k1.py` (même méthode que le premier agent : alphabet 24 lettres + NULL à 2,2 nats, objectif log-vraisemblance 5-grammes Witten-Bell sur `sorties/lm_corpus.txt` figé, 40 recuits de 3000 pas, T 2,0 → 0,05, polissage ; paramètres inchangés). **Graines nouvelles : 20261230 + i, i = 0…39** (premier agent : 20261222 + i). Stabilité sur les 40 redémarrages publiée. K1' est gelée (hash dans `GEL.sha256`) avant la mesure ; aucun réglage ensuite.
- Le hash de K1' n'existe pas encore à la rédaction de ce fichier ; il sera inscrit dans `GEL.sha256` (horodaté dans `GEL.horodatage`) avant toute mesure.

## 4. Dictionnaire PROPRE (figé, haché ici)

Construit par `scripts/build_dict_propre.py`, **sans** le lexique de Daniel (`lang/lexicons/en.json.gz` n'est pas lu) :
- CORPUS = mots de ≥ 3 lettres du corpus anglais d'époque déjà utilisé (Gutenberg #52189 Malcolm, #51819 Morier, sections « Reading » de `reading_18.md` et `reading_21.md` de Morier 1808 : `sorties/lm_corpus.txt`, SHA-256 f6f7a283ad9ad1684dec4006edd6952199a56c89576675a95f03036bb251d5e5) avec ≥ 2 occurrences, retenus si aussi dans COMMUN **ou** ≥ 10 occurrences ;
- COMMUN = liste de mots courants de l'anglais ≤ 1830 : mots de ≥ 3 lettres à ≥ 3 occurrences au total et présents dans ≥ 2 de 6 textes Project Gutenberg d'époque (Austen #1342 et #158, Defoe #521, Scott #5998, Federalist #1404, Burke vol. 3 #15679 ; `corpus-en-commun/SHA256SUMS-DL`, un dossier par livre, requêtes espacées de 9 s) ;
- D = CORPUS retenu ∪ COMMUN, moins la liste d'exclusion explicite (`sorties/exclusion.txt`, SHA-256 e67169d6610cbaee9675b038021e8715432a0e658b782e863a55d493c60d0683) : fragments et suffixes (**ure, tould, hould, dis, disc, ily, prin, ful, tothe**, ould, ing, ion, ment, ity, ous, ive, pre, pro, con…), chiffres romains et abréviations, mots français/écossais/persans de bruit repérés dans les entrées de 3-4 lettres, et tout mot composé uniquement de i, x, u. Cette liste a été établie par lecture des entrées de 3 lettres et des entrées de 4 lettres rares, **avant** toute mesure et sans regarder P0007.
- Taille : 11 083 entrées. SHA-256 `sorties/dictionnaire_propre.txt` : 0518ebeb2cba62f3ef576104a6e5275eda06576d85784bf29e7af182630b9126. Les mots authentiques que le premier agent avait gardés (paternal, unite, discretion) y sont (attestés par COMMUN/CORPUS). Couverture des mots en clair de la lettre (P0001, P0012, pages d'apprentissage, sans P0007) : 0,947 (0,967 pour l'ancien dictionnaire).

## 5. Mesure (un seul passage, `scripts/measure.py`, graine 20261231)

- K1' appliquée à P0007 telle que chaque lecteur l'a transcrite (A et B séparément ; première lecture des `{a|b}` ; mots délimités par les points). 
- **S_mots** = (mots décodés de ≥ 3 lettres présents dans le dictionnaire propre) / (mots décodés de ≥ 3 lettres, hors nomenclateurs, hors mots contenant le numéral 24). Figure absente de K1' → `?` → mot en échec. Normalisation : minuscules, v→u, j→i.
- Sous-score de secours (non décisif) : log-vraisemblance 5-grammes par lettre.

## 6. Témoins (par lecteur)

200 clés à table permutée (groupes d'homophones de K1' conservés, lettres permutées) + 200 chaînes mélangées (nombres de P0007 de ce lecteur permutés, squelette des longueurs conservé), même score. « Meilleur témoin » = max des 400 S_mots.

## 7. Critère et atteignabilité (contrôle fait SANS le flux chiffré de P0007 : `sorties/phase0_check.out`)

**Critère** : pour CHAQUE lecteur, **S_mots ≥ 0,65 ET S_mots ≥ meilleur témoin + 0,30**. Sinon « pas atteint ». Une seule mesure ; aucun réglage ensuite ; le seuil n'est pas modifié.

Atteignabilité, avec le dictionnaire propre :
- (a) couverture des mots en clair 0,947 ;
- (b) désaccords A/B sur l'apprentissage : nombres 1,94 %, séparateurs 3,78 % (supposé par lecteur : moitié) ;
- (c) plafond synthétique (texte clair de la lettre chiffré avec K0, erreurs de lecteur) : médiane 0,799 [p5 0,774 ; p95 0,823] ; sans erreur 0,921 ;
- (d) témoins sur P0009 et P0010 (K0 seule ; ces pages sont d'apprentissage ici) : clés permutées max 0,083, chaînes mélangées max 0,062 ; réel K0 seule 0,60–0,66 (borne basse : K1' ajoute des figures) ;
- **Conclusion** : meilleur témoin attendu ≤ 0,10, donc « + 0,30 » ≈ 0,40 ; la condition décisive est le seuil absolu 0,65, atteignable (plafond 0,80) mais **avec une marge faible** : le dictionnaire propre est plus strict que celui du premier agent (c'est voulu) ; un échec est un résultat possible et sera publié tel quel. Le seuil 0,65 est conservé.

## 8. Après la mesure (PHASE 3)

`FIGURES.md` : tableau comparatif K1 (premier agent) / K1' / K2 (toutes pages) ; figures stables / instables ; causes des 82 irrésolus de `../mesure/LECTURE.md` ; `LIGNES-A-RELIRE.md` : 20 lignes à relire à fort grossissement. Ces fichiers lisent LECTURE.md/K2 seulement après la mesure.

## 9. Hash des intrants (au moment du gel de ce fichier)

| objet | SHA-256 |
|---|---|
| scripts/mlib.py | 34aac9989149cd27ce90aa4ebdf6160414d46584884ccb97d6263e4c1aa53d58 |
| scripts/build_dict_propre.py | 5ac4186b6eb0a0e0d740f8515b59cede9fed1467513ff4d3ee7ed54e07f3c68b |
| scripts/learn_k1.py | cc053d51d69daa4b92357347b7302ff70e71e80b66a702b0b4a7b89126600724 |
| scripts/measure.py | 271ea2a1e0e096045b01a03255b3b147785dbf3d5892a4089848144cbf1a07ba |
| scripts/phase0_check.py | 4215942ad6b9d30206ef104669f3f00c12070d20c3c4e7c5a58325eb50fbea9f |
| sorties/dictionnaire_propre.txt | 0518ebeb2cba62f3ef576104a6e5275eda06576d85784bf29e7af182630b9126 |
| sorties/exclusion.txt | e67169d6610cbaee9675b038021e8715432a0e658b782e863a55d493c60d0683 |
| sorties/lm_corpus.txt | f6f7a283ad9ad1684dec4006edd6952199a56c89576675a95f03036bb251d5e5 |
| sorties/phase0_check.out | 398b137ca575a6985f4a4197a20ba96bdaff0fbc02ddce20348924f1858be658 |
| corpus-en-commun/SHA256SUMS-DL | b87ef5d21855c1cd06155cf5b8cef4c96719c2fb0dab3435afb4a21ddbfebc29 |
| morier1808/key.json (K0) | 270fb39390488181f430d47463c2d9091a9fca3f029a7428aa6a77fefda58466 |
| lecture/H2/lecteurA/P0007.txt | aafecfe5a2f9e9932f9584fcee9edde80a783977966f21451b515ee0bfe0b29f |
| lecture/H2/lecteurB/P0007.txt | 0d454e189e2dff41a9a6837642e566fc56a2340cf9fcc6f3b7df1f69798c7c04 |
