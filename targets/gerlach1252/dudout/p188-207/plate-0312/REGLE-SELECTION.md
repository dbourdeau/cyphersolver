# Planche gerlach-p188-0312 — relecture aveugle des signes douteux de Gerlach, MS.309 pp.188-207 (règle écrite et hachée AVANT les vignettes)
Brice Dudout with Claude Opus 5.5, 2026-12-02 (pour le 03/12). Source : Wellcome Collection MS.309 (Public Domain Mark), scans 2000 px
`SPOF_2 …/gerlach1252/p188-207/img/scanNNNN.jpg` (p.188 = 0193, p.190 = 0195, p.194 = 0199, p.197 = 0202, p.198 = 0203, p.202 = 0207,
p.204 = 0209). Transcription aveugle gelée Q1+Q2+Q3 (`transcription_p188-207.tsv` de la PR #1165), clé `key_v2.tsv` de Kohn (NON modifiée
par cette planche). Lectures : `reading_p194.md`, `reading_p204.md` (PR #1165).
Noyau : scripts/planche_core.py, copie TELLE QUELLE de courtin-1657/planche-0312/scripts/planche_core.py (sha256 6071fb5c…7529 ; contexte
= cadre explicite non flouté ; vignette isolée masquée hors du signe ; équilibre v2 des places). Spécification : `spec.json`
(scripts/make_spec.py), hachée avec ce fichier et les scripts dans REGLE-SELECTION.sha256. Correspondance réponse → forme → valeur :
SPOF_2 `Archives-Veille-cyber/dechiffrements-europe/gerlach1252/p188-207/planche-0312/prive/cle-PRIVEE-gerlach-p188-0312.json`, jamais chargée
dans la page. Aucune glose, aucun clair, aucune valeur de lettre dans la page : seulement des formes.

## Enjeu
Décision de Brice du 02/12 : « tu pourras préparer une planche de relecture ». La PR #1165 lit en partie p.194 (91/125 mots sûrs, 0,728) et
p.204 (116/137, 0,847) ; ensemble 207/262 = 0,790 sûrs, 0,989 par le sens. Les mots non sûrs viennent surtout de deux glissements
supposés des lecteurs aveugles, que la PR présente comme « connus » sans les avoir vérifiés sur l'image :
(a) Q1/Q2 (pp.188-201) ont écrit ARW (g) là où la main aurait σ+7 (« de ») : o[de]r, [de]m, [de]r, aneinan[de]r ;
(b) Q3 (pp.202-207) a écrit SIG+SEVEN (« de ») là où la main aurait un g : [g]iorni, o[g]lio, fle[g]ma, ar[g]ento ;
plus des confusions m/n et d/k. La planche demande à une personne, sans le sens, quelle forme a chaque signe.

## Règle de sélection
Retenu : un signe par mot de p.194 ou p.204 compté « restitué » ou « probable » dans la PR #1165 dont le doute tient à UN signe d'une des
confusions (a), (b), m/n, d/k, q/w, et qui est découpable proprement ; plus 5 signes du même type sur p.197 (portion neuve de 620 caractères,
pas encore lue, réservée à une PR ultérieure), choisis parmi ceux qui portent les mots les plus fréquents du texte (der, oder, kolben,
erkalten, findstu). Un seul signe encadré par question.
Écartés, avec la raison :
- Fu[r] (titre, signe hors de la ligne chiffrée, doute de lecture du titre) ; pati[e]nten, d[i]e, g[e]brauch, fleisig[k], aufgang[-cl],
  pflanze[n], [h]ilft : le doute porte sur un signe hors des confusions retenues ou sur un ajout/suppression de signe, pas sur une forme ;
- [de]r de p.194 L20 et L21 : même mot et même signe que A4 ; un seul retenu pour rester sous 30 questions (la réponse vaut pour A4 seul) ;
- ni[g]rum, fran[g]ibile, [g]aratti, vi[g]inti (p.204) : signes serrés contre leurs voisins ou coupés par la réglure ; les 4 retenus suffisent
  pour (b), et la réponse ne vaut que pour eux ;
- les mots probables par un « ? » de lecteur sans confusion de forme ([?die], [?eine], [?im], [?bis], [?ligen], [?che], [?passati]…) :
  pas de choix de formes à proposer ;
- les mots irrésolus (daselbe [...], [...] amarsato, [...] derofo) : le doute porte sur la valeur, pas sur un signe.
Une cible indécoupable est retirée avant toute réponse et notée ici en v2.

Options (formes de la MÊME main, 3 exemples chacune, hors cibles et hors contrôles, valeur confirmée par un mot sûr) :
- DG (de/g, pp.194-197) : ARW (g : laugen, tragen, geriben), SG (σ+7 « de » : souil der, mit der, nemlich der, p.197), SIG (d : und ×3) ;
- DK (d/k) : SIG, HRT (k : sagck, armoniack p.198, table p.188), ARW ;
- MN (m/n) : HASH (m : mit, im, materi), STAR (m : nemet p.188, machet p.198, uermachet p.190), H (n : brennet, unten, wen) ;
- GQ3 (g/de, pp.202-204) : ARW (mêmes exemples), SGQ3 (σ+7 « de » de la main Q3 : deux « de » p.202, « de di » p.204), G (g en « 2e » :
  coagulir et geus p.198, table p.188) ;
- QQ (q/w) : QQ (q : quer, quinta ×2, p.197), THREE (w : weis, wein, wen).
Remarque notée d'avance : les exemples G, STAR, HRT pris aux pp.188, 190, 198 sont d'une encre plus pâle (p.188, p.190) ou d'une autre
page ; biais possible contre ces formes sur l'aspect seul. Une réponse est lue sur la forme, pas sur la couleur.
Options texte du noyau : aucune / autre forme ; impossible à distinguer ; illisible ; pas un signe (tache, trait) ; remarque libre.
Contrôles cachés (4), présentés comme les autres, sens certain : K1 = d de « und » p.197 L04 (DG) ; K2 = d de « und » p.194 L13 (DK) ;
K3 = m de « morgens » p.194 L13 (MN) ; K4 = q de « quinta » p.197 L01 (QQ).

| code | lieu | forme attendue (lecture PR) | ce que change la réponse |
|---|---|---|---|
| A1 | p.194 L03, o[de]r | SG | SG → « oder » sûr (+1) ; ARW → reste restitué, glissement (a) non confirmé ici |
| A2 | p.194 L13, [de]m | SG | SG → « dem » sûr (+1) ; ARW → reste restitué |
| A3 | p.194 L15, aneinan[de]r | SG | SG → sûr (+1) ; ARW → reste restitué |
| A4 | p.194 L19, fur [de]r | SG | SG → « der » sûr (+1) ; ARW → reste restitué |
| A6 | p.194 L23, [?balde] | SG | SG → « balde » sûr (+1) ; ARW → « balge » décodé, reste probable |
| A7 | p.194 L24, er[d]en | SG | SG → « erden » sûr (+1) ; ARW → reste restitué |
| A8, A9 | p.194 L07, L10, [k]olben | HRT | HRT → « kolben » sûr (+1 chacun) ; SIG → « dolben » décodé, reste restitué |
| A10 | p.194 L02, [N]emet | H | H → « nemet » sûr (+1) ; HASH/STAR → reste restitué |
| A11 | p.194 L25, [n]och | H | H → « noch » sûr (+1) ; HASH/STAR → reste restitué |
| A12 | p.194 L08, war[m]e | HASH | HASH ou STAR → « warme » sûr (+1) ; H → « warne » décodé, reste restitué |
| B1, B2, B3, B5 | p.204 [g]iorni, o[g]lio, fle[g]ma, ar[g]ento | ARW | ARW ou G → mot sûr (+1 chacun) ; SGQ3 → reste restitué, glissement (b) non confirmé ici |
| B6 | p.204 L09, [?quaranta] | QQ | QQ → sûr (+1) ; THREE → reste probable |
| B8 | p.204 L23, u[n]tzia | H | H → « untzia » sûr (+1) ; HASH/STAR → reste restitué |
| C1, C2, C6 | p.197 L01, L03, L21 : der, oder, findstu | SG | aucune portion lue aujourd'hui ; SG → appui pour la lecture future de p.197 ; ARW → la lecture devra restituer |
| C4, C5 | p.197 L14, L20 : kolben, erkalten | HRT | idem (SIG/ARW décodés : dolben, ergalten) |

## Ce que la planche peut changer au plus (toutes les cibles confirmées)
- p.194 : sûrs 91 → 102/125 = 0,816 (11 cibles) ; p.204 : 116 → 122/137 = 0,891 (6 cibles) ; ensemble 207 → 224/262 = 0,855.
- « Par le sens » reste 0,989 : la planche ne peut que confirmer (mot → sûr) ou laisser le mot restitué/probable ; elle ne crée aucun clair.
- p.197 : 5 signes d'une page pas encore lue (portion neuve de 620 caractères) ; aucun effet sur les comptes de la PR #1165.
- La clé key_v2 n'est pas en jeu (la mesure pré-enregistrée de la PR reste FAIL quoi qu'il arrive).

