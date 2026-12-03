# D5 — notes de lecture à l'aveugle (étape 1)

Les sources lues sont `aveugle/D5/img01-03.jpg`, la table K2 (`aveugle/K2/Puebla1.jpg`) et `pilote/K1-REGLES.md`, et rien d'autre. Les recadrages sont dans `work/D5/` sur [local disk] :
- `s{img}_{L|R}_{nn}.png` : bandes de 4 lignes ;
- `doute_Dnn.png` : un recadrage par doute ;
- `z3_*.png` : agrandissements.

Les lectures brutes et le script qui fabrique le TSV y sont aussi : `raw1-3.txt`, `build.py`.

## 1. Comptes

| | sûr | probable | restitué | irrésolu | total |
|---|---|---|---|---|---|
| num | 294 | 368 | 0 | 2 | 664 |
| signe (mots) | 288 | 22 | 0 | 13 | 323 |
| nul | 2 | 0 | 0 | 0 | 2 |
| clair | 0 | — | — | — | 0 (le clair n'apparaît qu'en suffixe, voir §4) |
| **total** | 584 | 390 | 0 | 15 | **989** |

Par image :
- img01 : 47 lignes, 358 jetons ;
- img02 : 47 lignes, 357 jetons ;
- img03 : 37 lignes, 274 jetons.

Un jeton correspond à un groupe entre deux points. Un mot en signes compte pour un seul jeton, quel que soit son nombre de lettres.

Les mots ou nombres coupés en fin de ligne restent deux jetons. La remarque de chacun donne la valeur ou le mot réunis :
- 23 nombres coupés ; la valeur réunie est reportée sur les deux lignes ;
- 16 mots coupés.

Valeurs les plus fréquentes, toutes « en attente K1v2 » : 1885 (57), 1329 (48), 638 (44), 868 (25), 1390 (21), 1611 (17), 1693 (15), 839 (14).

## 2. Problème principal : les ligatures C

Les images font environ 1 000 px de large. À cette résolution, **la marque suscrite qui distingue CC, CCC et CCCC (o, crochet, point, trait) n'est presque jamais visible.**
- J'ai noté la forme telle que je la vois, « ar » ou « mr » (deux ou trois jambages). La distinction n'est pas stable : la même valeur fréquente apparaît sous les deux formes (« dar/dmr Lxxxbm », « ıVar/ıVmr xx/x », « ıVdmr Lxxxb »).
- **J'ai donc valué ar, mr, dar et dmr comme CCC partout** (statut probable, 341 jetons). Deux raisons :
  - les repères de K1-REGLES (888, 1329, 1390, 1885) correspondent exactement aux formes les plus fréquentes ;
  - avec CCCC, les formes « ηVmr … » donneraient des valeurs supérieures à 2400, hors de la plage de K1.
- Conséquence : **tous les CC et CCCC réels de la lettre sont lus CCC.** Il faut contrôler cela sur une image en haute définition, ou par l'ordre alphabétique quand la table K1v2 sera fournie. C'est le doute D02 ; D03 et D25 en sont des exemples.
- Exception : un point suscrit est visible à l'img01 l.15 (« dṁr xxx/x »).

## 3. Autres problèmes

1. **Préfixes ηV (MM) et ıV (M).** La différence tient au seul crochet initial. Quand j'ai lu ηV devant un D (ce qui donnerait MMD…, hors plage), j'ai retenu ıV, aux img01 l.24 et img02 l.14 et l.31 (doutes D26, D31). Le cas img01 l.10 « ηVar xx/x » (2329) reste ouvert (D04).
2. **η isolé (11 jetons).** Je l'ai typé num = 2, au statut probable. Il peut aussi s'agir du signe η = a (« a » préposition). Voir K2-ecarts A.
3. **C écrit « c ».** Dans 22 nombres, C s'écrit « c » et non « ꝛ » : cLxj, cxxb, ıVcLbη, ηVcbη… Je l'ai valué 100.
4. **Unités.** « im » est lu iiij (img03 l.4, l.19, l.26 ; forme incertaine). L'img03 écrit « lxxxx » pour 90 : ıVdr lxxxxm = 1693 = ıVdr xcm.
5. **L'img03 est d'une autre main**, plus grande et plus nette. Elle écrit « xxix », « xc » et « lxxxx », alors que img01-02 écrivent « xx/x » et « xr ». Elle porte aussi deux barres obliques « / », que j'ai typées nul ou séparateur. Je ne me prononce pas sur son lien avec img01-02.
6. **Lignes.** Elles ont été découpées automatiquement, puis vérifiées par le contenu. Dans les paragraphes serrés (img01 l.28-47), les bandes sont décalées d'environ une ligne : la numérotation suit le manuscrit, pas les bandes.
7. **Hors chiffre, non transcrit en jetons.** Il s'agit des cotes et foliotations modernes et du tampon. À l'img01 : « T.c.Y.2 », « & 609 », « PR 52-118 », « 139 », « 619 », un paraphe en haut et le tampon de l'Archivo General de Simancas. À l'img03 : « T.c.Y.2 », « 6201 » et le tampon.
8. **Mots en signes.** La lecture suit la table K2 et les variantes listées dans `K2-ecarts.md` (η, lz, k, 5, Λ…). Pour **f et g**, le choix de la valeur dépend du mot ; c'est l'endroit où la lecture est la plus guidée par le sens (K2-ecarts B1). Les mots notés « sûr » se lisent entièrement en espagnol du XVe siècle sous ces règles.

## 4. Suffixes collés aux nombres (forme vue « nombre +x »)

