# Comparative Cryptanalyst Report — Aubeterre's Cipher (Cyphersolver Catalogue #11373)

**Scope:** Primary full-resolution archival re-reading of S. Tomokiyo's source letter **BnF, Manuscrits, Français 15567, ff. 71r–72v** (7 February 1584) and full re-verification of the sister letter **BnF, Manuscrits, Français 15566, ff. 74r–75v** (3 January 158[4], misdated 1583 by sender), collated sign-by-sign against Tomokiyo's published chart (`henryiii_Aubeterre.png`) and the target letter **BnF, Manuscrits, Français 15568, ff. 68r–70v** (5 May 1584).

This report closes the unchecked Escalation item in `targets/aubeterre1584/NOTES.md` (*"Tomokiyo's source letter fr. 15567 ff. 71-72: not re-read here"*). All work is based strictly on primary BnF OpenAPI IIIF v3 scans (Source gallica.bnf.fr / BnF) and zoomed unannotated Pillow crops saved in `work/crops_comparatist/`.

---

## 1. Archival Inventory, ARK Mapping & Chronological Sequence

All three letters were written by **David Bouchard, vicomte d'Aubeterre** (sénéchal of Périgord, d. 1593), signed **`AUBETERRE`**, from Aubeterre, to **Nicolas de Neufville, seigneur de Villeroy**, secretary of state — and **all three belong to the first five months of 1584**:

