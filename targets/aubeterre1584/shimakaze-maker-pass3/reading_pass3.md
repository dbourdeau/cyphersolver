# Pass-3 Collation, Bracketed Reading & Translation — Cyphersolver Catalogue #11373 (`targets/aubeterre1584`)

**Document:** David Bouchard, vicomte d'Aubeterre, to Nicolas de Neufville, seigneur de Villeroy, **5 May 1584** — BnF, Manuscrits, Français 15568, ff. 68v ll. 4–18 and 70r ll. 1–5 (`ark:/12148/btv1b9063927n`, views 76L & 77R), collated against the contemporary 1584 secretary decipherment on **f. 69r** (view 76R).

**Conventions & Separation of Decryption from Reading (Cyphersolver Conventions, 16 Nov 2026):**
- **Unedited mechanical decryption (`work/decode_pass3.txt`)** applies `work/key_reconciled.tsv` sign-by-sign to `work/transcription_pass3.tsv` with **zero edits** (`·` = verified null; `<label>` = unmapped Grade-M token).
- **Reading normalizations applied (stated once here, not bracketed per word):** word division, line-wrap hyphens, modern punctuation/apostrophes (`d'aupres`, `l'atraper`, `n'i`), and `i`/`j` and `u`/`v` orthographic conventions (`ie` → `je`, `uoulontiers` → `voulontiers`, `uouldrois` → `vouldrois`, `ian` → `Jan`). All original 16th-century cipher spellings (`pourois`, `atraper`, `randre`, `sainct`, `metrois`, `an`, `presques`, `aseu-urer`, `doute`, `trouuast`, `esclaircy`, `chouse`, `despleut`) are preserved verbatim.
- **Every unresolved or illegible element is explicitly bracketed and counted as a hole:** `[?]` (scribal ink blot inside `mon[?]sieur`, `f68v.l04#7`) and `[?9Q AL]` (unresolved 2-token margin pair after `doute`, `f68v.l17#18-19`, extent unknown → 1 hole). Automated check confirmed **0 unmarked letter departures** between `decode_pass3.txt` and the reading below across all 20 lines.
- Clear-text spans in the manuscript appear in round brackets `(...)` and are **excluded** from cipher-word counts.
- Note on **f. 69r-settled singletons (Tier 3 vs Tier 1):** Four signs (`BB` = `prince de Condé`, `X8` = `ville`, `UU` = `pou`, `c` = `n`) occur once each in fr. 15568 and are settled via f. 69r without cross-letter witnesses in fr. 15567/15566; two signs (`DM` = `o`, `BT` = entry null) occur twice inside fr. 15568. Both the **Full Reconciled** and **Strict Cross-Letter-Only** mechanical decodes are shown side-by-side below.

## 1. Line-by-Line Collation (Ciphertext, Mechanical Decodes, and Verified f. 69r)

