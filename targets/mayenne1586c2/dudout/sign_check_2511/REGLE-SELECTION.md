# Règle de sélection — planche « mayenne1586c2-2511 », écrite AVANT les vignettes de la planche (25/11/2026)

Cible : `mayenne1586c2` chez Daniel (Cipher-2 de Mayenne-Forget, 1586). Document visé : BnF fr. 15573 f. 120r-v
(Gallica btv1b90618780, vues 246 = R et 247 = V, publiques ; `../images/f246.jpg`, `../images/f247.jpg`, SHA256SUMS).
État : « decoded, not read », 90,0 % de lettres par la règle des 95 % (1 335 sûres + 9 probables sur 1 493), après notre
tour d'image du 12/11 (PR #436, mergée). Issues #46, #49, #51 (Burford, Harumi-Matsuba) : fermées le 22/10, rien de
tranché sur les formes du f. 120. Aucune PR/issue ouverte « mayenne1586c2 » le 25/11. Dépôt de Daniel : origin/main,
dernier changement de la cible 84f64768f6 (12/11).
Coordonnées des cadres (pixels pleine résolution de R ou V) : `scripts/items.json` (gelé avec cette règle). Les cadres
ont été vérifiés sur une planche-contact de repérage AVANT ce hachage (pct, 2o, n, pi, T8, K2, K3, lambda recalés).

## Pourquoi
Notre DOUTES.md (12/11) liste 14 doutes de forme ; on garde ceux dont la forme change un mot ou confirme un mot compté.
Nouveau (25/11, sur l'image) : le signe r c09 #15, transcrit r (= e) par Harumi-Matsuba et par nous, est souligné comme le
v̲ de r c15 #21 et se trouve dans la même suite « v̲ 6 ʒ. ɛ. » : « qu'un [comme]ndement » au lieu de « [?qu'une n de ment] ».
De même r c30 #1 et r c31 #6 ont la même forme (δ à tête plate) : 6b (= f) donnerait « fort particulierement » et
« des finances ».

## Questions (9) — une forme encadrée ; options = formes nettes prises ailleurs dans la lettre
| code | lieu | transcrit | options (formes) | ce que change la réponse |
|---|---|---|---|---|
| T1 | r c09 #15 | r | vbar · r | vbar → « qu'un [comme]ndement » : 12 lettres non lues → 10 sûres + 5 probables ; vbar = comme sur 3 lieux (r c15 passe de restauré à probable, +5) ; r → rien |
| T2 | r c27 #1 | vbar | r · vbar | vbar → « {comme} un corps » tenu (probable) ; r → « e un corps », trou (−5) |
| T3 | r c28 #7 | w2 | w · w2 · tt | w2 → « il m'est tombé » tenu ; w (est) → « est m'est », trou (−2) ; tt → à examiner |
| T4 | r c28 #19 | tt | w2 · tt · w | tt → « entre les mains » : {les} probable → sûr ; w2 → « entre il mains », trou |
| T5 | r c30 #1 | 6b | delta · 6b · curlo | 6b (f) → « fort particulierement » : +4 sûres ; delta / curlo → trou maintenu |
| T6 | r c31 #6 | curlo | curlo · delta · 6b | 6b (f) → « des finances » : [f] restauré → sûr (+1) ; curlo / delta → trou maintenu |
| T7 | v c03 dernier | lambda | lambda · deltav | deltav (e) → « l[e] tort » : +1 sûre ; lambda → statu quo |
| T8 | v c05 #2 | S | ls · S | S (c) → « au ser[v]ice » tenu ; ls (r) → « serrice », trou (−1) |
| T9 | r c31 #2 | q+ | 9 · q+ | q+ (l) → « spe[ci]alement » tenu ; 9 (d) → trou (−1) |

Exemples des formes (cadres dans items.json) : vbar = r c15 #21 (« [comme]ndement », exemple CROISÉ : seul autre lieu de
cette forme, choisi hors question pour ne pas poser la même forme trois fois) ; r = r c09 #25 (« envoyer ») ;
w2 = r c12 #3 (« il n'en est ») ; w = r c12 #6 (« est encore ») ; tt = r c09 #20 (« pour les ») ; 6b = v c01 #3
(« fondement ») ; delta = r c28 #14 (« tombé ») ; curlo = r c27 #5 (« corps ») ; lambda = r c22 #2 (« dix ») ;
deltav = v c03 avant-dernier δ (« comprendre ») ; S = v c04 #15 (« c'est ») ; ls = v c04 #12 (« rupture ») ;
q+ = r c09 #3 (« qu'il ») ; 9 = r c09 #8 (« doit »). Aucun exemple n'est pris sur un lieu de question.
Deux formes du même code ne sont jamais dans la même question. B (s, Burford) n'a aucun exemple sûr sur le f. 120 :
pas d'option ; « aucune / autre forme » le couvre.

## Contrôles cachés (3), sans sosie parmi les options
| code | lieu | attendu | options |
|---|---|---|---|
| K1 | r c09 #1 (% = et, « Et qu'il ») | pct | ooC · pct · 2o |
| K2 | r c27 #11 (π = b, « debile ») | pi | n · m2 · pi |
| K3 | r c30 #13 (# = r, « particulierement ») | hash | gg · six · hash |
Exemples : pct = r c15 #2 ; ooC = r c09 #7 ; 2o = r c09 #2 ; pi = r c28 #13 ; m2 = r c28 #8 ; n = r c27 #12 ;
gg = r c30 #5 ; six = r c31 #8 ; hash = r c28 #17.
Règle : un contrôle manqué → toutes les réponses tenues pour faibles (second regard avant usage).

## Gain possible et application
Si tout tombe du côté « mot » : ≈ +26 lettres lues (≈ 20 par T1/T2, 4 par T5, 1 + 1 par T6/T7 ; T3, T4, T8, T9
confirment des lettres déjà comptées) → 1 344 + 26 = 1 370 / 1 493 ≈ 91,8 % (avant 90,0 %). Le seuil de 95 % (1 419)
n'est PAS atteignable par les formes : les trous restants sont surtout des signes de code sans valeur (E, 15, .u., 4d,
thb, 7, Sbar, 30, invTl, ∞, D) et des passages sans sens (r c24-c26). Les réponses s'appliquent à la transcription
(signes), avec gel SHA-256 avant tout re-décodage ; « aucune / impossible / illisible » = rien ne change ; une réponse
contraire à la transcription actuelle fait baisser le compte comme indiqué ci-dessus.
