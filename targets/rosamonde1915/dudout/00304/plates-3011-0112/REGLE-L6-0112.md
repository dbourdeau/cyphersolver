# Règle de sélection — planche aveugle « rosamonde-l6-0112 » (signes décisifs de la l. 6 et de G4, f. 1 du n° 00304), 01/12/2026

Écrite et hachée (REGLE-L6-0112.sha256) AVANT la construction des vignettes. Claude Opus 5.5 (sous-agent, fil 🔓). Décision de Brice (01/12).
Format habituel (noyau `../build/planche_core_ctx.py`, sha256 vérifié à la construction) : une lettre par question, signe isolé agrandi +
environnement proche net, options = formes de la même main (exemples de `../build/spec.py` EXA, f. 1–3), « aucune / autre forme »,
« impossible à distinguer », « illisible », « pas un signe » + remarque. Ordre des questions et des options tiré au sort (graines 2026120101 /
120101). Export `reponses-rosamonde-l6-0112.json`. Image : `../../rosamonde-f1-2911/img/f0160-droite-rot90.png` (privée). Boîtes posées
sur des recadrages de travail privés (`build/fine_*.jpg`, `check_boxes.jpg`) avant cette règle.

## Cibles (12) — f. 1, table laisaosang1915 inchangée, phase 0
| id | lieu | boîte | formes | caractère en jeu | forme conforme |
|---|---|---|---|---|---|
| T01 | G14 r1 | 192,965,258,1045 | y · n · j | 兄 `foya` | y |
| T02 | G14 r5 | 365,945,425,1025 | b · l · h | 設 `bebu` | b |
| T03 | G14 r6 | 430,965,480,1025 | u · e · n | 設 `bebu` | u |
| T04 | G14 r7 | 575,945,705,1035 | p · k · n | 法 `paka` | p |
| T05 | G14 r10 | 860,990,965,1035 | a · u · o | 法 `paka` | a |
| T06 | G15 r1 | 1080,950,1165,1045 | j · i · y | 同 `joci` | j |
| T07 | G15 r3 | 1222,985,1272,1045 | c · e · o | 同 `joci` | c |
| T08 | G15 r7 | 1495,960,1560,1045 | p · b · k | 來 `copu` | p |
| T09 | G16 r3 | 2010,985,2075,1050 | r · h · k | 宋 `rohe` | r |
| T10 | G4 r4 | 1752,495,1825,545 | u · n · w | 迫 `juqo` | u |
| T11 | G4 r5 | 1850,500,1912,585 | q · g · z | 迫 `juqo` | q |
| T12 | G4 r6 | 1920,500,1990,550 | o · a · u | 迫 `juqo` | o |
Lettres concordantes (non posées) : 兄 r9–10 de G13 et r2 de G14 ; 設 r3–r4 ; 法 r8–r9 ; 同 r2, r4 ; 來 r5, r6, r8 ; 下 et 電 entiers ; 迫 r3.

## Contrôles cachés (3, attendu fixé ici)
| id | lieu | boîte | formes | attendu | pourquoi sûr |
|---|---|---|---|---|---|
| C01 | f. 1 G6 r3 | 1244,618,1325,672 | n · u · r | n | `nacu` 求, sûr |
| C02 | f. 1 G11 r6 | 515,850,568,900 | o · a · u | o | `gope` 到, sûr |
| C03 | f. 1 G16 r5 | 2180,960,2258,1045 | h · k · b | h | h net (l. 6) |
Aucun exemple n'est une cible ni un contrôle (vérifié à la construction).

## Critères d'intégration
1. Contrôles **3/3**, sinon rien n'est intégré (aucun abaissement après coup).
2. Un caractère passe de {probable} à **sûr** si **toutes** ses cibles reçoivent la forme conforme (colonne ci-dessus) et que la fenêtre donne ce
   caractère sous la table inchangée : 兄 (T01) ; 設 (T02 + T03) ; 法 (T04 + T05) ; 同 (T06 + T07) ; 來 (T08) ; 宋 (T09) ; 迫 (T10 + T11 + T12).
   下 et 電 (aucune lettre douteuse) passent sûrs si 兄…宋 voisins le permettent : **non** — ils ne sont pas posés et restent {probables}
   tant que l'alignement de la l. 6 n'est pas établi par au moins T01–T05 conformes (alors 下, 電 → sûrs, la phase étant fixée).
3. Une forme non conforme : le caractère reste {probable}, marqué « contredit », et la fenêtre est recalculée à titre d'information.
4. « aucune / autre forme », « impossible à distinguer », « illisible », « pas un signe » : inchangé. Une remarque n'ajoute jamais de lettre.
5. Les réponses d'autres planches (145, 145b, 150a, 0112, elim-0112) ne s'additionnent pas. Clé et table inchangées. Rien sur juin 1917.
6. Rien publié : RESULTAT.md (rosamonde-grande-3011) + signal à l'agent de publication.