| Line | Pass-3 Ciphertext (`transcription_pass3.tsv`) | Unedited Mechanical Decode — Full Reconciled (`decode_pass3.txt`) | Unedited Decode — Strict Cross-Letter Only (Tier 1) | Verified Contemporary 1584 Decipherment (`f. 69r`) |
|---|---|---|---|---|
| `f68v.l04` | `BT TD PI 8 R o ? S T D LZ m k PI` | (…il faict son bouclier) `·demon<?>sieurle` | (…il faict son bouclier) `<BT>demon<?>sieurle` | De Monsieur le |
| `f68v.l05` | `7z BB NUL PI TZ BAR Z7 x Y4 OS m 4S 3 CA OO PH 1` | `·prince de Condé·et·nepartdaupr` | `·<BB>·et·nepartdaupr` | prince de Condé, et ne part d'aupr- |
| `f68v.l06` | `PI PW TD D DL H MU BAR R OO w D UU m R E S` | `esdeluy·ouiepourois` | `esdeluy·ouie<UU>rois` | -ès de luy, Ou je pourrois |
| `f68v.l07` | `G9 w PI c 4S m R H OO PI 1 TO` | (a lauanture) `bientrouuerm` | (a lauanture) `bie<c>trouuerm` | (a l'advanture) bien trouver m- |
| `f68v.l08` | `DO 9 PI Z7 TD D k HS TZ m OS PH PI 1 4` | `oyendelatraperMais` | `oyendelatraperMais` | -oyen de l'atraper, Mais |
| `f68v.l09` | `o R Z7 Y4 CA S PW HS Z7 S 8 D m OS Z7 TD` | `nonpassansmerand` | `nonpassansmerand` | non pas sans me rand- |
| `f68v.l10` | `m PI M PH DL LZ S 9S DO 1 4S BAR 3 CA o S LA` | `releplusfort·dansla` | `releplusfort·dansla` | -re le plus fort dans la |
| `f68v.l11` | `X8 3 PI NUL H1 S OS E Z7 7 TZ T CA o` | `villede··sainctian` | `<X8>de··sainctian` | ville de St Jehan, |
| `f68v.l12` | `w D 8 PI TO x 4S m R E S TO3` | (a quoy) `iememetrois·` | (a quoy) `iememetrois·` | (a quoy) je me mectrois |
| `f68v.l13` | `XS LZ R OO XX DO Z7 TZ E PI m S HS o 3 x` | `·uoulontiersande` | `·uoulontiersande` | voluntiers en de[b]- |
| `f68v.l14` | `H DM w 1 TD PI Y4 CA m OO D Z7 E m` | `uoirdeparuenir` (et) | `u<DM>irdeparuenir` (et) | -voir de parvenir (Et) |
| `f68v.l15` | `BT Y4 m D PW Q LZ PI S HS PW D H` | (m'an serois) `·presquesaseu` | (m'an serois) `<BT>presquesaseu` | (m'an serois) presque asseu- |
| `f68v.l16` | `OO m PI 1 3 x` | (~~auparauāt~~) `urerde` *(~7 spiral-cancelled signs)* | (~~auparauāt~~) `urerde` *(~7 spiral-cancelled signs)* | -re de *(omits struck `auparauāt` & cancelled tail)* |
| `f68v.l17` | `Z7 w 9S CA E DL k T m 4 w PI 3 R H 4S D 9Q AL` | `nifaillirMaisiedoute<9Q><AL>` | `nifaillirMaisiedoute<9Q><AL>` | n'y faillir, Mais Je doubte *(nothing after doubte)* |
| `f68v.l18` | `AT M XB M XS 4S m R LZ H HS S TZ f DO Z7` | `queleRoyle·trouuastbon` | `queleRoyle·trouuastbon` | que le Roy le trouvast bon / |
| `f70r.l01` | `TD PI 8 D` | (honores moy tant mōsieur ∴) `deme` | (honores moy tant mōsieur ∴) `deme` | (honnorez moy tant Monsieur) de me |
| `f70r.l02` | `TO3 m HS Z7 3 1 x PI S CB DL CA T m 7 9 3 PI S CA` | `·randreesclaircydesa` | `·randreesclaircydesa` | randre esclarcy de sa |
| `f70r.l03` | `OO R LZ XX DO o 4S PI 4= a TO R OO m E 1 w PI` | `uoulontecarpourmouririe` | `uoulontecarpourmouririe` | volunté, Car po[u]r mourir je |
| `f70r.l04` | `o D LZ R OO DL TD m DO T S VE CB mh DM OO PW D` | `neuouldroisfairechouse` | `neuouldroisfairech<DM>use` | ne Voudrois f[air]e chose |
| `f70r.l05` | `A DL OO MU 3 PI PW PH k D H 4S EQ 7z` | `quiluydespleut··` | `quiluydespleut··` | qui luy despleust. |

## 2. Continuous Reading of the Cipher Passages (Full Reconciled Key — Tier 3)

*(Clear-text manuscript words in `(...)`, excluded from cipher-word counts; holes explicitly bracketed in `[...]`.)*

> *(f. 68v, after clear « il faict son bouclier »)* de mon[?]sieur le prince de Condé, et ne part d'aupres de luy, ou je pourois *(a l'auanture)* bien trouuer moyen de l'atraper. Mais non pas sans me randre le plus fort dans la ville de sainct Jan, *(a quoy)* je me metrois voulontiers an deuoir de paruenir, *(et m'an serois)* presques aseu-urer¹ de *(~~auparauāt~~ / ~7 spiral-cancelled signs)* n'i faillir. Mais je doute [?9Q AL] que le Roy le trouuast bon.
>
> *(f. 70r, after clear « honores moy tant mōsieur ∴ »)* de me randre esclaircy de sa voulonte, car pour mourir je ne vouldrois faire chouse qui luy despleut.

