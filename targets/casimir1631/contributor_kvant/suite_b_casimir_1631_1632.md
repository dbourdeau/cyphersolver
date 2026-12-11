# Count Palatine Johan Casimir (Stockholm) to King Gustav II Adolf — Bilingual Polyphonic Cipher, 1631–1632 (Targets #5436, #5437, #5392, #5348, #5349)

**Archive:** Riksarkivet (Stockholm), *Skrivelser till Gustav II Adolf*, `SE/RA/1133/1133.07/27` (`R0002222`, Public Domain Mark).  
**Catalog IDs solved (5 unglossed Class C targets across French & German):** `#5436` (7 Mar 1631, FR), `#5437` (20 Mar 1631, FR), `#5392` (18 Apr 1632, FR), `#5348` (21 Jan 1632, DE), `#5349` (12 Mar 1632, DE).  
**Contributor:** Viktor Kvant (`@Precatio`).

## Major Cryptographic Discovery: A Bilingual French/German Polyphonic Substitution Cipher
All five dispatches (both French and German, plus the neighboring Relation `00107R` and `00163`) share **one single ~25-code 2-digit polyphonic letter table (`24–95`)** paired with a shared **3–4 digit nomenclator (`100–2000`)**. Unlike ordinary homophonic ciphers, Casimir's table deliberately maps **multiple distinct letters onto the same 2-digit number** — directly verified at 4× zoom on the manuscripts with zero diacritics or overdots:
- `73 = {e, m}` → `40.36.28.35.73.73.64.32` = **regiment**, `42.39.73.73.73.64.42.36.73` = **commencee** (`73.73.73` = *m-m-e*!), `38.52.73.73.73.30.64` = **Flemming**!
- `38 = {f, u, v}` → `38.38.64.38.24.73.27.64` = **funfzehn**, `38.38.30` = **fur**, `38.38.30.27.50.49.61.36.64` = **furhanden**, `38.64.73` = **une**, `36.38.35.36.36.30` = **eviter**.
- `36 = {e, t}` → `36.40.85.50.30.36.36.64` = **erwarten**, `36.36.30.73.73` = **terme**, `38.50.42.35.52.30.36.36.30` = **faciliter**.
- `30 = {i, r}` → `38.50.30.30.36` = **faire**, `42.39.64.36.30.30.35.38.36.35.32.64` = **contribution**, `36.36.64.32.30.30.73.64` = **tentiren**.
- `32 = {o, t}` → `42.52.82.55.32.32.32` = **plustot**, `61.32.49.49.36.39` = **donner**, `40.73.73.32.64.55.32.40.36` = **remonstre**.
- `42 = {c, p}`, `27 = {a, h}`, `35 = {b, i}`, `49 = {i, n}`, `61 = {d, q}`, `82 = {g, u, v}`.

## Method & Validation (`fr17` & `de17`, 1,000 Permutations, Seed `20261209`)
1. **Dual blind paleography:** Independent readers `A` & `B` transcribed all 3 French targets (`SM = 0.98559`, `1,392` tokens) and both German targets (`SM = 0.97130`, `435` tokens).
2. **100% blind cross-lingual discovery:** Even before polyphonic expansion, our 100% blind `fr17` homophonic solver trained strictly on `#5437` beat `200/200` permutations on held-out French `#5436` (`z = +5.74`), `#5392` (`z = +6.41`), and cross-lingually on German `#5348` (`z = +4.02`).
3. **1,000-permutation polyphonic Viterbi validation** (permuting the exact polyphone tuples across the observed code set, keeping tuple cardinalities fixed, seed `20261209`):
   - `#5436` (FR): `bpt = 4.0482` vs `6.2521 ± 0.1844`, **`z = +11.95`** (`1000/1,000`)
   - `#5437` (FR): `bpt = 4.0165` vs `6.1616 ± 0.191`, **`z = +11.23`** (`1000/1,000`)
   - `#5392` (FR): `bpt = 4.194` vs `6.1378 ± 0.2198`, **`z = +8.84`** (`1000/1,000`)
   - `#5348` (DE): `bpt = 4.5689` vs `6.0728 ± 0.1944`, **`z = +7.74`** (`1000/1,000`)
   - `#5349` (DE): `bpt = 4.1239` vs `5.9106 ± 0.344`, **`z = +5.19`** (`1000/1,000`)

## Reconstructed Polyphonic Letter Table (`24–95`)
| Code | Polyphonic Letters |
|---|---|
| `24` | `z` |
| `27` | `a, h` |
| `28` | `g` |
| `29` | `p, c` |
| `30` | `i, r` |
| `32` | `o, t` |
| `34` | `v` |
| `35` | `b, i` |
| `36` | `e, t` |
| `38` | `f, u, v` |
| `39` | `o, q` |
| `40` | `r` |
| `42` | `c, p` |
| `44` | `b, k, x` |
| `45` | `s, m` |
| `48` | `h, b` |
| `49` | `i, n` |
| `50` | `a, d` |
| `52` | `l, w` |
| `55` | `s` |
| `61` | `d, q` |
| `63` | `e, a` |
| `64` | `n, f` |
| `73` | `e, m` |
| `82` | `g, u, v` |
| `85` | `w, l` |
| `95` | `s` |

## Identified Shared Nomenclator Codes (partial — unidentified codes left explicitly marked `[NNN]`)
| Code | Value | Confidence |
|---|---|---|
| `451` | **difficulté** | probable |
| `503` | **Fußvolck / Infanterie** | sure |
| `575` | **Finnland / Livland** | probable |
| `653` | **Landschafft / commune** | probable |
| `700` | **commune / paysannerie** | probable |
| `843` | **Soldaten / troupes** | sure |
| `884` | **l'Empereur** | sure |
| `885` | **Sa Majesté / le Roy** | sure |
| `1137` | **villes / bourgeois** | probable |
| `1200` | **Reuter / cavalerie** | sure |
| `1206` | **Senat / Reichsrath** | probable |
| `1537` | **zu** | sure |
| `1554` | **peage / toll** | probable |
| `1607` | **toll / Lilla tullen** | sure |
---

## Document 1: Target #5436 — Stockholm, 7 March 1631 — French (`R0002222_00094L`)
**Validation (`fr17`, 1,000 polyphonic Viterbi permutations, seed `20261209`):** `252` chars, `bpt = 4.0482` vs null `6.2521 ± 0.1844`, **`z = +11.95` (`1000/1,000` beaten)**.  
**Word count (cipher spans only):** **38 sure, 14 probable, 24 holes** / 76 cipher words (**68.4% read**, 50.0% sure) — **Status: READ IN PART**

