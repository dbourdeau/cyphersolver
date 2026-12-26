# Protocole : lecture aveugle des signes ambigus, harley1582r8505, ff. 264r-264v

Écrit et haché le 24/12/2026, avant toute réponse. Source : dépôt cyphersolver, origin/main f363a9c6155.
Images : DECODE R8010, P3 et P4 (copies locales, usage privé). Rien de `aveugle/` ne doit être publié.

## 1. Question
Pour chaque mot dont la lecture tient au choix entre deux formes proches, la forme vue sur l'image, sans clé, mot ni imprimé, est-elle celle que demande l'imprimé de 1824 ?

## 2. Compte de départ
- 663 mots de chiffre. `reading_264.md` en imprime 630 comme sûrs, le compte strict du dépôt en retient 590 (89 %) : l'écart vient d'environ 40 mots non revus sur l'image.
- Le dépôt **ne nomme pas ces 40 mots**. On teste donc tous les mots dont un signe porte un doute écrit dans la transcription ou une forme changée sans contrôle consigné : **78 mots en cause**, dont 75 testables et 3 exclus.
- Un mot testé ne compte plus que s'il est gagné ici, même s'il faisait partie des 590.
- Base : 630 − 78 = **552**. 95 % demande 630 (630/663 = 95,02 % ; 629 = 94,87 %), donc **78 gains**.
- 75 mots en cause ne peuvent pas suffire (plafond 627, soit 94,57 %). S'y ajoutent **10 mots de marge**, aujourd'hui des trous, qu'une lecture d'image peut combler. Plafond : 637/663 = 96,08 %. Il faut 78 mots gagnés sur 85 ; au plus 7 échecs.

Mots de marge, fixés d'avance : establi[s] 2.5, [n]e 2.24, desseings 3.5, [c]este 3.22, armee 3.32, quand et france 3.37, despende et eu[x] 3.43, et 3.46 « que {les} » lu « qu'ele a » (deux mots avant, deux mots après : +1). Pour [c]este, le signe est sur l'image mais manque dans la transcription.

## 3. Exclus, comptés non gagnés
- tenoit 3.11 : le point isolé n'a pas été retrouvé à sa place, repérage incertain.
- laissee et traitee 3.39 : la forme du dernier signe (barre seule) est claire, le doute porte sur sa **valeur** (e ou s). Une lecture de forme ne peut pas trancher.

## 4. Épreuve
- 287 vignettes en ordre mélangé, à noms opaques : 99 signes en cause, 11 signes de marge, 177 contrôles. 11 planches de référence, lettres tirées au sort. Références et contrôles sont des occurrences distinctes.
- Contrôles et références : signes sans doute noté dans la transcription. Exceptions de fait : la forme F (deux traits d'un même côté) n'est attestée que dans « executé » 2.9, « ‹exices› » 3.1 et « ‹pernumieuq› » 3.5 ; seule sa forme est sûre. La « barre seule » de P01 est un choix offert sans contrôle.
- Lecture forcée parmi les lettres de la planche, `ILLISIBLE` permis. Une seule passe, par un agent neuf qui n'ouvre que `aveugle/`. Réponses incomplètes ou non permises : le script s'arrête, seules les lignes fautives sont redemandées, sans rien révéler.

## 5. Règles de décision
1. **Paire** = forme attendue et forme concurrente (`CORRIGE.tsv`). Elle passe si les contrôles des deux classes réunies sont exacts à **>= 0,95**, avec au moins 8 contrôles et au moins 2 par classe. Un `ILLISIBLE` ou une lettre tierce est une erreur. Aucune paire n'a 20 contrôles : le seuil exige donc zéro erreur.
2. **Signe gagné** : lettre lue = lettre attendue, et la paire passe.
3. **Mot gagné** : tous ses signes testés sont gagnés.
4. **Signe lu contre** l'imprimé (toute autre lettre) : le mot est retiré, même si la paire échoue.
5. **Illisible** ou paire en échec : le mot n'est pas gagné, il devient un trou.
6. Mots de marge : mêmes règles ; un mot non gagné reste un trou.
7. Total = 552 + mots en cause gagnés + mots de marge gagnés. Pas de seconde passe, pas de retrait de contrôle, pas de changement de seuil après ouverture des réponses. Tout écart est publié tel quel.

Dépouillement : `python3 -I depouille.py` (lit `CORRIGE.tsv`, `aveugle/A_LIRE.tsv`, `aveugle/REPONSES.tsv`, n'écrit rien). Éprouvé seulement sur des réponses synthétiques tirées du corrigé (`work/SYNTHETIQUE_*.tsv`).

## 6. Limites déclarées
- Le préparateur connaissait l'imprimé et la clé, a vu les images et a choisi les cadrages. Il n'a fait passer aucune lecture, mais les mots de marge ont été retenus parce que la forme lui paraissait lisible.
- Les contrôles ont été choisis nets et bien cadrés ; ils peuvent être plus faciles que les cibles.
- 8 contrôles sans erreur ne garantissent qu'environ 69 % d'exactitude (borne basse à 95 %). Paires les plus faibles : F/c, Om/Usq, w/wT, PiG/cy, Br/Pi, Gm/Kg, Pi/Tu.
- L'épreuve porte sur la forme, non sur la valeur de la clé. Elle dit que le signe demandé par l'imprimé est bien là, pas que l'imprimé est indépendant de la lecture.
- L'aveugle repose sur la discipline du lecteur : le corrigé est dans le dossier parent.