| Suffixe | Nombre |
|---|---|
| ʃ (pluriel ?) | 20 |
| a | 12 |
| L | 7 |
| lo (clair) | 4 |
| aʃ | 2 |
| e | 2 |
| o | 2 |
| e9 | 2 |
| ꝫ | 2 |
| ando (clair) | 1 |
| amos (clair) | 1 |
| ado (clair) | 1 |
| n | 1 |
| Ꝩ | 1 |

Les terminaisons en clair (ıVd/x + ando, dr xxη + amos, ıVxx + ado) montrent que le scripteur fléchit les mots du code par un suffixe écrit en clair. Je n'ai pas cherché à lire les mots des nombres.

## 5. Irrésolus (15)

| Image | Ligne | Forme |
|---|---|---|
| img01 | 23 | ŧ59Λ |
| img01 | 26 | ʃt9bR |
| img01 | 33 | ŦlzŦoVebPшh |
| img01 | 44 | ʃtꝨlzbŦ |
| img01 | 44 | V46Ꝩ#шa46N46 |
| img01 | 47 | d/eʃ |
| img02 | 20 | 46ꝨsMŦ |
| img02 | 27 | ꝑoNe |
| img02 | 30 | eꝨVΛʃ46tbŦ |
| img02 | 31 | шλŦ |
| img02 | 32 | blzαg9 |
| img02 | 42 | ʃhobR |
| img03 | 27 | cʃ |
| img03 | 30 | ŦtʃkdR |
| img03 | 36 | ŦtʃkdR |

Le détail des 40 doutes principaux est dans `doutes.tsv`.

---

# Étape 2 — décodage par K1v2 (clé gelée)

Fichiers ouverts en plus des précédents : `pilote/K1v2/K1-entrees.tsv` et `K1v2/part-*-NOTES.md`. Dans `transcription.tsv`, la colonne `valeur` donne maintenant « nombre → mot K1v2 ». La remarque liste les candidats écartés.

## Méthode
- **Ligatures ar / mr / dar / dmr** (341 jetons). J'ai calculé pour chacune les candidats CC, CCC et CCCC ; avec un préfixe ηV, j'y ai ajouté la variante ıV. Le choix s'est fait ainsi :
  - priorité à un mot-outil qui fait suite avec ses voisins : y, que, la, en, el, con, como, los… ;
  - 25 choix manuels, quand un autre candidat se lit mieux avec les voisins (`overrides.json` dans `work/D5`). Exemples : liga (1410), luego (1450), manera (1480), rrazon (1927), el archiduque (902), vez (2303), carta (419), embaxador (975), poder (1787), çifras (467), casar (424), enbiar (983).
- **Statut.** Aucune marque suscrite n'est visible à cette résolution. Toute ligature reste donc au mieux {probable}, sans exception. Un nombre est **sûr** seulement si trois conditions sont réunies : forme sans ligature, forme sûre, mot K1v2 sûr.
- **Statut ‹irrésolu›.** Il s'applique quand le mot de K1v2 est irrésolu, ou quand aucun candidat ne fait suite avec les voisins. Cela concerne surtout des valeurs très fréquentes qui ne se lisent nulle part :
  - 2135 « soberuiamente » (×11) ;
  - 1693 « otorgamiento » (×15) ;
  - 1612 « no basta solamente ayuda » (×7) ;
  - 2357 « digo » (×10) ;
  - 1157 « estara (?) » ;
  - 1100 « escuchar (?) ».

  Ce sont très probablement des **erreurs de lecture des unités ou du préfixe** à l'étape 1 (doutes D17 à D20). Je ne les ai pas corrigées par le sens.
- **η isolés.** K1v2 donne 2 = « a » (probable) et le signe η vaut aussi a : ils sont lus {a}.

## Comptes, étape 2

| | sûr | probable | irrésolu |
|---|---|---|---|
| num | 143 | 357 | 164 |
| signe | 288 | 22 | 13 |
| nul | 2 | — | — |

**`lecture.txt`.** Hors {…}, […] et ‹…›, il compte environ **439 mots sûrs**. On y trouve 373 unités {probables} et 171 ‹irrésolues›.
- Les gloses de K1v2 de plusieurs mots (« otro o otros en singular o plural », « ninguna cosa »…) comptent pour plusieurs mots.
- Aucun mot n'est [restitué].

## Problèmes
1. **La lecture reste discontinue.** On suit quelques passages, par exemple :
   - « y bos la embiamos con … despachada » ;
   - « mirar con la atencion que la inportancia de negocio requiere » ;
   - « fasta que ueamos en que … lo de escocia » ;
   - « la dispensacion ser obtenida » ;
   - « de tan buenos(+a) gana » ;
   - « que el rey de françia se haia de dexar de sus fantasias y empresas » ;
   - « buenos efectos resultaran del lo en beneficio ».

   Ailleurs, les erreurs de chiffres (unités, préfixe ηV/ıV) cassent la suite.
2. **img01 l.15 : le choix contredit le point suscrit.** « dṁr xxx/x » porte un point suscrit (CCC = 839, « dixome »), mais j'ai retenu 939 « el » par la syntaxe (doute D02).
3. **Nombres coupés en fin de ligne.** Je ne leur ai pas calculé d'alternatives CC/CCC/CCCC : la valeur réunie a été gardée telle quelle, sauf img02 l.37-38 (D15).
4. **Il faut relire en haute définition.** C'est le préalable à toute amélioration : les marques des ligatures C et les unités (b / bj / bη, xη / xj, xxxb) ne sont pas lisibles sur ces images.
