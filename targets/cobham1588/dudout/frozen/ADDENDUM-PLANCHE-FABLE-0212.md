# Addendum — dépouillement de la planche cobham-fable-0212 (Brice, 02/12/2026 22:35:03 UTC = 23:35 CET)
2e mesure distincte (après relecture Fable), jamais fusionnée avec cobham-0212 (`ADDENDUM-PLANCHE-0212.md`, non réécrit).
Réponses : `_planches-reponses/reponses-cobham-fable-0212.json` (sha256 7a7c20eb9955ba7ed9fde708613131308d3bd82a847a321c67aac7ba7dd13c0d).
Clé privée : SPOF_2 `planches-prive/cobham-fable-0212/cle-PRIVEE-cobham-fable-0212.json`.
Règle : `planche-fable-0212/REGLE-SELECTION.md` v2, sha256 ca6df0ed392dc88ee95eb733ceea320f0461ebf13d2591ebe5ae4ba07faa9346 — **vérifié identique** (ainsi que spec-v2.json et les 3 scripts) à `REGLE-SELECTION-v2.sha256` ; horodatage freetsa du manifeste : 22:30:53 GMT, antérieur aux réponses (22:35:03 UTC).
Transcriptions gelées non modifiées (`R849[256]_chiffre.tsv`, passes : shasum -c OK). NB (préexistant, sans lien avec cette planche) : `LECTURE-R849[256].md` ne correspondent plus à leur `.sha256` du 13/11 ; les versions hachées sont gardées à part (`.v1-hachee`, `.hachee`) pour R8495/R8496.
Dépouillement mécanique : choix → `formes[choix]['forme']` de la clé privée ; effets = ceux écrits d'avance, rien au-delà ; remarques = indices, jamais une valeur.

## Contrôles : 1/2 → seules les réponses qui CONFIRMENT la lecture gelée comptent
| q | code | attendu | réponse | résultat |
|---|---|---|---|---|
| q02 | K2 (R8495 R10 *there*, 7) | forme 2 = 7 | forme 2 = G_7 | réussi |
| q03 | K1 (R8495 l. 11, t de « to » du clair) | forme 1 = t du clair | aucune / autre forme (remarque « f ») | **manqué** |

Seuil (§ Contrôles cachés) : 1 manqué → « seules les réponses qui CONFIRMENT la lecture gelée actuelle comptent (R07P B, R14 d, E14 r ; E24b reste `{I|E}` ; rien ne passe à {letters}) ».
Note sur K1 (indice, sans effet) : la règle v2 signalait d'avance « un trait pâle du clair de la ligne au-dessus passe dans le cadre ». Un t de secrétaire prolongé vers le haut par ce trait ressemble à un f ; c'est l'explication probable du « f ». Le contexte (« are returned to Dunkergh ») n'admet pas un f (« fo Dunkergh » n'est pas un mot). Le contrôle reste manqué : la règle ne se corrige pas après coup.

## Cibles
| q | code | réponse → forme | lecture gelée | confirme ? | effet |
|---|---|---|---|---|---|
| q05 | R07P (tiret « B » seul) | forme 2 = S_pied (bout du pied d'un E) ; remarque « n'est pas un caractère mais le bout d'un autre » | S_B | non | aucun (ne compte pas) ; R07 reste ‹irrésolu› |
| q06 | R07E (E + tiret) | forme 2 = S_E | S_E | oui | aucun effet propre (l'effet {letters} exige R07P = pied, qui ne compte pas) |
| q04 | R14 pos 1 | aucune / autre forme ; remarque « 6barré ou f raturé » | S_d | non (indécis) | indécidable |
| q07 | E14 (2e lettre de « or ») | forme 3 = G_G (Γ) | G_r | non | aucun (ne compte pas) ; R8492 inchangé |
| q01 | E24b (⅃) | forme 2 = G_I (I) | `{I|E}` (G_I) | — | la règle fixe « E24b reste `{I|E}` » avec 1 contrôle manqué |

**Effets appliqués : aucun.** R8495 reste **12/38 = 32 %** ; R8492 reste **20/55 = 36 %** ; R8496 inchangé (26/32 = 81 %). Toutes les lettres restent *read in part*.
**R07 = {letters} n'est PAS confirmé** par cette planche : rien à Daniel sur R07 (effet 1, dernier cas ; règle § effets 6).
Une seule mesure : pas de 3e planche sur ces positions (règle).

## Ce que les réponses auraient donné avec 2/2 contrôles (information, NON appliqué)
- R07P pied + R07E E = premier cas de l'effet 1 → {letters}, R8495 13/38 = 34 %, verdict #1140 R07 « lui ».
- E14 Γ → `O Γ L I u 7 V` = {deliver} probable, R8492 21/55 = 38 %, verdict « ni nous ni prabal ».
- E24b I → « nous » ({I|E} tranché I), {France} probable, compte inchangé.
- R14 indécis → indécidable.

## Remarques de Brice (indices, non comptés)
- **q05 R07P** « n'est pas un caractère mais le bout d'un autre » : **concorde** avec l'option choisie (forme 2, bout du pied d'un E) et va dans le sens de Fable/prabal (le tiret n'est pas un B). Même sens que sa remarque sur T04 de cobham-0212 (« forme 1 de la question 2 » = E). Deux indices concordants, mais aucun ne compte selon les règles.
- **q04 R14** « 6barré ou f raturé » : Brice voit un f, peut-être barré/raturé.
  - Un **f du clair** ne convient pas : le clair dit « of late there are too ‹R14› from » ; un f en tête du groupe donnerait « fo… », sans mot ; le « from » qui suit est déjà écrit à sa place.
  - Un **signe raturé** est plausible : faux départ du scribe (amorce de clair biffée avant de passer au chiffre). Conséquence possible : pos 1 hors du chiffre, mot `O A n N L I {+|X}`, toujours ‹irrésolu› ; ni « d » (nous) ni « t de to » (prabal) ne seraient confirmés.
  - « **6 barré** » : notre `d` est noté « б (boucle basse + hampe recourbée) » (`R8495_chiffre.tsv`, R14) ; un 6 est donc la forme même de notre d. Une barre peut venir du trait de liaison vers le signe suivant. Cette lecture irait vers « d » (nous).
  - Rien n'est appliqué ; compte inchangé dans tous les cas (R14 n'a aucun effet sur le compte).
- **q03 K1** « f » : voir la note du contrôle ci-dessus (artefact signalé d'avance, contexte incompatible avec f).

## Pour Daniel
Rien sur R07 : la planche n'a pas confirmé {letters} (1 contrôle sur 2 manqué → seules les confirmations de notre transcription comptent). Aucun commentaire posté sur #1140.