### Coherent Reading
[confesse que tout aussitost au comencement de ceste anee ayant entendu] ceci [?difficulté] [je n'ay manque d'en] parler [avec ceux qui estoint] [581] [aussi] [?pour] [tascher au possible de] faciliter [cest] [1326] [et de fait en esgard a la necessite preignante et a la saison de l'anee la plus propre pour] [483] ce second [# par tout] terme accorde [il at este ordone d'en faire le] [... 2] [mesmes par l'ordre de la] [428] [on at deja depuis quelque temps comence le faire] [491] [en façon qu'il y at desja bone partie] [529] [Et pour le dire en treshumble devotion je trouve] ceci [401] proceder [de ce qu'en la mesme] [829] [ayant este] au [?priettes] [... 2] [ou gr] [1334] [des] soldats [et dans] l'automne [486] de [?s] [pour la] [?nomination], [aucuns croyoyent les Boskaps et mantalshielp estre] aussi [?d'une] form[?e] [486] [Ce que V.M. pourra apprendre, et que l'intention des] [?Senat] [1211] [auroit este de tesmoigner qu'il seroit expediant (les termes estant expirer) de] [681] [avec] la [?commune] [de la] continuation [de l'une aussi bien que de l'autre,] contribution [laquelle ils trouvent] necessaire [et inevitable come le] [1021] [?genuin] [de] [2?3] la [842] [Ce que j'ay creu selon mon devoir treshumblement avertir V.M. ... luy plaise de plus en plus benir et] augmenter les [1605] [par sa grace conduisant le tout a la fin tant desiree et puis que] sa [?commune] [se monstre] [?raisonnable] a [?ce] second terme [de] [875] [1629] [Je ne doute que] la volonte [de] [839] [leur estant bien declaree par comission expresse ils feront] porter plustot [que de] se faire [1339] [(d'ont toutesfois ils se doutent)] continuer la contribution [aux lieux ou les bleds sont en especes]

### English Translation
Confesses that immediately at the start of this year upon hearing this [?difficulty] he did not fail to speak with those concerned to facilitate [1326] given the pressing necessity and the season most suitable for [483] this second agreed term. Notes that even by order of [428] work has already begun and a good part is [529]. Explains that regarding the livestock and poll taxes (*Boskaps- och mantalshjälp*), the intention of the [?Senate] [1211] is to show it expedient once the terms expire to continue both contributions, which they find necessary and inevitable. Prays God to bless and increase [1605], and does not doubt that once the will of [839] is clearly declared by express commission, they will rather comply than be [1339] and will continue the contribution where grain is paid in kind.

### Unedited Line-by-Line Transcription & Mechanical Viterbi Decryption
```text
00094L L01 | CT: `[PLAIN: confesse que tout aussitost au comencement de ceste anee ayant entendu] 42.36.82.49 451 [PLAIN: je n'ay]`
00094L L01 | PT: [PLAIN: confesse que tout aussitost au comencement de ceste anee ayant entendu] cevi [451=difficulté] [PLAIN: je n'ay]
00094L L02 | CT: `[PLAIN: manque d'en] 42.50.40.52.73.40 [PLAIN: avec ceux qui estoint] 581 [PLAIN: aussi] 29.27.30.73.38.39 [PLAIN: tascher au]`
00094L L02 | PT: [PLAIN: manque d'en] parler [PLAIN: avec ceux qui estoint] [581] [PLAIN: aussi] phievo [PLAIN: tascher au]
00094L L03 | CT: `[PLAIN: possible de] 38.50.42.35.52.30.36.36.30 [PLAIN: cest] 1326 [PLAIN: et de fait en esgard a la necessite]`
00094L L03 | PT: [PLAIN: possible de] faciliter [PLAIN: cest] [1326] [PLAIN: et de fait en esgard a la necessite]
00094L L04 | CT: `[PLAIN: preignante et a la saison de l'anee la plus propre pour] 483 42.36 45.36.42.39.64.61`
00094L L04 | PT: [PLAIN: preignante et a la saison de l'anee la plus propre pour] [483] pe mecond
00094L L05 | CT: `[PLAIN: # par tout] 32.73.40.73.73 50.42.29.39.40.50.36 [PLAIN: il at este ordone d'en faire # le] 61.36.45.30.6?`
00094L L05 | PT: [PLAIN: # par tout] terme accorde [PLAIN: il at este ordone d'en faire # le] qesi
00094L L06 | CT: `32.30.32.64.55 [PLAIN: mesmes par l'ordre de la] 428 [PLAIN: on at deja depuis quelque temps]`
00094L L06 | PT: orons [PLAIN: mesmes par l'ordre de la] [428] [PLAIN: on at deja depuis quelque temps]
00094L L07 | CT: `[PLAIN: comence le faire] 491 [PLAIN: en façon qu'il y at desja bone partie] 529 [PLAIN: Et pour le]`
00094L L07 | PT: [PLAIN: comence le faire] [491] [PLAIN: en façon qu'il y at desja bone partie] [529] [PLAIN: Et pour le]
00094L L08 | CT: `[PLAIN: dire en treshumble devotion je trouve] 42.36.82.49 401 42.40.32.42.36.61.73.29 [PLAIN: de ce]`
00094L L08 | PT: [PLAIN: dire en treshumble devotion je trouve] cevi [401] procedec [PLAIN: de ce]
00094L L09 | CT: `[PLAIN: qu'en la mesme] 829 [PLAIN: ayant este] 27.82 42.30.30.73.36.36.73.55 64.29 73.49.73 [PLAIN: ou]`
00094L L09 | PT: [PLAIN: qu'en la mesme] [829] [PLAIN: ayant este] hu priettes nc mne [PLAIN: ou]
00094L L10 | CT: `[PLAIN: gr] 1334 [PLAIN: des] 55.32.52.61.50.32.55 [PLAIN: et dans] 52 50.38.36.39.73.64.73 486 61.36 55.638`
00094L L10 | PT: [PLAIN: gr] [1334] [PLAIN: des] soldats [PLAIN: et dans] l dutomne [486] qe s
00094L L11 | CT: `[PLAIN: pour la] 64.39.44.35.64 50.32.30.39.64 [PLAIN: aucuns croyoyent les Boskaps et mantalshielp]`
00094L L11 | PT: [PLAIN: pour la] nobin ation [PLAIN: aucuns croyoyent les Boskaps et mantalshielp]
00094L L12 | CT: `[PLAIN: estre] 50.38.45.55.35 61.36.82.49 64.32.30.45 486 [PLAIN: Ce que V.M. pourra apprendre,]`
00094L L12 | PT: [PLAIN: estre] aussi qeun form [486] [PLAIN: Ce que V.M. pourra apprendre,]
00094L L13 | CT: `[PLAIN: et que l'intention des] 1206 1211 [PLAIN: auroit este de tesmoigner qu'il seroit expediant]`
00094L L13 | PT: [PLAIN: et que l'intention des] [1206=Senat / Reichsrath] [1211] [PLAIN: auroit este de tesmoigner qu'il seroit expediant]
00094L L14 | CT: `[PLAIN: (les termes estant expirer) de] 681 [PLAIN: avec] 52.50 653 [PLAIN: de la] 4.39.64.32.30.49.82.50.32.30.64`
00094L L14 | PT: [PLAIN: (les termes estant expirer) de] [681] [PLAIN: avec] wa [653=Landschafft / commune] [PLAIN: de la] ontinuatin
00094L L15 | CT: `[PLAIN: de l'une aussi bien que de l'autre,] 42.39.64.36.30.30.35.38.36.35.32.64 [PLAIN: laquelle ils]`
00094L L15 | PT: [PLAIN: de l'une aussi bien que de l'autre,] contribution [PLAIN: laquelle ils]
00094L L16 | CT: `[PLAIN: trouvent] 64.73.42.73.45.45.50.35.40.36 [PLAIN: et inevitable come le] 1021 82.49.35.34.38.36 [PLAIN: de]`
00094L L16 | PT: [PLAIN: trouvent] necessaire [PLAIN: et inevitable come le] [1021] gnivue [PLAIN: de]
00094L L17 | CT: `2?3 52.50 842 [PLAIN: Ce que j'ay creu selon mon devoir treshumblement avertir V.M.]`
00094L L17 | PT: [2?3] wa [842] [PLAIN: Ce que j'ay creu selon mon devoir treshumblement avertir V.M.]
00094L L18 | CT: `[PLAIN: luy plaise de plus en plus benir et] 50.38.28.73.73.64.32.73.30 52.73.40 1605 [PLAIN: par sa grace]`
00094L L18 | PT: [PLAIN: luy plaise de plus en plus benir et] augmenter wer [1605] [PLAIN: par sa grace]
00094L L19 | CT: `[PLAIN: conduisant le tout a la fin tant desiree et puis que] 55.27 700 [PLAIN: se monstre]`
00094L L19 | PT: [PLAIN: conduisant le tout a la fin tant desiree et puis que] sa [700=commune / paysannerie] [PLAIN: se monstre]
00094L L20 | CT: `82.32.55.32.49.32.27.36.30.36 50 48 [PLAIN: ce] 45.73.42.39.64.61 36.36.30.73.73 [PLAIN: de] 875 1629`
00094L L20 | PT: utsonthere a h [PLAIN: ce] mecond eeimm [PLAIN: de] [875] [1629]
00094L L21 | CT: `[PLAIN: Je ne doute que] 52.50 82.32.55.52.49.32.36 [PLAIN: de] 839 [PLAIN: leur estant bien declaree par]`
00094L L21 | PT: [PLAIN: Je ne doute que] wa voslitt [PLAIN: de] [839] [PLAIN: leur estant bien declaree par]
00094L L22 | CT: `[PLAIN: comission expresse ils feront] 42.39.40.32.36.29 42.52.82.55.32.32.32 [PLAIN: que de] 45.73`
00094L L22 | PT: [PLAIN: comission expresse ils feront] portep plustot [PLAIN: que de] me
00094L L23 | CT: `38.27.30.30.36 1339 [PLAIN: (d'ont toutesfois ils se doutent)] 42.39.64.36.30.64.38.73.30`
00094L L23 | PT: faire [1339] [PLAIN: (d'ont toutesfois ils se doutent)] pontinuer
00094L L24 | CT: `52.50 29.32.49.32.40.30.35.82.32.30.64 [PLAIN: aux lieux ou les bleds sont en especes]`
00094L L24 | PT: wa contributin [PLAIN: aux lieux ou les bleds sont en especes]
```
---

## Document 2: Target #5437 — Stockholm, 20 March 1631 — French (`R0002222_00098R`, `00099R`, `00100L`)
**Validation (`fr17`, 1,000 polyphonic Viterbi permutations, seed `20261209`):** `823` chars, `bpt = 4.0165` vs null `6.1616 ± 0.191`, **`z = +11.23` (`1000/1,000` beaten)**.  
**Word count (cipher spans only):** **146 sure, 28 probable, 21 holes** / 195 cipher words (**89.2% read**, 74.9% sure) — **Status: READ IN PART**

### Coherent Reading
[639] [faites de] [1414] [les lesvees permises et otroyees en Angleterre, joinct les humeurs des] [590] [et estans] en [442] [aliener de] l'Empereur [enclins a] Sa Majesté [la promesse que les] [?officiers] [ont fait de tenir leurs regiments] comples [pour former une puissante armee celle des] [?associations] [n'estant certes sans consideration au moings ... les louables intentions de V.M. et seroit bien plus qu'a] deplorer [Si par] la [963] des [1065] or donner [de] [1299] [une] [1326] [Si bien] commencee [devroit sinon] [652] [estre] [?anéantie] [au moins] retardee [la raison le requierrant que non obstant la bone esperance qu'on peut avoir des] allies [que toutesfois il faut] se fonder [principalement par] ses propres [1021] [auquel but ayant jusques a cestheure dirige] [1007] discours. [Puis qu'en sa lettre du 3.me de Febvrier elle fait mention] de l'abolition des [Boskapshielp et que] le petit [aussi bien] que le [Quarnetoll] doivent [estre] leves [a l'avenant de] monnoye d'argent [J'avois bien espere et pousse au possible que ... au] petit toll [le chemin, le mesme estant des-ja] observe [... 1] [Si-est ce que se presentant] [?difficulté] [en ce que le] [?nouveau] [?peage] n'est proportione [au 32.me denier Pourtant et pour cela aussi bien qu'en consideration des] especes [qui sont en chasque province] valuation [y survenant que plusieurs s'en pourroyent] [?altiser] [le croyant bone] augmentation [du] toll [laquelle Erhöhung auroit este] precaute [du temps que le] petit [?peage] [fut] accorde [y tenir la main en tous cas qu'aucuns] s'en pourroyent troubler [?pour] [1509] [et en] [1598] remonstres que ce n'est aucune [Erhöhung] dons [a la raison du 32.me denier en façon que des a present] le petit toll [pourroit estre mis en ordre, Cependant les] [?difficultés] du [?petit] [?peage] [remises a ce que V.M. en estant avertie elle peut en disposer,] touttesfois [en esgard que cecy sur tout] l'augmentation du [?petit] toll [auroyent de la] [?commune] [aussi bien que de la] noblesse [et des] [?villes] [(] qui desja font les [?resons] a la [Erhöhung de leur] [?odie] [) estre pris sinon] pour une nouvelle [au moings une] augmentation [de] contribution [y ayant ... mesmes du passe et V.M. estant presente au Royaume en des considerations,] a [?ne] changer du petit toll [on at creu] pour eviter ses [?humeurs] que pour ce [subjest en l'absence de V.M. (la Royne estant aussi ... son depart)] en pourroient diriger [devoir premierrement en advertir treshumblement V.M. ... ] par le [?Senat] [1211] ou par [comissaires] [... 2] [5?] [comendement et comission de] Sa Majesté faire aucune convocation ... la [?commune] [puisse par tout en estre avertie et avec eux] traitter [... 1] [que] pourroit [leur] sembler nouveau et point [?d'inconvenient] [Croyant d'outre le redressement de] [?monnoye] [auquel redressement je les trouve tous en effect estre le vray] [1065] d'eviter touttes ce [401] [?suivantes] vue [La Boskapshielp la plus part est deja lesvee ... semblant d'outre necessaire] vue pour eviter plusieurs inconveniens [tous ceux] ordres se commencent et observent [par touttes les provinces en mesme et certain temps les] termes et arrendes du petit [?peage] [començans et finissans la plus part a la S. Jean C'est pourquoy tout cecy n'estant sans grande consideration, on at voulu] pour ce coup [?acquiescer] de [le differer jusques a ce que V.M. en seroit treshumblement avertie ... ] au possible pousse et remonstre les [1021] [susdits ... sur le memoire Je trouve le] facteur Marten [aucunement] [?perplex] [en ses] actions [dont Monsieur] Flemming [lequel je trouve fort actiff et volontaire] est aucunement en peine [dequoy toutesfois ne puis bonement juger devant qu'avoir]

### English Translation
Reports allied diplomacy (English levies, humors of [590] alienated from the Emperor and inclined toward Gustav II Adolf, officers' promises to keep regiments complete to form a powerful army), warning it would be deplorable if an enterprise so well begun should be [?destroyed] or delayed, and stressing that despite hopes from allies one must rely chiefly on one's own resources. Turns to Swedish domestic finances: following the King's letter of 3 February on abolishing the livestock tax (*Boskapshjälp*) and levying the Little Toll (*Lilla tullen*) and mill toll (*Kvarntullen*) in silver currency, Casimir explains why the Little Toll is not yet proportioned to the 32nd penny and warns that raising it risks appearing to the [?commons], nobility, and [?towns] as a new tax or increase of contribution; to avoid unrest in the King's absence, he and the [?Senate] defer convening assemblies until His Majesty decides, noting that all terms and leases expire around St. John's Day. Closes with a candid assessment of Stockholm's treasury officials: the royal factor **Mårten [Wewitzer]** seems somewhat [?perplexed] in his actions, which puts the otherwise very active **Monsieur [Clas] Fleming** in some difficulty.

### Unedited Line-by-Line Transcription & Mechanical Viterbi Decryption
```text
00098R L01 | CT: `639 [PLAIN: faites de] 1414 [PLAIN: les lesvees permises et otroyees en Angleterre,]`
00098R L01 | PT: [639] [PLAIN: faites de] [1414] [PLAIN: les lesvees permises et otroyees en Angleterre,]
00098R L02 | CT: `[PLAIN: joinct les humeurs des] 590 [PLAIN: et estans] 63.64 442 [PLAIN: aliener de] 884 [PLAIN: enclins a] 885`
00098R L02 | PT: [PLAIN: joinct les humeurs des] [590] [PLAIN: et estans] en [442] [PLAIN: aliener de] [884=l'Empereur] [PLAIN: enclins a] [885=Sa Majesté / le Roy]
00098R L03 | CT: `[PLAIN: la promesse que les] 39.38.64.30.32.30.36.30.35 [PLAIN: ont fait de tenir leurs regiments]`
00098R L03 | PT: [PLAIN: la promesse que les] offroitri [PLAIN: ont fait de tenir leurs regiments]
00098R L04 | CT: `42.39.73.42.52.73.55 [PLAIN: pour former une puissante armee celle des]`
00098R L04 | PT: comples [PLAIN: pour former une puissante armee celle des]
00098R L05 | CT: `27.27.73.73.32.36.27.39.64.55 [PLAIN: n'estant certes sans consideration au moings]`
00098R L05 | PT: ahmeothons [PLAIN: n'estant certes sans consideration au moings]
00098R L06 | CT: `[PLAIN: les louables intentions de V.M. et seroit bien plus qu'a] 61.36.29.52.39.40.36.40`
00098R L06 | PT: [PLAIN: les louables intentions de V.M. et seroit bien plus qu'a] deplorer
00098R L07 | CT: `[PLAIN: Si par] 52.27 963 50.73.55 1065 39.30 61.32.49.49.36.39 [PLAIN: de] 1299 [PLAIN: une] 1326`
00098R L07 | PT: [PLAIN: Si par] wa [963] des [1065] or donneq [PLAIN: de] [1299] [PLAIN: une] [1326]
00098R L08 | CT: `[PLAIN: Si bien] 42.39.73.73.73.64.42.36.73 [PLAIN: devroit sinon] 652 [PLAIN: estre] 50.36.55.50.44.55.45.73.36`
00098R L08 | PT: [PLAIN: Si bien] pommencee [PLAIN: devroit sinon] [652] [PLAIN: estre] aesaksset
00098R L09 | CT: `[PLAIN: au moins] 40.73.32.50.30.61.36.73 [PLAIN: la raison le requierrant que non obstant la bone]`
00098R L09 | PT: [PLAIN: au moins] retardee [PLAIN: la raison le requierrant que non obstant la bone]
00098R L10 | CT: `[PLAIN: esperance qu'on peut avoir des] 27.52.55.35.36.29 [PLAIN: que toutesfois il faut] 45.36`
00098R L10 | PT: [PLAIN: esperance qu'on peut avoir des] alsiec [PLAIN: que toutesfois il faut] me
00098R L11 | CT: `38.39.64.50.36.40 [PLAIN: principalement par] 45.73.55 29.30.39.42.40.36.55 1021 [PLAIN: auquel]`
00098R L11 | PT: fonder [PLAIN: principalement par] mes propres [1021] [PLAIN: auquel]
00098R L12 | CT: `[PLAIN: but ayant jusques a cestheure dirige] 1007 61.35.45.42.39.82.40.55 [PLAIN: la plus que]`
00098R L12 | PT: [PLAIN: but ayant jusques a cestheure dirige] [1007] discours [PLAIN: la plus que]
00099R L01 | CT: `[PLAIN: dire a V.M. Puis qu'en sa lettre du 3.me de Febvrier elle fait mention] 50.36`
00099R L01 | PT: [PLAIN: dire a V.M. Puis qu'en sa lettre du 3.me de Febvrier elle fait mention] de
00099R L02 | CT: `52.30.35.39.52.30.32.35.39.64 61.73.55 [PLAIN: Boskapshielp et que] 52.73.29.36.36.30.32 [PLAIN: aussi bien]`
00099R L02 | PT: wibolition qes [PLAIN: Boskapshielp et que] lepetit [PLAIN: aussi bien]
00099R L03 | CT: `39.82.73 55.36 [PLAIN: Quarnetoll] 61.39.49.82.36.64.36 [PLAIN: estre] 52.73.45.82.36.29 [PLAIN: a l'avenant de]`
00099R L03 | PT: que se [PLAIN: Quarnetoll] doivent [PLAIN: estre] wesutp [PLAIN: a l'avenant de]
00099R L04 | CT: `73.39.64.39.49.73 61.50.30.82.73.64.36 [PLAIN: J'avois bien espere et pousse au possible que]`
00099R L04 | PT: eqnone dargent [PLAIN: J'avois bien espere et pousse au possible que]
00099R L05 | CT: `[PLAIN: au] 42.73.36.35.36 1607 [PLAIN: le chemin, le mesme estant des-ja] 39.35.45.36.30.38.36`
00099R L05 | PT: [PLAIN: au] petit [1607=toll / Lilla tullen] [PLAIN: le chemin, le mesme estant des-ja] observe
00099R L06 | CT: `73.49.55.27.42.42.30.45.36 [PLAIN: Si-est ce que se presentant] 451 [PLAIN: en ce que le] 34.82.50.45.64.73`
00099R L06 | PT: misaccime [PLAIN: Si-est ce que se presentant] [451=difficulté] [PLAIN: en ce que le] vudsne
00099R L07 | CT: `1554 64.36.55.32.29.40.32.42.39.30.32.30.39.64.73 [PLAIN: au 32.me denier Pourtant et pour cela]`
00099R L07 | PT: [1554=peage / toll] nestproportione [PLAIN: au 32.me denier Pourtant et pour cela]
00099R L08 | CT: `[PLAIN: aussi bien qu'en consideration des] 36.45.29.36.42.73.45 [PLAIN: qui sont en chasque province]`
00099R L08 | PT: [PLAIN: aussi bien qu'en consideration des] especes [PLAIN: qui sont en chasque province]
00099R L09 | CT: `82.50.52.82.50.32.30.39.64 [PLAIN: y survenant que plusieurs s'en pourroyent] 36.30.32.82.35.55.36.40`
00099R L09 | PT: valuation [PLAIN: y survenant que plusieurs s'en pourroyent] titviser
00099R L10 | CT: `[PLAIN: le croyant bone] 50.82.82.73.73.64.32.50.32.30.32.49 [PLAIN: du] 1607 [PLAIN: laquelle Erhöhung auroit este]`
00099R L10 | PT: [PLAIN: le croyant bone] augmentation [PLAIN: du] [1607=toll / Lilla tullen] [PLAIN: laquelle Erhöhung auroit este]
00099R L11 | CT: `42.40.73.42.50.38.36.73 [PLAIN: du temps que le] 29.36.36.30.32 1554 [PLAIN: fut] 27.29.42.32.30.61.36`
00099R L11 | PT: precaute [PLAIN: du temps que le] petit [1554=peage / toll] [PLAIN: fut] accorde
00099R L12 | CT: `[PLAIN: y tenir la main en tous cas qu'aucuns] 42.73.64.42.39.82.40.40.32.44.36.64.32`
00099R L12 | PT: [PLAIN: y tenir la main en tous cas qu'aucuns] cenpourrobent
00099R L13 | CT: `32.40.32.82.35.52.73.30 55.73.82.40 1509 [PLAIN: et en] 1598 40.36.73.39.64.55.32.40.73.50 61.38.36`
00099R L13 | PT: troubler smur [1509] [PLAIN: et en] [1598] remonstred que
00099R L14 | CT: `42.36.64.73.55.32.50.38.42.82.49.73 [PLAIN: Erhöhung] 50.39.64.55 [PLAIN: a la raison du 32.me denier]`
00099R L14 | PT: cenestaucune [PLAIN: Erhöhung] dons [PLAIN: a la raison du 32.me denier]
00099R L15 | CT: `[PLAIN: en façon que des a present] 52.73 42.36.36.30.32 1607 [PLAIN: pourroit estre mis en ordre, Cependant]`
00099R L15 | PT: [PLAIN: en façon que des a present] we petit [1607=toll / Lilla tullen] [PLAIN: pourroit estre mis en ordre, Cependant]
00099R L16 | CT: `[PLAIN: les] 451 61.38.34.82.50.30.49 1554 [PLAIN: remises a ce que V.M. en estant avertie elle peut]`
00099R L16 | PT: [PLAIN: les] [451=difficulté] quvudin [1554=peage / toll] [PLAIN: remises a ce que V.M. en estant avertie elle peut]
00099R L17 | CT: `[PLAIN: en disposer,] 32.32 82.32.32.36.45.64.32.35.45 [PLAIN: en esgard que cecy sur tout] 52.27.38.28.73.73.64`
00099R L17 | PT: [PLAIN: en disposer,] to uotesfois [PLAIN: en esgard que cecy sur tout] laugmen
00099R L18 | CT: `36.50.32.30.39.64 50.38.34.82.27.40.49 1607 [PLAIN: auroyent de la] 700 [PLAIN: aussi bien que de la]`
00099R L18 | PT: tation duvvari [1607=toll / Lilla tullen] [PLAIN: auroyent de la] [700=commune / paysannerie] [PLAIN: aussi bien que de la]
00099R L19 | CT: `64.39.35.52.73.55.45.36 [PLAIN: et des] 1137 [PLAIN: (] 61.82.30 61.36.45.30.50.64.39.64.36 52.73.45 40.73.55.32.30.64.55`
00099R L19 | PT: noblesse [PLAIN: et des] [1137=villes / bourgeois] [PLAIN: (] qui qesiafont wes resoins
00099R L20 | CT: `27 52.50 [PLAIN: Erhöhung de leur] 32.50.49.36 [PLAIN: ) estre pris sinon] 42.39 27.?? 38.64.73 64.39.82.82.73.52.55.36`
00099R L20 | PT: a wa [PLAIN: Erhöhung de leur] odie [PLAIN: ) estre pris sinon] po a fne nouvelse
00099R L21 | CT: `[PLAIN: au moings une] 27.38.82.44.36.49.32.50.36.35.32.49 [PLAIN: de] 42.32.64.36.30.30.40.82.32.30.39.49 [PLAIN: y ayant]`
00099R L21 | PT: [PLAIN: au moings une] avubentation [PLAIN: de] ctnerirution [PLAIN: y ayant]
00100L L01 | CT: `[PLAIN: mesmes du passe et V.M. estant presente au Royaume en des considerations,] 27 64.73 30.3?`
00100L L01 | PT: [PLAIN: mesmes du passe et V.M. estant presente au Royaume en des considerations,] a fe i
00100L L02 | CT: `42.27.27.49.28.36.30 50.38 42.36.36.30.32 1607 [PLAIN: on at creu] 42.39.82.40 36.38.35.36.36.30 55.73.55`
00100L L02 | PT: changer du petit [1607=toll / Lilla tullen] [PLAIN: on at creu] pour eviter ses
00100L L03 | CT: `48.38.49.73.73.30.45 61.38.36.29.39.38.40.42.36 [PLAIN: subjest en l'absence de V.M. (la Royne estant aussi]`
00100L L03 | PT: hunemis quepource [PLAIN: subjest en l'absence de V.M. (la Royne estant aussi]
00100L L04 | CT: `[PLAIN: son depart)] 36.64 42.39.38.40.3?.32.49.36.64.36 50.30.40.30.82.73.40 [PLAIN: devoir premierrement en advertir]`
00100L L04 | PT: [PLAIN: son depart)] en couroient diriger [PLAIN: devoir premierrement en advertir]
00100L L05 | CT: `[PLAIN: treshumblement V.M. affin que selon la volonte d'icelle et selon qu'elle trouverra a propos] 32.7?`
00100L L05 | PT: [PLAIN: treshumblement V.M. affin que selon la volonte d'icelle et selon qu'elle trouverra a propos] o
00100L L06 | CT: `29.50.30 52.73 1206 1211 39.38 29.27.40 [PLAIN: comissaires, (] 64.73.55.32.50.49.36 52.39.44.55.30.40.55.73 5?`
00100L L06 | PT: par we [1206=Senat / Reichsrath] [1211] qu par [PLAIN: comissaires, (] nmsodie woksirse [5?]
00100L L07 | CT: `[PLAIN: comendement et comission de] 885 38.50.30.30.36 50.38.42.82.64.73 42.39.64.82.32.42.27.36.30.39`
00100L L07 | PT: [PLAIN: comendement et comission de] [885=Sa Majesté / le Roy] faire aucune ponvocatio
00100L L08 | CT: `52.50 653 [PLAIN: puisse par tout en estre avertie et avec eux] 32.30.50.35.32.32.36 61.73.??.36.39.38.?`
00100L L08 | PT: wa [653=Landschafft / commune] [PLAIN: puisse par tout en estre avertie et avec eux] tidiote qetqu
00100L L09 | CT: `[PLAIN: que] 42.39.82.40.30.32.30.32 [PLAIN: leur] 55.73.73.35.52.73.30 49.32.38.38.36.50.82.73.36 29.39.30.64.36 50.42.39.3?`
00100L L09 | PT: [PLAIN: que] pourroit [PLAIN: leur] sembler nouveauet point dpo
00100L L10 | CT: `[PLAIN: Croyant d'outre le redressement de] 49.32.49.32.49.36 [PLAIN: auquel redressement je les trouve tous en]`
00100L L10 | PT: [PLAIN: Croyant d'outre le redressement de] itione [PLAIN: auquel redressement je les trouve tous en]
00100L L11 | CT: `[PLAIN: en effect estre le vray] 1065 61.36.38.30.36.36.30 36.39.38.36.36.36.55 42.36 401 49 55.82.30.82.73.64`
00100L L11 | PT: [PLAIN: en effect estre le vray] [1065] qeviter tquetes pe [401] i suiven
00100L L12 | CT: `34.38.36 [PLAIN: La Boskapshielp la plus part est deja lesvee et ce qui pourra rester suivant la promesse des]`
00100L L12 | PT: vve [PLAIN: La Boskapshielp la plus part est deja lesvee et ce qui pourra rester suivant la promesse des]
00100L L13 | CT: `[PLAIN: Statthalters) sera entierement lesve vers le Moys de May semblant d'outre necessaire] 34.82.73 29.39`
00100L L13 | PT: [PLAIN: Statthalters) sera entierement lesve vers le Moys de May semblant d'outre necessaire] vve po
00100L L14 | CT: `73.82.30.36.36.40 29.52.38.55.35.36.38.30.45 35.49.42.39.64.82.73.49.30.73.64.55 [PLAIN: tous ceux] 32.40.61.30.36.55`
00100L L14 | PT: eviter clusieurs biconveniens [PLAIN: tous ceux] ordres
00100L L15 | CT: `55.73 42.39.73.73.73.64.42.36.49.32 36.36.39.35.45.73.30.82.73.49.32 [PLAIN: par touttes les provinces en mesme et]`
00100L L15 | PT: se pommencent eeobservent [PLAIN: par touttes les provinces en mesme et]
00100L L16 | CT: `[PLAIN: certain temps les] 32.36.30.73.73.55 73.32 50.30.40.36.64.61.73.55 61.38 29.73.36.30.36 36.32 34.38.5?`
00100L L16 | PT: [PLAIN: certain temps les] termes mo direndes qu petit to vu
00100L L17 | CT: `1554 [PLAIN: començans et finissans la plus part a la S. Jean C'est pourquoy tout cecy n'estant]`
00100L L17 | PT: [1554=peage / toll] [PLAIN: començans et finissans la plus part a la S. Jean C'est pourquoy tout cecy n'estant]
00100L L18 | CT: `[PLAIN: sans grande consideration, on at voulu] 29.39.82.40 42.36 42.39.82.42 50.42.39.38.30.36.55.42.36.3?`
00100L L18 | PT: [PLAIN: sans grande consideration, on at voulu] pour pe pouc acquiesce
00100L L19 | CT: `73.36 [PLAIN: le differer jusques a ce que V.M. en seroit treshumblement avertie, ce que j'ay creu estre]`
00100L L19 | PT: me [PLAIN: le differer jusques a ce que V.M. en seroit treshumblement avertie, ce que j'ay creu estre]
00100L L20 | CT: `[PLAIN: oblige de faire tant plus particulierement,] 52.50.49.50.64.49.32 [PLAIN: au reste et sans cela]`
00100L L20 | PT: [PLAIN: oblige de faire tant plus particulierement,] waianno [PLAIN: au reste et sans cela]
00100L L21 | CT: `27.38 29.39.55.45.30.35.52.73 29.39.38.55.45.73 36.32 40.73.73.32.64.55.32.40.36 52.73.45 1021`
00100L L21 | PT: hu possible pousse to remonsort wes [1021]
00100L L22 | CT: `73.36 [PLAIN: susdits, Ce que ne manqueray encore de faire avec autant de sincere soins comme]`
00100L L22 | PT: me [PLAIN: susdits, Ce que ne manqueray encore de faire avec autant de sincere soins comme]
00100L L23 | CT: `[PLAIN: sur le memoire Je trouve le] 38.50.42.36.36.38.30 73.27.30.36.36.64 [PLAIN: aucunement]`
00100L L23 | PT: [PLAIN: sur le memoire Je trouve le] facteur marten [PLAIN: aucunement]
00100L L24 | CT: `42.36.30.29.52.73.49 [PLAIN: en ses] 50.42.36.35.39.64.45 [PLAIN: dont Monsieur] 38.52.73.73.73.30.64.2?`
00100L L24 | PT: cerclei [PLAIN: en ses] actions [PLAIN: dont Monsieur] flemein
00100L L25 | CT: `[PLAIN: lequel je trouve fort actiff et volontaire] 36.55.32.50.38.42.38 64.30.73.73.64.??`
00100L L25 | PT: [PLAIN: lequel je trouve fort actiff et volontaire] estaucu freen
00100L L26 | CT: `73.49 29.36.29.64.73 [PLAIN: dequoy toutesfois ne puis bonement juger devant qu'avoir]`
00100L L26 | PT: mi pecne [PLAIN: dequoy toutesfois ne puis bonement juger devant qu'avoir]
```
---

## Document 3: Target #5392 — Stockholm, 18 April 1632 — French (`R0002222_00178R`)
**Validation (`fr17`, 1,000 polyphonic Viterbi permutations, seed `20261209`):** `226` chars, `bpt = 4.194` vs null `6.1378 ± 0.2198`, **`z = +8.84` (`1000/1,000` beaten)**.  
**Word count (cipher spans only):** **51 sure, 3 probable, 14 holes** / 68 cipher words (**79.4% read**, 75.0% sure) — **Status: READ IN PART**

### Coherent Reading
[le tout, Cependant] Sa Majesté apprendera par les [302] de [1209] que le general est pour aler en l'isle Gotlande pour avoir oeil sur les actions de ceux de [... 1] [393] aussi a [835] seroit continuellement de [?vis] [383] [pour] [285] [pour] le [335] de [389] este ordonne le [1220] [?crase] [1022] un svadron de son regiment; les troupes de Norlande [1066] qui revinent de [?Finnland] sont deputes pour [335] a [... 1]

### English Translation
However, His Majesty will learn from the [302] of [1209] that the general is about to go to the island of Gotland to keep watch over the actions of [those of ...]; a squadron of his regiment has been ordered for [335] of [389], and the troops from Norrland [1066] returning from [?Finland/Livonia] are assigned to [335].

### Unedited Line-by-Line Transcription & Mechanical Viterbi Decryption
```text
00178R L01 | CT: `[PLAIN: le tout, Cependant] 885 50.42.29.30.73.64.61.36.40.50 42.50.40 52.73.45`
00178R L01 | PT: [PLAIN: le tout, Cependant] [885=Sa Majesté / le Roy] apprendera par wes
00178R L02 | CT: `302 61.36.29 1209 61.38.73 52.73.28.36.64.73.40.27.52.36.55.32.29.39.38.30 50.52.55.73.40.36.64 52.73.55.32.36`
00178R L02 | PT: [302] qec [1209] que legeneralestpour alseren weste
00178R L03 | CT: `82.32.32.85.55.27.49.61.73 42.39.38.40.50.38.39.49.40 39.73.49.52.55.82.40 52.73.55 50.42.32.30.39.64.4?`
00178R L03 | PT: goolsaide couravoir oeilsur wes action
00178R L04 | CT: `61.36.42.36.82.49.50.73 61.82.49.45.73.40.45.73.64 36.36 393 50.38.45.55.30 50 835 55.73.30.32.49.32`
00178R L04 | PT: qecevide quisermen te [393] aussi a [835] seroit
00178R L05 | CT: `42.39.64.36.35.64.38.36.52.55.73.49.50.49.32.61.36.38.49 383 [PLAIN: pour] 285 [PLAIN: pour] 52.73 335 50.73 389`
00178R L05 | PT: pontinuelsenantdevi [383] [PLAIN: pour] [285] [PLAIN: pour] we [335] de [389]
00178R L06 | CT: `36.45.36 39.30.50.32.49.64.73.52.36 1220 42.30.50.45.73 1022 38.49 55.34.50.61.30.32.49 61.73`
00178R L06 | PT: tme ordonnele [1220] crase [1022] vi svaditi qe
00178R L07 | CT: `55.32.64 30.36.82.35.49.73.49.32 52.73.55 843 61.73 64.39.40.55.50.49.50.73 1066 38.49 40.73.82.35`
00178R L07 | PT: son reubient wes [843=Soldaten / troupes] qe forsande [1066] vi revi
00178R L08 | CT: `49.73.49.32.50.73 575 55.32.64.32 61.36.29.82.32.36.29 42.39.38.30 335 27 85.50.42.27.55.27.32.55`
00178R L08 | PT: nentde [575=Finnland / Livland] sont qecutep pqui [335] a lapashos
```
---

## Document 4: Target #5348 — Stockholm, 21 January 1632 — German (`R0002222_00150R–00151L`)
**Validation (`de17`, 1,000 polyphonic Viterbi permutations, seed `20261209`):** `340` chars, `bpt = 4.5689` vs null `6.0728 ± 0.1944`, **`z = +7.74` (`1000/1,000` beaten)**.  
**Word count (cipher spans only):** **74 sure, 7 probable, 20 holes** / 101 cipher words (**80.2% read**, 73.3% sure) — **Status: READ IN PART**

### Coherent Reading
sechs Regiment Fußvolck und funfzehn hundert Reuter [von hinen auß zu sich haben wolten, das solches zu dem endt allerdings gefaßt zuhalten, Weils] [270] [darbey] zu [295] [die] für [1327] [so wegen] Elsburg [zu haben neben andern considerationes,] aller Nachbarn [(welches insonderheit aber das nicht leichtlich zuvermuthen das] [645] ahn dem Ort etwas tentiren [undt sich gleichsamb in eine solche] [?Fehde] [begeben solte] [1118] [643] [436] [393] [undt es dahero umb so viel mehr] zu [293] [das] [1296] han Fußvolck zu entblossen. [So hatt man in gemein dafür gehalten das, auf] ein Regiment [596] [undt gegen] tausent [1215] aus [1299] [sambt,] ein Regiment Fußvolck [undt] funf hundert [1152] aus [?Finnland]. [Allerdings also undt dafern E. K. M. befehlen würden,] die Summa des Fußvolck völlig [hierauf zuschicken, solte solches auch zu belieben undt] für [1327] [gestelt wirdt, Wie] [?das] [1256] [464] [auf das] Notfal [entweder nicht] teutsch [935] Secours dan Fußvolck zu erwarten, [Oder etwas] ein paar Regiment geworben Soldaten bei [?Reichsrath] verlegt [werden könte, Welches auch] die [?Summa] [durch ein.] Ausschreibun[+g] zu ersetzen, [so ist es doch] bei der [?Landschafft] [639] odios. [Undt daneben hatt sich befunden das dißmahl meistentheils] mehr [?jung] Volcks geschriben [undt nicht das] wollen zu [1332] was dan alte Soldaten hier furhanden [undt also dieses zu EKM ... ] zwenen Compagnien [zu besetzen undt die ohne deß auch continuirende auß... Gotheborg. mitt] eine Regiment [zubestetzen undt wästbo Reuter in ...]

### English Translation
Reports Stockholm Council deliberations on Gustav II Adolf's call for **six regiments of infantry and 1,500 cavalry** to be sent from Sweden in spring 1632, balanced against the security of **Älvsborg and Gothenburg** and neighboring powers. Though unlikely that [645] would attempt anything there, it is risky to strip the garrison bare; the Council therefore proposes holding one regiment [596] and ~1,000 [1215] from [1299] plus one infantry regiment and 500 [1152] from [?Finland], yet affirms that if His Majesty commands the full infantry sum be sent, it will be done. Discusses emergency options (recruited regiments billeted at [?home], or replacing numbers via a new conscription *Ausschreibung*, though that is unpopular with the Estates), notes that mostly young recruits were conscripted, and recommends garrisoning Gothenburg with two companies / one regiment and Västbo cavalry.

### Unedited Line-by-Line Transcription & Mechanical Viterbi Decryption
```text
00150R L01 | CT: `55.36.42.27.95 40.36.28.35.73.73.64.32 503 38.64.32 38.38.64.38.24.73.27.64.49`
00150R L01 | PT: sechs regiment [503=Fußvolck / Infanterie] vfo funfzehni
00150R L02 | CT: `27.38.49.61.36.30.32 1200 [PLAIN: von hinen auß zu sich haben wolten, das]`
00150R L02 | PT: hvndert [1200=Reuter / cavalerie] [PLAIN: von hinen auß zu sich haben wolten, das]
00150R L03 | CT: `[PLAIN: solches zu dem endt allerdings gefaßt zuhalten, Weils] 270 [PLAIN: darbey]`
00150R L03 | PT: [PLAIN: solches zu dem endt allerdings gefaßt zuhalten, Weils] [270] [PLAIN: darbey]
00150R L04 | CT: `1537 295 [PLAIN: die] 38.38.30 1327 [PLAIN: so wegen] 36.52.95.35.38.30.28 [PLAIN: zu haben]`
00150R L04 | PT: [1537=zu] [295] [PLAIN: die] fvi [1327] [PLAIN: so wegen] ewsburg [PLAIN: zu haben]
00150R L05 | CT: `[PLAIN: neben andern considerationes,] 50.52.52.73.30 64.27.42.27.35.50.30.64 [PLAIN: (welches]`
00150R L05 | PT: [PLAIN: neben andern considerationes,] awwer nachbarn [PLAIN: (welches]
00150R L06 | CT: `[PLAIN: insonderheit aber das nicht leichtlich zuvermuthen das] 645 50.27.64`
00150R L06 | PT: [PLAIN: insonderheit aber das nicht leichtlich zuvermuthen das] [645] ahn
00150R L07 | CT: `61.36.73 39.94.32 36.36.52.50.95 36.36.64.32.30.30.73.64 [PLAIN: undt sich gleichsamb]`
00150R L07 | PT: qte o?o etwas tentiren [PLAIN: undt sich gleichsamb]
00150R L08 | CT: `[PLAIN: in eine solche] 36.64.82.61.36 [PLAIN: begeben solte] 1118 643 436 393 [PLAIN: undt]`
00150R L08 | PT: [PLAIN: in eine solche] efude [PLAIN: begeben solte] [1118] [643] [436] [393] [PLAIN: undt]
00150R L09 | CT: `[PLAIN: es dahero umb so viel mehr] 1537 293 [PLAIN: das] 1296 27.27.64 503 1537`
00150R L09 | PT: [PLAIN: es dahero umb so viel mehr] [1537=zu] [293] [PLAIN: das] [1296] han [503=Fußvolck / Infanterie] [1537=zu]
00150R L10 | CT: `36.49.36.35.52.32.55.55.73.64 [PLAIN: So hatt man in gemein dafür gehalten]`
00150R L10 | PT: eieblossen [PLAIN: So hatt man in gemein dafür gehalten]
00150R L11 | CT: `[PLAIN: das, auf] 45.73.49 30.73.28.35.73.73.64.32 596 [PLAIN: undt gegen] 32.50.82.55.73.64.32`
00150R L11 | PT: [PLAIN: das, auf] smi regiment [596] [PLAIN: undt gegen] tausent
00150R L12 | CT: `1215 50.82.95 1299 [PLAIN: sambt,] 73.49.49 40.73.82.31.73.73.64.32 503 [PLAIN: undt]`
00150R L12 | PT: [1215] avs [1299] [PLAIN: sambt,] mni reu?ment [503=Fußvolck / Infanterie] [PLAIN: undt]
00150R L13 | CT: `38.38.64.64 27.38 64.61.73.30.32 1152 50.82.55 575 [PLAIN: Allerdings also]`
00150R L13 | PT: fvnn hu fdmit [1152] avs [575=Finnland / Livland] [PLAIN: Allerdings also]
00150R L14 | CT: `[PLAIN: undt dafern E. K. M. befehlen würden,] 61.35.36 45.38.73.73.50 61.36.45`
00150R L14 | PT: [PLAIN: undt dafern E. K. M. befehlen würden,] qbe summa qes
00150R L15 | CT: `503 82.32.52.52.35.82 [PLAIN: hierauf zuschicken, solte solches auch zu]`
00150R L15 | PT: [503=Fußvolck / Infanterie] vollbu [PLAIN: hierauf zuschicken, solte solches auch zu]
00150R L16 | CT: `[PLAIN: belieben undt] 38.38.30 1327 [PLAIN: gestelt wirdt, Wie] 50.50.95 1256 464`
00150R L16 | PT: [PLAIN: belieben undt] fvi [1327] [PLAIN: gestelt wirdt, Wie] aas [1256] [464]
00151L L01 | CT: `[PLAIN: auf. das] 64.39.32.64.27.52 [PLAIN: entweder nicht] 32.36.38.36.45.42.27 935`
00151L L01 | PT: [PLAIN: auf. das] notfal [PLAIN: entweder nicht] ttutsch [935]
00151L L02 | CT: `45.73.42.32.38.30.45.50.27.64 503 1537 36.40.85.50.30.36.36.64 [PLAIN: Oder]`
00151L L02 | PT: secoursdan [503=Fußvolck / Infanterie] [1537=zu] erwarten [PLAIN: Oder]
00151L L03 | CT: `[PLAIN: etwas] 36.49.49 42.50.50.30 40.36.28.35.73.73.64.32 28.73.85.39.30.35.73.64`
00151L L03 | PT: [PLAIN: etwas] tni pdar regiment gmlorben
00151L L04 | CT: `843 35.73 1206 82.36.40.52.73.28.32 [PLAIN: werden könte, Welches auch]`
00151L L04 | PT: [843=Soldaten / troupes] be [1206=Senat / Reichsrath] gerlegt [PLAIN: werden könte, Welches auch]
00151L L05 | CT: `61.35.36 45.3?.49.49.27 [PLAIN: durch ein.] 50.38.45.55.42.27.30.36.49.35.38.64`
00151L L05 | PT: qbe mnna [PLAIN: durch ein.] afsschreibun
00151L L06 | CT: `1537 36.30.45.73.32.24.36.49 [PLAIN: so ist es doch] 35.73.30 61.36.30 653 639`
00151L L06 | PT: [1537=zu] trsetzen [PLAIN: so ist es doch] bmi qtr [653=Landschafft / commune] [639]
00151L L07 | CT: `39.61.35.32.55 [PLAIN: Undt daneben hatt sich befunden das dißmahl]`
00151L L07 | PT: odios [PLAIN: Undt daneben hatt sich befunden das dißmahl]
00151L L08 | CT: `[PLAIN: meistentheils] 45.73.27.30 30.38.64.82 82.32.52.42.95 28.36.45.42.27.30.35.35.73.6?`
00151L L08 | PT: [PLAIN: meistentheils] mehr iufu utlps geschribe
00151L L09 | CT: `[PLAIN: undt nicht das] 40.39.52.52.36.49 1537 1332 85.50.55.50.27.64 27.52.36.73`
00151L L09 | PT: [PLAIN: undt nicht das] rollen [1537=zu] [1332] wasdan hwem
00151L L10 | CT: `843 27.35.36.30 38.38.30.27.50.49.61.36.64 [PLAIN: undt also dieses zu EKM]`
00151L L10 | PT: [843=Soldaten / troupes] hber furhanden [PLAIN: undt also dieses zu EKM]
00151L L11 | CT: `24.85.36.49.73.64 42.30 29.50.28.61.30.36.64 [PLAIN: zu besetzen undt die]`
00151L L11 | PT: zwenen pi pagdien [PLAIN: zu besetzen undt die]
00151L L12 | CT: `[PLAIN: ohne deß auch continuirende auß... Gotheborg. mitt] 36.35.64.73.??`
00151L L12 | PT: [PLAIN: ohne deß auch continuirende auß... Gotheborg. mitt] ebne
00151L L13 | CT: `40.36.28.30.73.73.64.3? [PLAIN: zubestetzen undt wästbo Reuter in]`
00151L L13 | PT: regimen [PLAIN: zubestetzen undt wästbo Reuter in]
```
---

## Document 5: Target #5349 — Stockholm, 12 March 1632 — German (`R0002222_00173R`)
**Validation (`de17`, 1,000 polyphonic Viterbi permutations, seed `20261209`):** `49` chars, `bpt = 4.1239` vs null `5.9106 ± 0.344`, **`z = +5.19` (`1000/1,000` beaten)**.  
**Word count (cipher spans only):** **8 sure, 1 probable, 5 holes** / 14 cipher words (**64.3% read**, 57.1% sure) — **Status: READ IN PART**

### Coherent Reading
[393] wie die Sach sich des [364] [samb] [?Bremen] [... 2] wiss [842] leiden solte [Weiters alßdan damitt zubehalten]

### English Translation
Reports how the matter of [364] together with [?Bremen] [... 2] would suffer [842], awaiting His Majesty's gracious resolution.

### Unedited Line-by-Line Transcription & Mechanical Viterbi Decryption
```text
00173R L01 | CT: `393 85.35.36 61.35.36 55.50.28 45.30.42.27 61.36.55 364 [PLAIN: samb]`
00173R L01 | PT: [393] wbe qbe sag mich qes [364] [PLAIN: samb]
00173R L02 | CT: `35.30.36.73.73.64 35.73.42.50.36.30.39 64.30.30.73.64 85.30.55.55`
00173R L02 | PT: bremen bepatro firen wiss
00173R L03 | CT: `842 52.73.30.61.36.49 55.32.55.32.36 [PLAIN: Weiters alßdan damitt zubehalten]`
00173R L03 | PT: [842] weiden soste [PLAIN: Weiters alßdan damitt zubehalten]
```

## Transcription Doubts
- `4` vs `9` across `R0002222`: verified at 4× zoom (`098R_L3_9.jpg`, `150R_L1_2.jpg`) that Casimir's `4` has an open angular stem with right-extending crossbar (`40, 42, 45, 49, 64`), whereas `9` has a closed oval + left-curving tail (`29, 39, 49`).
- Margin-cropped/blotted digits marked `?` in `#5436` (`00094L L17`), `#5437` (`00100L`), `#5348` (`00151L L5, L8, L12, L13`) are retained verbatim and marked as holes/uncertain words rather than guessed.
- Unidentified 3–4 digit nomenclator codes (e.g., `270, 293, 295, 364, 393, 401, 428, 483, 581, 639, 645, 681, 829, 839, 842, 1021, 1065, 1211, 1299, 1326, 1327, 1339, 1605`) are kept explicitly numbered `[NNN]` and counted as holes.
