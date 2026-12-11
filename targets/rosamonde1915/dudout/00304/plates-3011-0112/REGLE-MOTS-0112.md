# Règle — page de relecture « rosamonde-mots-0112 » (lecture libre de groupes entiers), 01/12/2026

Écrite et hachée (REGLE-MOTS-0112.sha256) AVANT la construction des images et de la page. Claude Opus 5.5 (sous-agent, fil 🔓).
Demande de Brice (01/12 ~00:20), qui remplace pour ce cas la consigne « lettre par lettre » : « fais-moi lire en entier la partie avec un
décalage, je te fais une lecture complète de la ligne et je te dis en commentaire si je vois qqch » + « fais-moi relire en entier les mots
incertains, mot par mot, pas caractère par caractère, ça te donnera d'autres lectures probables ».

## Format
- Une question par écran (téléphone), boutons précédente / suivante, compteur, réponses gardées dans le navigateur, export JSON
  `reponses-rosamonde-mots-0112.json` = {planche, date, reponses{qNN:{lecture, remarque}}, remarque_generale} (mécanisme d'export repris de
  rosamonde-grande-3011 : téléchargement + presse-papiers + zone de secours).
- Chaque question : le groupe entier encadré en rouge, **net**, avec ses voisins visibles (au moins la ligne au-dessus et au-dessous quand elle
  existe), et un agrandissement du groupe seul. Champ « transcris le groupe lettre à lettre » + champ remarque.
- Q1 : f. 1 (n° 00304, JACAR B03050087500 image 0160, moitié droite) **ligne 6 entière** (G14, G15, G16) avec la fin de la ligne 5 (G13), où se
  trouve le décalage ; champ « transcris la ligne lettre à lettre, groupes séparés par des espaces » + remarque.
- **À l'aveugle** : la page n'affiche jamais notre transcription, nos lectures, nos candidats, le clair attendu, la clé ni le nombre de lettres
  attendu. Seuls figurent : la pièce (date, feuillet), le numéro de groupe et l'image. Pas de contrôles (lecture libre).

## Groupes posés (ordre fixe ci-dessous ; boîtes posées à l'œil sur l'image, corrigées si besoin après vérification, écarts au HANDOFF)
| q | pièce | groupe | pourquoi |
|---|---|---|---|
| q01 | 00304 f. 1 | G13 fin + ligne 6 (G14–G16) | décalage : G14 à 11 signes ; 8 fenêtres ‹irrésolues› |
| q02 | 00304 f. 1 | G2 (ouverture, après G1) | {之}{妹} : « sc » non CV |
| q03 | 00304 f. 1 | G4 | ‹jnqa› (迫 probable, avenant) |
| q04 | 00304 f. 2 | G1 | [u] absent (yo[u]) |
| q05 | 00304 f. 2 | G3 | ‹irrésolu› |
| q06 | 00304 f. 2 | G13 | q pour p (hel[p]) |
| q07 | 00304 f. 2 | G15 | [t] fondu (consult [t]o) |
| q08 | 00304 f. 2 | G16 | q pour p ([p]lan) |
| q09 | 00304 f. 2 | G18 | ‹irrésolu› |
| q10 | 00304 f. 3 | G1 | q pour p (Ja[p]an) |
| q11 | 25/2/1915 | G1 | de[?]t (devout / deepest) |
| q12 | 25/2/1915 | G8 | « throw of[f] … » ‹irrésolu› |
| q13 | 9/3/1915 | G7 | milieu |
| q14 | 9/3/1915 | G8 | milieu |
| q15 | 9/3/1915 | G12 | milieu |
| q16 | 9/3/1915 | G13 | milieu |
| q17 | 9/3/1915 | G14 | milieu |
| q18 | 7/7/1915 | G1 | « …xa » |

## Jugement des réponses (fixé ici, avant la page)
1. Les réponses sont classées **« lecture du relecteur (transcription libre) »**. Elles ne valent pas réponse de planche à choix et ne sont pas
   validées par des contrôles.
2. Chaque transcription est décodée avec la **clé réciproque inchangée** (`key-rosamonde.json`) ou la **table `laisaosang1915` inchangée**
   (f. 1, fenêtres de 4 lettres ; découpage recalculé seulement si la transcription change le nombre de signes, et dit).
3. Un mot (ou un caractère) monte au plus en **{probable}**, et seulement s'il donne un mot (caractère) **cohérent** sous la clé/table inchangée ;
   jamais en sûr par cette seule page. Convention « q pour p » applicable là où elle est attestée (formulaires de Tokyo), dite à chaque usage.
4. Une transcription qui ne donne pas de mot cohérent est notée à titre d'information ; la lecture antérieure garde son statut.
5. Les remarques sont des informations ; une remarque qui propose une lettre n'est une lecture que si elle est écrite dans le champ « transcris ».
6. Aucune valeur tirée du seul sens n'est promue. Clé et table inchangées. Rien sur juin 1917. Rien publié : résultat consigné dans
   RESULTAT.md (rosamonde-grande-3011) et signalé à l'agent de publication.

## Images
Privées (JACAR, SPOF_2). Recadrages construits sur SPOF_2 (`mots-0112/build/`), page servie uniquement sur le serveur LAN local
(`_planches-serve/rosamonde-mots-0112/planche.html`), jamais publiée.