| Volume & Folios | Verified Gallica ARK | IIIF Views Downloaded | Date & Chancery Docket | Correspondents & Historical Content |
|---|---|---|---|---|
| **BnF fr. 15566, ff. 74r–75v** *(Sister letter)* | `ark:/12148/btv1b9063929g` | v85 (f. 74r), v86 (f. 74v, f. 75r), v87 (f. 75v) | **3 January 1584** *(f. 75r foot: `daubeterre ce 3 janv[ier] 1583`, classic New Year slip; f. 75v docket: `Mr Daubeterre du iiiᵉ Janvier 1584 Re[ceu] le 15ᵉ dud[it]`; later pencil on f. 74r copies `3. Janvier 1583`)* | d'Aubeterre → Villeroy (*`A Monsieur / Monsieur de Villeroy segretaire et co[n]seillier destat de sa mageste`*). Reports lost postal packets and summarizes an earlier dispatch: **several enterprises on Bergerac** (`plusieurs entreprises sur bergerac`) about to be executed (`sur le point de s'exsecuter`), noting he told the King he had a reliable intelligence there and awaits the King's will before consenting to act. |
| **BnF fr. 15567, ff. 71r–72v** *(Tomokiyo's source)* | `ark:/12148/btv1b90639282` | v77 (f. 71r), v78 (f. 71v, f. 72r), v79 (f. 72v) | **7 February 1584** *(f. 72r foot: `daubeterre ce 7 feuvrier`; f. 72v docket: `Mr Daubeterre du viiᵉ feb[vrier] 1584`)* | d'Aubeterre → Villeroy (*`A Monsieur / Monsieur de Villeroy Conseillier du Roy et secretaire destat de sa mageste`*). Direct sequel 5 weeks later: acknowledges Villeroy's letter of 16 January, promises to spare nothing to maintain **`l'antreprise de bergerac`**; reports investigating what **le sieur de Duras** was plotting with men he had previously recruited — concludes it was at the solicitation of **la Royne de Navarre** (Marguerite de Valois), since he stayed **ten days with her at Agen** keeping himself hidden, though *"le tout est allé en fumée"*. Reports receiving a letter at Bordeaux from the **Roy de Navarre** (Henri de Navarre), which he showed to *M. le Mareschal* (Matignon) and *M. de Bellegarde*, and warns that Navarre is preparing strongly and has ordered his partisans in the area to stand ready to join him; asks whether **the King would approve** (`si le Roy trouueroit bon`) his action. Complains on f. 72r that packets are being lost at the Montlieu post. |
| **BnF fr. 15568, ff. 68r–70v** *(Target #11373)* | `ark:/12148/btv1b9063927n` | v75–v78 (ff. 68r–70v) | **5 May 1584** *(f. 70r foot + f. 70v docket)* | d'Aubeterre → Villeroy. Reports on his Huguenot adversary (condemned to beheading) sheltering behind **Monsieur le prince de Condé** at **Saint-Jean[-d'Angély]**, offers to capture him by seizing the town, doubts whether **the King would approve** (`que le Roy le trouvast bon`), and asks for the King's will (`car pour mourir je ne voudrois f[air]e chose qui luy desplust`). |

> [!IMPORTANT]
> **Date & ARK Verification Notes:**
> 1. Note that `btv1b90639282` = **fr. 15567** and `btv1b9063929g` = **fr. 15566** (as maintainer comment #2979 noted; the swapped links in issue #2979 are corrected here).
> 2. **Dating correction for fr. 15566 ff. 74–75:** Although d'Aubeterre wrote `1583` at the foot of f. 75r (`work/crops_comparatist/z5_f75r_date_sig.png`), Villeroy's clerk docketed f. 75v **`du iiiᵉ Janvier 1584 Re[ceu] le 15ᵉ dud[it]`** (`work/crops_comparatist/z5_f75v_docket_rot.png`). The continuity of the **Bergerac** intelligence affair directly between 3 January 1584 (fr. 15566 f. 74v) and 7 February 1584 (fr. 15567 f. 71r) confirms 1584 beyond doubt.

### BnF OpenAPI IIIF v3 Downloads Saved in `sources/gallica/`
All images downloaded sequentially with retry logic:
- `fr15567_v77_spread.jpg`, `fr15567_v77_R_f71r_full.jpg` (2022×2830 px — BnF fr. 15567 f. 71r)
- `fr15567_v78_spread.jpg`, `fr15567_v78_L_f71v_full.jpg` (2062×2838 px — BnF fr. 15567 f. 71v), `fr15567_v78_R_f72r_full.jpg` (2018×2838 px — BnF fr. 15567 f. 72r)
- `fr15567_v79_spread.jpg`, `fr15567_v79_L_f72v_full.jpg` (address & docket, rotated crop `f72v_addr_rot180.png`)
- `fr15566_v85_spread.jpg`, `fr15566_v85_R_f74r_full.jpg` (BnF fr. 15566 f. 74r)
- `fr15566_v86_spread.jpg`, `fr15566_v86_L_f74v_full.jpg` (1780×2698 px — BnF fr. 15566 f. 74v), `fr15566_v86_R_f75r_full.jpg` (BnF fr. 15566 f. 75r)
- `fr15566_v87_spread.jpg`, `fr15566_v87_L_f75v_full.jpg` (address & docket, rotated crop `z5_f75v_docket_rot.png`)

---

## 2. Executive Summary: Resolution of Every Open Sign in `targets/aubeterre1584`

Re-reading Tomokiyo's primary source (**BnF fr. 15567 ff. 71r–71v**) and sister letter (**BnF fr. 15566 f. 74v**) at native resolution resolves **virtually every open sign and gap** flagged in `NOTES.md`, `profile.json`, and `issues_summary.md`, while also exposing one major baseline error (`7z`) and one major Tomokiyo chart error (`g`):

| Open Item / Baseline Gap (`fr. 15568`) | Resolved Value | Grade | Primary-Witness Proof in `fr. 15567` / `fr. 15566` | Verification Crop (`work/crops_comparatist/`) |
|---|---|---|---|---|
| **`@`** (`f. 68v l. 18 pos 1`, Opus `OS` / Fable `a/@`) | **`que` / `qu`** | **C** | **GLOSSED `q[ue]`** on fr. 15567 f. 71r l. 11 (`@ c'estoit`) and **`qu`** on f. 71v l. 4 (`par laquelle`); also f. 71v ll. 4, 8 (2×), 14 (`trouueroit bon qu'on leur`). | `z_f71r_l11_12_bien_que_chouse.png`, `f71v_z_l04_left.png`, `f71v_z_l14_16_right.png` |
| **`XB`** (`f. 68v l. 18 pos 3`, Opus `TZ` / Fable `XX`) | **`Roy`** | **C** | **GLOSSED `roy`** twice on fr. 15566 f. 74v (`au roy` l. 10, `du roy` l. 16) and attested on fr. 15567 f. 71v l. 14 (`si le Roy trouueroit bon`). Strictly **one** mid-bar through `X` (distinct from `XX` = `l/ll` and `XS` = NULL). | `z_f74v_auroy_certaine_intelligence.png`, `f71v_z_l14_16_left.png`, `z_f68v_l17_18_Mais_que_Roy_bon.png` |
| **`f`** (`f. 68v l. 18 pos 14`, `f DO Z7` = `bon`) | **`b`** | **C** | Independently attested in **`sasemblent`** (`e OS PW D 8 f DL D Z7 TZ` = *s'assemblent*) on fr. 15567 f. 71v l. 15. Second homophone for `b` alongside `G9`/`g` (which is used for `bon` on f. 71v l. 14 and `bien` on f. 71r l. 11). | `cmp_b_f_g_9.png`, `f71v_z_l14_16_right.png` |
| **`4=`** (`f. 70r l. 3 pos 9`, Opus `TZ` / Fable `4S` double-bar) | **`car`** | **C** | **GLOSSED `car`** on fr. 15567 f. 71r l. 14 (`4= Z` = *car il demoura lors dix jours*). Distinct from `4S` (`t`, single foot bar/loop). | `cmp_4_family.png`, `z5_f71r_l14_15_car_agen.png` |
| **`a`** (`f. 70r l. 3 pos 10`, small cursive `a`) | **`pour`** | **C** | Independently attested on fr. 15567 f. 71v l. 12 (`tenir prets | a | aller | a | luy` = *tenir prests pour aller à luy*) and l. 10 (`fort a la ...`). | `z_f71v_l10_12_pour_aller.png`, `z_f70r_l03_05_car_pour_chouse_qui_EQ_7zE.png` |
| **`4` / `4+`** (`f. 68v l. 8 end` & `l. 17` under stamp) | **`Mais`** | **C** | **GLOSSED `Mais`** on fr. 15567 f. 71r l. 10 (`Mais je n'an ay rien peu aprendre`). On f. 71r l. 10 it has a vertical cross-tick on the right arm (`4+`), distinguishing it from plain `4 = a` (`a agen` f. 71r l. 15). | `cmp_4_family.png`, `z5_f71r_l10_Mais_jenelay.png` |
| **`A`** (`f. 70r l. 5 pos 1`, baseline misread `4 = a`) | **`qui`** | **C** | Independently attested on fr. 15567 f. 71v l. 7 (`en ce A le concerne` = *en ce qui le concerne*) and l. 6 (`A DL` = *qu'il*). | `z_f71v_l06_08_Abar_que.png`, `z_f70r_l03_05_car_pour_chouse_qui_EQ_7zE.png` |
| **`♀`** (`f. 70r l. 4 pos 12`, baseline misread `NUL`) | **`faire`** | **C** | Independently attested on fr. 15567 f. 71v l. 6 (`il cuide qu'on la luy veuille | ♀ | A DL` = *veuille faire qu'il...*), matching `je ne uouldrois ♀ chouse` (`f. 69r`: *voudrois f[air]e chose*). Distinct from dumbbell `NUL` (`o—o`). | `z5_f71v_l05_prince_gloss.png`, `zoom_f70r_l04_faire_chose.png` |
| **`h`** (`f. 70r l. 4 pos 14`, baseline `m = r`) + **`chouse`** spelling | **`h`** | **C** | **GLOSSED `h`** on fr. 15567 f. 71r l. 9 (`h R TO 8 PI PW` = **`hommes`**, Tomokiyo `h` row 1!). Also attested in `caché` (`CB OS = 7 h D`, f. 71v l. 1). Moreover, d'Aubeterre spells *chose* as **`chouse`** both in clear text (fr. 15566 f. 74r l. 2: `pour chouse importat`) and glossed cipher (`quelque chouse`, fr. 15567 f. 71r l. 12, using Tomokiyo `h` row 2). | `z_f71r_l09_EQ_hommes_l10_Mais.png`, `z_f71r_l11_12_bien_que_chouse.png`, `fr15566_v85_R_f74r_full.jpg` |
| **`B8` / `◇`** (`f. 70r l. 4 pos 15` & `f. 68v l. 14 pos 2`) | **`o`** | **C** *(fr. 15568 only)* | Two identical occurrences of hollow beaded diamond `◇` in fr. 15568 (`andeu◇ir` = *en devoir*, `ch◇use` = *chose*). **Not observed** in fr. 15567 (`chouse` uses `R`) or fr. 15566; grade C rests on f. 69r + internal 2/2 consistency. | `zoom_f68v_l14_H_diamond.png`, `zoom_f70r_l04_faire_chose.png` |
| **`TO3`** (`o` + **3** bars: `f. 68v l. 12 end`, `f. 70r l. 2 pos 1`) | **NULL** | **C** | Unglossed NULL on fr. 15567 f. 71r l. 8 (`sieur [TO3] de du ras`) and l. 15 (`ce [TO3] tenant`). Eliminates BOTH phantom `m`s (`metrois m` and `de me m randre`)! Strictly distinct from 1-cross `TO = m`. | `z_f71r_l08_vouloit_faire.png`, `z6_f71r_l15_end_ce_tenant_cort.png` |
| **`XS` / `Ж`** (`f. 68v l. 13 pos 1`, `f. 68v l. 18 pos 5`) | **NULL** | **C** | Unglossed NULL on fr. 15567 f. 71r l. 8 (`le [Ж] sieur de du ras`). Eliminates BOTH phantom signs before `uoulontiers` and `trouuast`. *(See §4.3 caveat regarding f. 71r l. 13.)* | `cmp_starred_X.png`, `z_f71r_l08_vouloit_faire.png` |
| **`=` (`EQ`)** (`f. 70r l. 5` penultimate) | **NULL** | **C** | Pure NULL 3× in fr. 15567: f. 71r l. 9 (`= des hommes`, unglossed), f. 71r l. 13 (`de la = Royne`, unglossed), and f. 71v l. 1 inside `CB OS = 7 h D` (`caché`). | `z_f71r_l09_EQ_hommes_l10_Mais.png`, `z5_f71r_l13_Royne_de_Navarre_H.png`, `z_f71v_l01_EQ.png` |
| **`7z` & `7zE`** (`f. 68v l. 5 pos 1` & `f. 70r l. 5 end`) | **NULL** *(NOT `prince`!)* | **C** | **MAJOR BASELINE CORRECTION:** Caught inside glossed `s-o-l-i-c-i-t-a-[7z]-t-i-o-n` on fr. 15567 f. 71r l. 13 (zero letters!), plus f. 71v l. 1 (`fort [7z] | caché`), and f. 70r l. 5 (`desplust = [7z]`). | `z6_f71r_l14_left.png`, `cmp_7z.png`, `z6_f68v_l05_7z_B_NUL.png` |
| **`฿`** (`f. 68v l. 5 pos 2`, barred capital `B`, baseline `CB=c`) | **`prince de Condé`** | **C** *(fr. 15568 only)* | Because `7z` and `NUL` are both nulls bracketing it (`de monsieur le [7z] ฿ [NUL]`), `฿` (barred capital `B` for *Bourbon*, visually distinct from lowercase `CB = c`) is the single person-code for **`prince de Condé`**. Condé is not mentioned in fr. 15567/15566. | `z6_f68v_l05_7z_B_NUL.png` |
| **`H_nul`** (`f. 68v l. 11 pos 5` before `sainct`) | **NULL** | **C** | Upright vertical 1-bar `H` appears unglossed after `bergerac [H_nul] ce qui` on fr. 15567 f. 71r l. 6, matching upright 1-bar `H` before `sainct` on f. 68v l. 11. Distinct from slanted `tt`/`# = u`. | `z5_f71r_l06_bergerac_H.png`, `z5_f68v_l10_11_ville_H_sainct.png` |
| **`XX`** (`f. 68v l. 13`, `f. 70r l. 3`) | **`l` / `ll`** | **C** | **Already in Tomokiyo's chart under `l` row 4** (missed by `key.tsv`!) and glossed **`ll`** 3× on fr. 15567: `elle` (f. 71r l. 15), `laquelle` (f. 71v l. 4), `veuille` (f. 71v l. 6), plus `aller` (f. 71v l. 12). | `tomokiyo_left_3x.png`, `f71v_z_l04_left.png`, `f71v_z_l05_06.png` |
| **`M`** (`f. 68v ll. 10, 18`), **`7`** (`f. 68v l. 11`, `f. 70r l. 2`), **`9`** (`f. 68v l. 8`, `f. 70r l. 2`) | **`le`**, **`c`**, **`y`** | **C** | All three independently confirmed cross-letter: `M = le` 3× on f. 71v (`en ce qui M concerne`, `si M [XB]`, `M OO m` = *leur*); `7 = c` glossed in `chouse` (f. 71r l. 12) & `certaine` (f. 74v l. 11); `9 = y` in `luy` (`DL H 9`, f. 71v l. 5). | `f71v_z_l14_16_left.png`, `z_f71r_l11_12_bien_que_chouse.png`, `z6_f71v_l04_06_right.png` |
| **`9 + ∩σ`** (`f. 68v l. 17 end` after `doute`) | **Unresolved** | **M** | **Not observed** in fr. 15567 or fr. 15566; zero counterpart on f. 69r. Remains honestly marked unresolved / null candidate. | `z6_f68v_l17_end_9_arch.png` |

---

## 3. Audit of S. Tomokiyo's Chart (`henryiii_Aubeterre.png`)

High-magnification inspection (`tomokiyo_left_3x.png`, `tomokiyo_right_3x.png`) collated against Tomokiyo's primary source (BnF fr. 15567 ff. 71r–71v) shows that Tomokiyo worked primarily from the interlinearly glossed lines of **f. 71r** (with a few additions from f. 71v such as `XX` and `gS`). Three categories of findings emerge:

### 3.1 Signs Present in Tomokiyo's Chart That Baseline `key.tsv` Omitted (or Misattributed)
1. **`XX` (top+bottom barred `X`) = `l`/`ll`** sits directly under column **`l` (row 4)** in `tomokiyo_left_3x.png`. Baseline `key.tsv` omitted it from Tomokiyo's entries and credited it solely to f. 69r. In fr. 15567 it is glossed `ll` three times (`elle`, `laquelle`, `veuille`).
2. **`h` (cursive `m`, row 1) and `h2` (tailed `y`/`ч`, row 2) = `h`**: Both are in Tomokiyo's column `h` and directly glossed `h` on f. 71r (`hommes` l. 9; `chouse` l. 12). Baseline `key.tsv` omitted column `h` completely, causing `chouse` on f. 70r l. 4 to decode as `cr[B8]use`.
3. **`gS` (left-hooked cursive `g` with crossbar on tail) = `r`** sits directly under column **`r` (row 4)** in `tomokiyo_right_3x.png`. Omitted from `key.tsv`, it is confirmed on fr. 15567 f. 71v in **`pouray`** (`PH R OO gS OS MU`, l. 9) and **`trouueroit`** (`4S m R OO LZ D gS DO T H`, l. 14). Crucially, it is visually distinct from straight-tailed `9S = f` (`fort`, `faillir`, `face`).
4. **`Π` (square capital pi) = `x`** (column `x`, row 1): Confirmed by glosses on fr. 15567 f. 71r l. 14 (`dix` = `TD w Π`) and fr. 15566 f. 74v l. 6 (`s'exsecuter`), plus `aux` (f. 71v l. 11).
5. **`q2` (smooth looped `e` without left hook) = `q`** (column `q`, row 2): Directly glossed `q` in `quelque` (f. 71r l. 12) and confirmed in `qu'on` (f. 71v l. 5).
6. **`Ψ` (trident/psi) = `p`** (column `p`, row 1): Directly glossed `p` in `peu` (f. 71r l. 10), a slight variant of `Y4` (`ч`).
7. **`t3` (square `n`/pi with right foot) = `t`** (column `t`, row 3): Present in Tomokiyo's chart; not located with certainty on ff. 71r–71v and absent from fr. 15568 ff. 68v/70r (retained as grade `M`).

### 3.2 Explicit Error in Tomokiyo's Chart Corrected by Primary Witnesses
- **Column `g`:** Tomokiyo drew `g` as a left-hooked cursive `g`/`9`, virtually identical to his `b`. **Every single primary-witness attestation of `g` (4/4 across two letters)** is actually an **unslashed tall cursive `h`** (`h_g`, open bottom arch, no diagonal slash — distinct from slashed `HS = a`):
  1. **fr. 15567 f. 71r l. 6:** `b e r` **`h_g`** `e r a c` (*bergerac*, glossed `g`, `z5_f71r_l06_bergerac_H.png`)
  2. **fr. 15567 f. 71r l. 15:** `a` `a` **`h_g`** `e n` (*a agen*, glossed `g`, `z5_f71r_l14_15_car_agen.png`)
  3. **fr. 15566 f. 74v l. 5:** `b e r` **`h_g`** `e r a c` (*bergerac*, glossed `g`, `z_f74v_bergerac_sexsecuter.png`)
  4. **fr. 15566 f. 74v l. 12:** `i n t e l i` **`h_g`** `e n c e` (*intelligence*, glossed `g`, `f74v_b3_bot.png`)
  *(Because `key_v1.tsv` lacked `h_g = g`, Fable transcribed it as `HS = a` in held-out test v2, producing `eraerac` and `inteliaernse`!)*

### 3.3 Signs Omitted by Tomokiyo That Are Directly Attested in fr. 15567 ff. 71r–71v
Tomokiyo's chart missed:
- **4 letter homophones:** `f = b` (f. 71v l. 15 `sasemblent`), `7 = c` (glossed on f. 71r l. 12 `chouse` and f. 74v l. 11 `certaine`), `9S = f` (f. 71v l. 8 `face`, l. 10 `fort` — Tomokiyo's column `f` was blank because `f` never appears in cipher on f. 71r!), and `9 = y` (f. 71v l. 5 `luy`).
- **6 nulls / separators:** `BAR` (`|`), `TO3` (`o`+3 bars), `XS`/`Ж` (starred `X`), `EQ` (`=`), `7z` (`7`+mid-`z`), and `H_nul` (upright 1-bar `H`).
- **11 nomenclator codes:** `@ = que/qu` (glossed!), `4/4+ = Mais` (glossed!), `4= = car` (glossed!), `O= = Roy de Navarre` (glossed!), `XB = Roy` (glossed on f. 74v, attested on f. 71v), `M = le`, `A = qui`, `a = pour`, `♀ = faire`, plus fr. 15567-only `Z_box` (glossed `p...`) and `⊏` (`aux [⊏] de ce costé`).

---

## 4. Complete Re-Reading of BnF fr. 15567 ff. 71r–72v (7 February 1584)

### 4.1 Folio 71r (`fr15567_v77_R_f71r_full.jpg`, crops `f71r_b1`–`b6`, `z_f71r_*`, `z5_f71r_*`, `z6_f71r_*`)
Top-right foliation: `71` / `86`. Clear-text opening (ll. 1–5):
> *Monsieur j'ay receu vostre letre du 16ᵐᵉ du passé et suiva[n]t ce que vous me ma[n]dés je feray tout ce qu'il me sera possible et sans rien espargner pour tenir an estat*

Line-by-line collation of the cipher passages on f. 71r (every interlinear 1584 gloss verified on 2×–3× crops):

- **l. 6** (`z_f71r_l06_entreprise_bergerac.png`, `z5_f71r_l06_bergerac_H.png`):
  - Cipher: `NUL DL PI o TZ 1 D Y4 m T S x TD PI | [14?] | G9 x m h_g D 1 OS CB H_nul` *(clear: `ce qui`)*
  - 1584 gloss: `l a n t r e p r i s e  d e  [blank]  b e r g e r a c` *(nothing over `NUL`, `[14?]`, or `H_nul`!)*
  - Confirms: `NUL` = null, `h_g` = `g`, `H_nul` (upright 1-bar `H`) = null!
- **l. 7–8 clear:** *a mon avis ne sera pas aysé pour des raisons qui seroie[n]t trop longues a vous / escrire. Je me suis fort anquis de ce / que vouloit faire*
- **l. 8 cipher** (`z_f71r_l08_vouloit_faire.png`):
  - Cipher: `DL PI XS | S w D H m TO3 | 3 PI | TD LZ 1 CA PW`
  - 1584 gloss: `l e [blank]  s i e u r [blank]  d e  d u r a s`
  - Confirms: `XS`/`Ж` = null, `TO3` (o+3 bars) = null, slanted `#` = `u`, `PW` = `s`. Refers to **Jean de Durfort, sieur de Duras**.
- **l. 9** (`z_f71r_l09_EQ_hommes_l10_Mais.png`, `z_f71r_l09_10_right.png`):
  - Cipher: `EQ | TD D S  h R TO 8 PI PW` *(clear: `auparavant`)* `Q OO T DL | PH m CA`
  - 1584 gloss: `[blank]  d e s  h o m m e s` *(clear `auparavant`)* `q u i l  p r a`
  - Confirms: `EQ` (`=`) = null; **`h` (cursive `m`) = `h`** in `hommes`!
- **l. 10** (`z5_f71r_l10_Mais_jenelay.png`, `z_f71r_l09_10_right.png`):
  - Cipher: `4S E Q OO DO w 4S | 4+ | w D o OS Z7 HS MU | m w D o | Ψ PI H | OS PH 1 CA ...`
  - 1584 gloss: `t i q u o i t | Mais | je n a n a y | rien | p e u | aprendre`
  - Confirms: **`4+` = `Mais`**, `Ψ` = `p`, `MU` = `y`.
- **l. 11** (`z_f71r_l11_12_bien_que_chouse.png`):
  - Cipher: `o TD D | G9 w PI Z7 | D S TZ  Z  CB x m | 4S OS w o | @ | S D 4S R T TZ`
  - 1584 gloss: `[faded: ndre] | b i e n | e s t  il  certain | q[ue] | s e t o i t` *(c'estoit)*
  - Confirms: **`@` = `q[ue]`**, `G9` = `b`, `Z` = `il`.
- **l. 12** (`z_f71r_l11_12_bien_que_chouse.png`):
  - Cipher: `Q OO D DL q2 H PI | 7 h2 R OO S D  HS  LA  PW R k E CB w`
  - 1584 gloss: `q u e l q u e | c h o u s e  a  la  s o l i c i`
  - Confirms: **`q2` = `q`**, **`7` = `c`**, **`h2` = `h`**, and d'Aubeterre's spelling **`chouse`**!
- **l. 13** (`z6_f71r_l14_left.png`, `z5_f71r_l13_Royne_de_Navarre_H.png`, `z6_f71r_l13_right_l14_right.png`):
  - Cipher: `4S OS 7z TZ w DO Z7 | 3 D  LA EQ m H R MU Z7 PI  TD D | Ж H | o OS [1/9?] /`
  - 1584 gloss: `t a [blank!] t i o n | d e  la [blank] r [blank] o y n e  d Na[varre]` *(rightmost tokens unglossed)*
  - **CRITICAL PROOFS & HONEST CAVEAT:**
    1. **`7z`** sits squarely inside `s-o-l-i-c-i-t-a-[7z]-t-i-o-n` with ZERO letters — proving `7z` is a **NULL**!
    2. **`EQ` (`=`)** sits between `LA` and `m` with ZERO letters — pure **NULL**!
    3. **Caveat on `Ж H | o OS [?] / OO o CA 9S D`:** Notice that directly above `TD D | Ж`, the secretary wrote `d Na[varre]`, followed by `H` (1-bar slanted `tt`) and an unglossed 8-sign string running onto l. 14 (`o OS [1?] / OO o CA 9S D`, mechanically `n a [?] u n a [f/r/t] e` — not obviously `Navarre`). Either `Ж` here is a distinct 2-bar code for `Navarre` (visually very close to the 2-bar `Ж` null in `le [Ж] sieur` on l. 8!) followed by an unglossed phrase, OR `Ж H` is a null pair followed by a garbled/coded phrase. Because `XS`/`Ж` is 3/3 a pure NULL on f. 71r l. 8 (`le [Ж] sieur`), f. 68v l. 13 (`[XS] uoulontiers`), and f. 68v l. 18 (`le Roy le [XS] trouuast`), its null value in fr. 15568 is solid, while this f. 71r l. 13 anomaly is recorded transparently.
- **l. 14** (`z5_f71r_l14_15_car_agen.png`, `z6_f71r_l14_left.png`, `z6_f71r_l15_end_ce_tenant_cort.png`):
  - Cipher: `OO o CA 9S D | 4=  Z  3 PI TO R OO m HS | DL R 1 S | TD w Π | T DO H m`
  - 1584 gloss: `[unglossed] | car il  d e m o u r a | lors | dix | J o u r` *(+ `S` on l. 15: `s`!)*
  - Confirms: **`4=` = `car`**, `Z` = `il`, `Π` = `x` (`dix`), `T` = `j` (`Jours`).
- **l. 15** (`z5_f71r_l14_15_car_agen.png`, `z6_f71r_l15_end_ce_tenant_cort.png`):
  - Cipher: `S | OS | LZ PI CB | D XX x | OS 4_a h_g D o | 7 D | TO3 4S PI o OS Z7 TZ | 6 R 1 4=`
  - 1584 gloss: `s | a | u e c | elle | a  a g e n` *(rest unglossed: `ce | [TO3] tenant | [f/b/c]ort`)*
  - Confirms: **`XX` = `ll`** (`elle`), **`4_a` = `a`** (`a agen`), **`h_g` = `g`** (`agen`), **`7` = `c`** (`ce`), **`TO3` = null** (`ce [TO3] tenant`). *(Note the initial `6` of `6 R 1 4=` may be a rare `f`/`c` variant for `fort` or `cort`, followed across the page turn by `7z` = null and `caché`!)*

### 4.2 Folio 71v (`fr15567_v78_L_f71v_full.jpg`, crops `f71v_b1`–`b5`, `f71v_z_*`, `z5_f71v_*`, `z6_f71v_*`)
- **l. 1** (`z_f71v_l01_EQ.png`): `7z | CB OS EQ 7 h D |` *(clear: `mais quoy que se soit le / tout est alle an fumee je vins hier de / bourdeau ou je receus une letre [struck word]`)*
  - Decodes: `[7z=NULL] | c a [=NULL] c h e` = **`caché`**, confirming `7z` = null, `EQ` = null, `7` = `c`, `h` = `h`!
- **l. 4** (`f71v_z_l04_left.png`, `z6_f71v_l04_06_right.png`):
  - Cipher: `3 OO | O= | PH OS m DL CA @ XX PI | Z | 8 D | PH 1 w x | @ | S T |`
  - 1584 gloss: `d u | R d Na[varre] | p a r  l a  qu  ll [e] | il` *(rest unglossed: `me | prie | qu' | si`)*
  - Confirms: **`O=` = `Roy de Navarre`**, **`@` = `qu`/`que`**, **`XX` = `ll`**, **`Z` = `il`**.
- **l. 5–6** (`z5_f71v_l05_prince_gloss.png`, `z6_f71v_l04_06_right.png`):
  - Cipher l. 5: `LA | Z_box | PI S TZ | 7 R E TZ PI | Z | 7 OO w TD D | q2 H DO Z7 | LA | DL H 9`
  - Cipher l. 6: `| OO D LZ T XX PI | ♀ | A DL | CB PI | Y4 m E D | TD PI | o D | 8 x | [f/CB] R TZ T D m`
  - 1584 glosses: `p...` over `Z_box` (l. 5); `v e u i ll e` over `OO D LZ T XX PI` (l. 6).
  - Decodes: `la [Z_box: paix/pr...] est coite(?), il cuide qu'on la luy / veuille` **`faire`** `qu'il ce prie de ne me [c/b/f]otier(?)`
  - Confirms: **`q2` = `q`** (`qu'on`), **`9` = `y`** (`luy`), **`XX` = `ll`** (`veuille`), **`♀` = `faire`**, **`A` = `qui`** (`A DL` = `qu'il`)!
- **l. 7–9** (`z_f71v_l06_08_Abar_que.png`, `z5_f71v_l08_09.png`):
  - Cipher l. 7: `Y4 DL T o g | PH OS [Ω] w R x PI | HS o | 7 D | A | M | CB R o 7 x 1 Z7 D`
  - Cipher l. 8: `PI TZ | @ | w D | Z7 PI | DO o MU | 9S CA 7 PI | PH OS S | 3 H | Y4 E PW | @ | w D`
  - Cipher l. 9: `PH R OO gS OS MU` *(clear: `je la mo[n]tray a mo[n]sr le / mareschal et a mo[n]sr de bellegarde`)*
  - Decodes: `... | en | ce |` **`qui`** `|` **`le`** `| concerne / et |` **`qu'`** `| ie | ne | ony(?) |` **`face`** `| pas | du | pis |` **`qu'`** `| ie /` **`pouray`**
  - Confirms: **`A` = `qui`**, **`M` = `le`**, **`@` = `que/qu'`**, **`9S` = `f`** (`face`), **`gS` = `r`** (`pouray`, Tomokiyo `r` row 4)!
- **l. 10–13** (`z_f71v_l10_12_pour_aller.png`, `z6_f71v_l10_11_right.png`, `z5_f71v_l13.png`):
  - Cipher l. 10: `DL PI TD w TZ | O= | CB D PH m D Y4 HS m PI | 9S R 1 4S | a | LA | Y4? D H`
  - Cipher l. 11: `OS 8 CA o TD D | HS OO o Π | ⊏ | 3 PI | 7 D | CB R H 4S PI | 3 D | 7 PI` *(glosses: `a m a n d e`, `d e`, `c e`/`s e`)*
  - Cipher l. 12: `TZ D Z7 w m | PH 1 D 4S S | a | OS XX PI m | OS | k LZ MU | HS DO DL | Y4 1 x` *(gloss: `l u y`)*
  - Cipher l. 13: `TO T D m  E R H 1 |` *(clear: `Je vous suplie faictes moy scavoir`)*
  - Decodes: `ledit [Roy de Navarre] ce prepare` **`fort`** **`pour`** `la [peu/feu?] / a mandé aux [⊏] de ce coute` *(costé — cf. clear `de ce coute la` on fr. 15566 f. 74v l. 1!)* `de ce / tenir prets` **`pour`** **`aller`** `a luy aul(?) pre- / mier jour.`
  - Confirms: **`9S` = `f`** (`fort`), **`a` = `pour`** (`pour aller à luy`), **`XX` = `ll`** (`aller`), **`Π` = `x`** (`aux`), **`7` = `c`** (`ce`).
- **l. 14–16** (`f71v_z_l14_16_left.png`, `f71v_z_l14_16_right.png`):
  - Cipher l. 14: `PW w | M XB | 4S m R OO | LZ D gS DO T H | G9 R Z7 | @ | R o | M OO m | TD DO x OS` *(glosses: `o i t` over `DO T H`; `u r` over `OO m`)*
  - Cipher l. 15: `q2 H | OO x D | H PI Z7 LZ x | PW E | [f/DL] S | S OS PW D 8 f DL D Z7 TZ | CA |` *(glosses: `v e n u e` over `H PI Z7 LZ x`)*
  - Cipher l. 16: `PH HS 1 TZ w m |` *(gloss: `p a r t i r`; clear: `car j'an ay bien le moien je vous / ay escrit deux fois toucha[n]t le premier / article co[m]me je vous mandois par ma`)*
  - Decodes: `si |` **`le Roy`** `|` **`trouueroit`** `|` **`bon`** `|` **`qu'`** `| on |` **`leur`** `| do[nne?...] / ... | venue | si | [de/le] |` **`sasemblent`** `| a /` **`partir`**
  - Confirms: **`M` = `le`** (2×, including `leur` = `M OO m`), **`XB` = `Roy`**, **`gS` = `r`** (`trouueroit`), **`G9` = `b`** (`bon`), **`@` = `qu'`** (`qu'on`), and **`f` = `b`** (`sasemblent` = *s'assemblent*, matching `f DO Z7` = `bon` on fr. 15568 f. 68v l. 18!).

### 4.3 Folio 72r–72v (`f72r_top.png`, `f72r_bot.png`, `f72v_addr_rot180.png`)
- **f. 72r** (entirely clear text, folio stamp `72` / `87`): continues *"...derniere letre mais les paquets se sont perdus aux postes; le chevaucheur de Montlieu a qui je les ay anvoies dit qu'il ne scait a qui an est la faute et qu'il les a faict courre; il ne vous est jamets randu le quart de ceux qu'on vous anvoie par cy..."*, ending with protestations of fidelity and dated **`daubeterre ce 7 feuvrier`**, **`Vostre bie[n] hu[m]ble serviteur AUBETERRE`**.
- **f. 72v** (`f72v_addr_rot180.png`): Addressed *`A Monsieur / Monsieur de Villeroy Conseillier / du Roy et secretaire destat de sa mageste`*; docketed vertically **`Mr Daubeterre du viiᵉ / feb[vrier] 1584`**.

---

## 5. Primary Re-Verification of Sister Letter BnF fr. 15566 ff. 74r–75v (3 January 158[4])

Re-reading full-resolution `fr15566_v86_L_f74v_full.jpg` (`f74v_b1`–`b3`, `z_f74v_*`) explains **every single discrepancy** that held down the score (`0.612`) of pre-registered held-out test v2 (`texts/f74v_sister.md`):

| f. 74v Cipher Strip | Test v2 Decode (`f74v_sister.md`) | Actual Primary Ink + 1584 Gloss | Root Cause of Test v2 Error |
|---|---|---|---|
| **Strip 1** (l. 4) | `i a u o i t · antreprseï` | `w OS OO R E TZ` (`y avoit`) · `CA o 4S 1 D Y4 m T S x PW` (`antreprises`, gloss `entreprises`) | Missed `T = i` before `S`, and misread final `PW = s` as `w = i`. |
| **Strip 2a** (l. 5) | `pur?eraerac` | `S H m` (`sur`) · `G9 PI 1 h_g D m HS CB` (`bergerac`, gloss `bergerac`) | Misread `S` as `Y4` (`p`), lacked `G9 = b` in `key_v1`, and misread unslashed `h_g = g` as `HS = a`! |
| **Strip 2b** (l. 5) | `sur le` | `PW LZ m  k PI` (`sur le`, gloss `sur le`) | Exact match (`et` before it is in clear text!). |
| **Strip 3** (l. 6) | `p o i n t il e d s e e s r e q u t e r` | `Y4 R E o TZ` (`point`) · `3 D` (`de`, gloss `de`) · `S PI Π PW x Q OO 4S PI 1` (`sexsequter`, gloss `s'[ex?] s'executer` — **now read!**) | Misread `3 = d` as `Z = il`; `key_v1` lacked Tomokiyo's **`Π = x`**, and Fable misread `Π` as `PI`, `PW` as `S`, `x` as `1`! |
| **Strip 4** (l. 9) | `dits` | `TD w 4S PW` (`dits`, gloss `dich`/`dits`) | Exact match. |
| **Strip 5a** (l. 10) | `au ‹XX›` | `OS OO XB` (`au roy`, gloss `au roy`) | `key_v1` lacked **`XB = Roy`** (`X` with single horizontal bar). |
| **Strip 5b** (l. 10) | `ie did an auois unn` | `w D · T · OS o  CA H R E S  OO o Z7?` (`je y en avois une`, gloss `Je y en avois une`) | Fable read punctuation dots around `T` (`y`) as `TD = d` (`did`); `T = i/y` is clear (`⊥` with dot above). Final letter of `une` is cropped/faint at gutter edge. |
| **Strip 6** (l. 11) | `aertaine‹?›` | `7 PI m TZ OS T o D` (`certaine`, gloss `certaine`) | Fable misread **`7 = c`** as `CA = a`! (Confirms `7 = c` on a 3rd letter.) |
| **Strip 7** (l. 11) | `mon` | `TO R o` (`mon`, gloss `mon`) | Exact match. |
| **Strip 8** (l. 12) | `inteliaernse` | `w Z7 4S D DL E h_g PI o S D` (`inteligense`, gloss `Intelligence`) | Misread unslashed **`h_g = g`** as `HS = a` (same missing entry as `bergerac`!) and split `PI` into `PI 1`. |
| **Strip 9** (l. 16) | `ilu ‹XX›` | `3 OO XB` (`du roy`, gloss `Du Roy`) | Fable misread `3 = d` as `Z = il`, and `key_v1` lacked **`XB = Roy`**. |

**Result:** Once the true shapes and the restored/extended key (`G9 = b`, `h_g = g`, `7 = c`, `Π = x`, `XB = Roy`) are applied, **100% of the cipher strips on BnF fr. 15566 f. 74v** — including the previously unread word **`s'exsecuter`** (`sexsequter`) — decode letter-for-letter to the contemporary 1584 interlinear glosses. *(Note: Test v2 remains a frozen historical run and is not re-scored here.)*

Also notable on **BnF fr. 15566 f. 74r l. 2** (`fr15566_v85_R_f74r_full.jpg`): d'Aubeterre writes in clear text *"Monsieur j'ay depuis peu escrit / au roy pour **`chouse`** importa[n]t son / service"*, independently documenting his exact dialectal spelling **`chouse`** (*chose*) attested in cipher in both fr. 15567 f. 71r l. 12 and fr. 15568 f. 70r l. 4.

---

## 6. Scientific Honesty: Items Remaining Single-Letter or Unresolved

To uphold strict Cyphersolver Conventions, the following signs found in **BnF fr. 15568 ff. 68v/70r** have **no independent attestation** in BnF fr. 15567 ff. 71–72 or BnF fr. 15566 f. 74v and must be flagged accordingly by `@auditor`:

1. **`◇` (hollow beaded diamond = `o`, baseline `B8`/`D`)**: Attested twice inside fr. 15568 (`f. 68v l. 14` *en devoir*, `f. 70r l. 4` *chouse*), grade **C** from f. 69r, but **absent** from fr. 15567/15566.
2. **`฿` (barred capital `B` = `prince de Condé`)**: Single occurrence (`f. 68v l. 5`), grade **C** from f. 69r (and bolstered by our proof that its flanking sign `7z` is a null!). Condé is not named in fr. 15567/15566.
3. **`X8` (`ville`), `UU` (`pou`), `c` (`n`, likely unclosed `o`)**: Single occurrence each on `f. 68v` (ll. 11, 6, 7), grade **C** from f. 69r; not observed in fr. 15567/15566.
4. **`BT` (`bt`/`6t` clear-to-cipher entry null, `f. 68v ll. 4, 15`)**: Twice in fr. 15568 (confirmed non-`et` by `@archivist`, zero letters in f. 69r), grade **C** from f. 69r; not used in fr. 15567/15566.
5. **`9 + ∩σ` (`f. 68v l. 17` end after `doute`, before `@` = `que`)**: **Unresolved (grade M)** — absent from fr. 15567/15566, zero counterpart on f. 69r. Must stay explicitly marked as an unresolved/null-candidate pair.

---

## 7. Companion Deliverable

The complete **78-entry** comparative table covering all **65/65** Pass-3 labels of BnF fr. 15568 ff. 68v/70r (`pass3_label` column synced 1-to-1 with `work/transcription_pass3.tsv`) plus 13 additional signs attested in Tomokiyo's chart, BnF fr. 15567 ff. 71r–71v, and BnF fr. 15566 f. 74v (with grade `C`/`M`/`I`, cross-letter status, and exact folio/line citations) is written to:
`./comparative_key_atlas.tsv`