## Dépouillement (fixé avant toute réponse)
1. Contrôles d'abord : 2 manqués ou plus → planche non utilisée. 1 manqué → seules les réponses qui CONFIRMENT la lecture de la PR comptent.
2. « forme X » fixe la forme X ; « impossible à distinguer » / « illisible » → reste douteux (pas de changement) ; « aucune / autre forme » et
   « pas un signe » → reste douteux, noté ; les remarques sont des notes, jamais une valeur.
3. Effets écrits d'avance : ceux du tableau, cible par cible. La transcription gelée et la clé ne sont jamais modifiées ; les corrections vont
   dans `reading_p194.md` / `reading_p204.md` (mot restitué → sûr, avec la mention « confirmé par la planche gerlach-p188-0312 ») dans une
   nouvelle paire PR, et les comptes sont refaits.
   Seuil global : si la forme transcrite par l'aveugle (ARW pour A1-A7 et C1, C2, C6 ; SGQ3 pour B1-B5) revient sur la moitié ou plus des
   cibles de son groupe ((a) : 9 cibles ; (b) : 4 cibles), le glissement correspondant est déclaré « non confirmé » : la phrase « known reader
   slips » est retirée du README et des lectures dans la PR suivante, et les mots restitués de ce groupe non ciblés restent restitués.
4. Une seule mesure : pas de seconde planche sur ces cibles.

Graines : ordre des questions 1252312, ordre des options 1252313.
26 questions (22 cibles + 4 contrôles).

## v2 (02/12/2026, avant toute réponse, après contrôle à l'œil des 26 vignettes de la v1 — aucune vignette v1 n'a été montrée ni servie à Brice)
- Aucune cible retirée : les 22 signes sont découpables. B8 est traversé par une ligne de réglure (gardé, déjà noté) ; A10 et A11 touchent la
  réglure verticale de marge (gardés).
- Boîtes corrigées (le signe était coupé) : B1 descendue (le signe était sous la boîte, [662,410,718,452]) ; A8 élargie à droite
  ([1104,877,1146,927], sans toucher le signe suivant) ; C4 élargie à droite ([996,1532,1042,1574]) ; B3 bord gauche rogné pour exclure le
  signe précédent ([1488,815,1530,862]).
- Spécification : `spec-v2.json` (scripts/make_spec.py modifié en conséquence ; spec.json v1 inchangé) ; hachés dans
  REGLE-SELECTION-v2.sha256. 26 questions (22 cibles + 4 contrôles). Dépouillement et « ce que la planche peut changer » inchangés.
