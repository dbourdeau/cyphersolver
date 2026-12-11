# RÉSULTAT — table NL v2, lecture de R1895, contrôle N32 (une passe, 01/12/2026, Claude Opus)

PREREG : `PREREG-NL-attaque.md` (1e27feac…, haché à 13:04 avant toute assignation). Table : `A5/table-NL-v2.tsv` + `A5/table-NL-v2-changements.tsv`
(gel `A5/GEL-table-NL-v2.sha256`, b08349a6… / 0629d6eb…, 13:14, avant la mesure). Lettre de contrôle : **N32** (5157153…), jamais consultée avant la mesure.
Gelés intacts (R1895 v1/v2, A5, N24b, XXV, XXIX, N30, N32, 0314, table-NL-v1, table-346-v1).

## 1. Structure du code (nouveau, utile pour la suite)
En fusionnant les valeurs sûres/probables FR (N24) et NL (A5), **chaque marque couvre une tranche de l'alphabet** :
« = » A-D (a/à, aan, al, als, ba, be, ce, Citoyen, de, des, dont…), « ~ » D-L (dat, de, dien, door, en, et, faite, ge, groot, in, is, je, la, le…),
« x » surtout M-T (ma, me, Ministre, my, niet, om, pa, pour, que, se, son, te…), « " » T-Z (te, ter, van, ver, voor, vous, vrer, zo, zyn…),
sans marque : noms/mots-clés (82 de Bataafsche Republiek, 83 de Bataven, 412 France/Fransche natie). À l'intérieur d'une marque, les
valeurs croissent avec le numéro par **cycles de 30-80 numéros** (FR et NL mêlés dans le même cycle, ex. x 246 me, 247 meer, 255 myn,
262 moyens, 267 nation, 273 niet, 285 occasion). Test : paires voisines (écart ≤ 12) croissantes = 50/58 (86 %, hasard 50 %).
Exceptions surtout pour les syllabes courtes (219x gen, 235~ te, 330~ cre). → Code « un-et-demi » (ordre alphabétique par tranches),
qui permet d'**encadrer** un groupe inconnu, pas de le lire seul.

## 2. Table NL v2
274 lignes : 65 sûres, 71 probables, 133 douteuses (v1), 5 hypothèses. **27 changements** à ≥ 2 contextes indépendants : 11 valeurs
changées (527= be, 399~ lang(en), 56~ dien, 240~ t, 615= zal, 631" zyn, 203x om, 65" ter, 586= als, 666= ver, 308x en), 5 nouvelles
(330~ cre, 466~ In, 171" ver, 447= be, + 308x), 10 promues (714x Se, 34x moe, 698" zo, 225x heeft, 801~ ik, 0239 : 558~ 770~ 267~ 781" 973x 150~ 706=).
La feuille d'époque 0239 corrige l'alignement v1 de A5 en a11-a12 (décalé d'un ou deux rangs).
Hypothèses hors mesure : 759= {Bucharest | blyven}, 733" {trek}, 865x {tesse}, 415" {voor}, 51x {naar}.

## 3. R1895
Voir `R1895/R1895-lecture.md`. **27,1 % des groupes (≈ 18 % des caractères)** ont une valeur ; 6 courts passages lisibles
({In groote Secretesse dient dat om…}, {belangen van de Bataafsche Republiek}, {te moegen aan}, {ik my}…). **Pas lu.** Contenu connu
seulement par les résumés (inv. 58) et la réponse de l'Agent (inv. 120 vue 0182, 23/08/1799).

## 4. Mesure unique sur N32 (`CONTROLE-N32/`)
- M1 couverture sûr+prob : v1 16/99 (16,2 %) → v2 21/99 (21,2 %). 5 groupes nouveaux distincts, 6 occurrences.
- M2 aveugle (jugements hachés ab758936… avant la clé) : vraie version **5 cohérents / 0 incohérent (1,00)** — al-zo, aan be-, aan dien,
  **be-komt**, **moe-gen** (sur la coupure de ligne g08→g09) ; version permutée 3/2 (0,60). Écart 0,40 ≥ 0,20, **mais 5 occurrences non
  neutres < 8 exigées** → verdict prédéclaré : **MITIGÉE** (bon signe, échantillon trop petit pour valider).
- M3 lisibilité : aucune suite ≥ 3 groupes lisible → 0 %.
Aucune correction de table après la mesure.

## 5. Bilan
Table NL étendue proprement (sans sur-ajustement visible), structure alphabétique du code établie, mais **R1895 reste illisible (≈ 18 %)**.
Il faut un second clair néerlandais : minutes de Van Dedem (NA 1.02.20, légation de Turquie) ou une copie déchiffrée en clair.