¹ *Note on `aseu-urer` (`f68v.l15#10–13` + `l.16#1–4`): every letter is decoded mechanically from Tomokiyo's cross-letter key and confirmed by the 1584 interlinear glosses (`a s e [u] / u r e r`). After writing `aseu` at the end of l. 15, d'Aubeterre began l. 16 with clear `auparauāt`, struck it through diagonally, and resumed from `u` (`urer` = 16th-c. `-er`/`-é` homophone for past participle *asseuré*, smoothed to `asseure` on f. 69r).*

### Strict Cross-Letter-Only Reading (Tier 1 — Zero Reliance on f. 69r or fr. 15568-Only Signs)

> `[?BT]` de mon[?]sieur le `[?BB]` et ne part d'aupres de luy, ou je `[?UU]`rois *(a l'auanture)* bie`[?c]` trouuer moyen de l'atraper. Mais non pas sans me randre le plus fort dans la `[?X8]` de sainct Jan, *(a quoy)* je me metrois voulontiers an deu`[?DM]`ir de paruenir, *(et m'an serois)* `[?BT]` presques aseu-urer de n'i faillir. Mais je doute `[?9Q AL]` que le Roy le trouuast bon. / *(honores moy tant mōsieur ∴)* de me randre esclaircy de sa voulonte, car pour mourir je ne vouldrois faire ch`[?DM]`use qui luy despleut.

## 3. English Translation (Preserving Every Hole)

> *[...He makes his shield]* of Mon[?]sieur the Prince of Condé, and never leaves his side, where I might *(by chance)* well find a way to catch him. But not without making myself the stronger in the town of Saint-Jean [-d'Angély], *(to which)* I would gladly set about achieving, *(and I would be)* almost sure¹ not to fail in it. But I doubt [?9Q AL] that the King would approve of it.
>
> *(Do me the honour, Monsieur,)* of letting me know clearly his will, for I would not, to die for it, do anything that displeased him.

## 4. Verified Quantitative Summary (Cipher Words Only, Clear Text Excluded)

| Evidentiary Tier | Active Mapped Tokens | Cipher Words (Sure / Total, Strict incl. Blot) | Read Share (Strict) | Sure / Total (Excl. Scribal Blot `?`) | Read Share (Excl. Blot) | Passes 95% Bar? |
|---|---|---|---|---|---|---|
| Tier 1: Strict Cross-Letter Only (56 labels; 0 fr.15568-only) | **281/292** (96.23%) | **66/76** (10 holes) | **86.84%** | 67/76 (9 holes) | 88.16% | **NO (read in part)** |
| Tier 2: Cross-Letter + 2× Intra-Doc `DM`/`BT` (58 labels; 0 singletons) | **285/292** (97.60%) | **68/76** (8 holes) | **89.47%** | 69/76 (7 holes) | 90.79% | **NO (read in part)** |
| Tier 3: Full Reconciled Key (62 labels: +4 f.69r singletons; `?`/`9Q`/`AL` unmapped) | **289/292** (98.97%) | **74/76** (2 holes) | **97.37%** | 75/76 (1 hole) | 98.68% | **YES** |

*(Note: In Tier 1, if the two unmapped clear-to-cipher boundary markers `BT` are additionally counted as 2 unknown-extent holes, strict read share is **66/78 = 84.62%**. If French apostrophe elisions `d'aupres`, `l'atraper`, `n'i` are split into 2 words each, total cipher words = 79 and Tier 3 strict read share is **77/79 = 97.47%**.)*
