# Règle de sélection — planche « nevers1593-2811 » (105-nevers1593), 28/11/2026, écrite AVANT les vignettes

Demande de Brice (28/11 soir) : autres planches aveugles ; cible 1 = `nevers1593` (LISTE ameliorations-2026-11-28, n° 64 ;
clé Nevers n° 46 recouvrée, identifiée par Satoshi Tomokiyo ; dépôt de Daniel, clone lecture seule origin/main 43e3b1bcfd,
rien commité). Antériorité : aucune planche existante (grep du slug dans PLANCHES/, _planches-tel/, SUIVI-PLANCHES-PISTES-2511.md).
Noyau `PLANCHES/_outils/planche_core.py` v2 tel quel (sha256 0c605bc9…). Rien posté, rien poussé, aucun mail, aucun navigateur.

**Images** : Gallica, publiques. fr. 3986 f. 168 = btv1b9060631k f332 (4948×6958) ; fr. 3985 f. 209 = btv1b90606498 f419
(4726×6530). Le serveur openapi.bnf.fr réduit `max` de moitié : pleine résolution reconstituée par tuiles IIIF 1000×1000 (curl),
`f168-full.png` (sha256 49808ecf…), `f209-full.png` (332c5a42…), sur SPOF_2 `planches-pistes-2511/nevers1593/source/` seulement.
**fr. 3983 f. 13r non utilisé** (portion réservée de la mesure #1023, grillée) ; fr. 3983 en général non utilisé.

## Ce qui bloque et ce qu'une planche peut faire
Profil : f. 209 et f. 168 « decoded, not read » (0 % lu selon la règle de Daniel). Les passages brouillés tiennent aux
figures confusables du copiste (1/7, 0/8, 3/5, 2/9, et le 1 proche du 5 « ſ » sur f. 209). La planche ne lit pas :
elle demande seulement quelle forme de figure est écrite à 6 endroits où la lecture dépend d'une figure.
**Elle ne peut pas, à elle seule, faire passer une des deux lettres à 95 %** (f. 168 : 272 groupes, environ la moitié des
phrases tiennent) : gain maximal = 6 groupes tranchés (au plus 4 mots).

## Planche-contact (faite avant ce hachage)
`scripts/contact.py` (×2,5). Corrigés avant hachage : U1 (le « 1 » courbe de « 13 » au passage 2 remplacé par celui de
« 58 13 55 »), z2 (prenait la jonction 4-0), K1 (prenait le 9 voisin ; remplacé par le 7 de « 65 79 » l. 3), F2, F3.
Les autres cadres : une seule figure nette.

## Cibles (6)
| code | lieu | options | effet si concluant |
|---|---|---|---|
| T1 | f.168 l.2, figure seule après 82̄ (« 82̄ ? 69 2 », non lu) | 1 · 7 · 9 | fixe la figure ; nouvel essai de lecture du groupe (aucun mot garanti) |
| T2 | f.168 l.3, 2e figure de 27̄ (« 27̄ 36̄ ») | 7 · 9 · 1 | 9 → 29̄ « ou » : « ou non » lu sans supposer de faute ; 7 → faute du copiste confirmée |
| T3 | f.168 l.5, 2e figure de « 10 » après 74̄ (non lu) | 0 · 8 | 8 → 18 = s ; 0 → reste « 10 » (série renvoie), non lu |
| T4 | f.168 l.7, figure après 5 dans « 74 80 40 26 5? 54 63 1 » | 1 · 7 · 9 | 7 → 57 = n : « a Gondi » lu ; 1 → reste 51, non lu |
| T5 | f.209 passage 2, 2e figure de « 61 » (« a[l]last ») | 1 · 5 · 7 | 5 → 65 = l : « alast » sans faute supposée |
| T6 | f.209 passage 3, 2e figure de « 11 » (« volonté ») | 1 · 5 · 7 | 5 → 15 = u : « volonté » sans faute supposée |

## Contrôles cachés (3), figures nettes des mêmes pages
| code | cadre | attendu | options |
|---|---|---|---|
| K1 | 7 de « 65 79 27̄ » (f.168 l.3) | 7 | 7 · 1 · 9 |
| K2 | 0 de 70̈ (f.168 l.7) | 0 | 0 · 8 |
| K3 | 5 de « 58 57 » (f.209 passage 3) | 5 | 5 · 1 · 7 |
Exemples f.168 : 1 = u1 (« 17 » l.5), u2 (1 final l.7) ; 7 = s1 (« 57 17 » l.5), s2 (74 l.7) ; 9 = n1 (79 l.5) ;
0 = z1 (80 l.7), z2 (40 l.7) ; 8 = h1 (l.7), h2 (58 l.3). Exemples f.209 : 1 = U1 ; 5 = F1 (85̄), F2 (58), F3 (55) ;
7 = S1 (57), S2 (77). Coordonnées : `scripts/boxes.py` (haché ci-dessous). Graines : 28141 / 28142.
Référence d'équilibre des cibles : T1 1, T2 9, T3 8, T4 1, T5 5, T6 1 (sans effet sur le sens).

## Critères (écrits avant toute réponse)
1. Contrôles 3/3, sinon rien n'est appliqué. 2. Concluante = une forme, sans remarque contraire ; « aucune », « illisible »,
   « pas un signe » = non concluante.
3. Une réponse concluante est notée comme lecture humaine aveugle d'une figure ; la transcription corrigée est décodée avec
   key46 telle quelle ; un mot ne passe en « lu » que si la phrase se construit (test de Lasry) ; sinon il reste ‹…›.
4. Rien n'est poussé ni posté ; proposition éventuelle à Daniel en anglais, préparée seulement.

## Page
Sortie `reponses-nevers1593-2811.json` ; copies `_planches-tel/105-nevers1593.html`, `_planches-serve/nevers1593-2811/planche.html`.
Clé privée : SPOF_2 `planches-pistes-2511/nevers1593/prive/cle-PRIVEE.json`.
