# Archivist & Clear-Text Paleographer Report — Cyphersolver Catalogue #11373
**Target:** `targets/aubeterre1584` — David Bouchard, vicomte d'Aubeterre, to Nicolas de Neufville, seigneur de Villeroy, **5 May 1584**  
**Manuscript:** Bibliothèque nationale de France (BnF), Département des Manuscrits, **Français 15568, ff. 68r–70v**  
**Prepared by:** `@archivist` (Primary BnF IIIF verification & archival literature audit)

---

## 1. Archival Identifiers, Primary Scans & Citation Metadata

| Field | Verified Value |
|---|---|
| **Repository & Shelfmark** | Bibliothèque nationale de France, Département des Manuscrits, Français 15568, ff. 68r–70v |
| **Volume Title (BnF Catalogue)** | *Recueil de lettres, pour la plupart originales, et autres pièces, relatives à l'histoire de France, principalement sous les règnes de Charles IX, Henri III, Henri IV et Louis XIII (1477–1657). XXIX. Règne de HENRI III (1584, avril–décembre).* (230 ff.) |
| **BnF Archives et Manuscrits Notice** | `http://archivesetmanuscrits.bnf.fr/ark:/12148/cc459423/cd0e7448` |
| **Gallica Persistent ARK** | `https://gallica.bnf.fr/ark:/12148/btv1b9063927n` |
| **BnF IIIF Presentation v3 Manifest** | `https://openapi.bnf.fr/iiif/presentation/v3/ark:/12148/btv1b9063927n/manifest.json` |
| **Digitisation Note** | *"Numérisation effectuée à partir d'un document de substitution"* (grayscale scan from archival microfilm; online 2012/04/30) |
| **Related Sibling Volumes (Verified ARKs)** | BnF fr. 15567 (Tomokiyo source, ff. 71–72, 7 Feb 1584): `ark:/12148/btv1b90639282` (`cc459423/cd0e7232` est.); BnF fr. 15566 (sister letter, f. 74v, 1583/4): `ark:/12148/btv1b9063929g` (`cc459423/cd0e7017`) |

### Exact BnF IIIF Image v3 Mapping (Views 75–78)

| Gallica View | Native Spread Size | IIIF Image v3 Service Base URL | Left Page | Right Page |
|---|---|---|---|---|
| **View 75** (`f75`) | 9645 × 6814 px | `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f75` | f. 67v (preceding letter docket, `du iiijᵉ de May 1584` [?1579]) | **f. 68r** (active `68` / crossed `89`; clear-text opening, 17 lines) |
| **View 76** (`f76`) | 9649 × 6814 px | `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f76` | **f. 68v** (clear ll. 1–4 + cipher ll. 4–18, period glosses on ll. 15–17) | **f. 69r** (active `69` / crossed `90.`; contemporary 1584 secretary decipherment, 10 lines; bottom edge of f. 70r peeks below!) |
| **View 77** (`f77`) | 9654 × 6817 px | `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f77` | **f. 69v** (blank verso of inserted decipherment leaf) | **f. 70r** (active `70` / crossed `91.`; clear l. 1 + cipher ll. 1–5 + clear closing ll. 6–23 + 3-line bottom-left postscript + `daubeterre ce 5 may`) |
| **View 78** (`f78`) | 9653 × 6814 px | `https://openapi.bnf.fr/iiif/image/v3/ark:/12148/btv1b9063927n/f78` | **f. 70v** (mail folds, wax seal remnants, upside-down address to Villeroy, sideways chancery docket) | f. 71r (active `71` / crossed `92.`; unrelated Parlement letter) |

*Note on local vs. native IIIF verification:* All crops saved under `work/crops_archivist/`. In addition to the pre-fetched scans in `sources/gallica/`, native full-resolution IIIF v3 `/max/` regions were fetched directly for `f. 69r` (`native_f69r_block.jpg`, 1785×1533), `f. 70v` address & docket (`native_f70v_addr_docket.jpg`, 1158×919), `f. 70r` bottom-left postscript & date (`native_f70r_postscript_date.jpg`, 1930×476), and `f. 68r` text (`native_f68r_text.jpg`, 1500×2296). No boxes or colour overlays were drawn on any image.

---

## 2. Codicological, Foliation, Date & Addressee Verification

### 2.1 Physical Structure (Bifolium + Inserted Decipherment Leaf)
Inspection of spreads `v75`–`v78` confirms the exact codicological assembly:
1. **Original Letter Bifolium (`ff. 68` + `70`):** Folios 68 and 70 form a single folded bifolium of identical height and width, written throughout in David Bouchard d'Aubeterre's own rapid italic-chancery hand. Folio 70v preserves deep horizontal letter-folding creases (folded in horizontal bands for postal dispatch), two dark wax-seal remnants (left and right of the address panel), and a small paper tear/slit where the seal was broken.
2. **Inserted Contemporary Decipherment Leaf (`f. 69`):** Folio 69 is a **separate single sheet**, mounted into the binding on a narrow paper guard visible in the gutter of view 77 (`v77_spread.jpg`). It is **slightly shorter vertically** than f. 70: consequently, on view 76 (`f69r_bottom_peek.png`), the lowest margin of f. 70r (`nouuelles  daubeterre ce 5 may`) visibly peeks out beneath the bottom edge of f. 69r. Folio 69 carries two horizontal fold lines dividing it into thirds (consistent with having been folded inside d'Aubeterre's letter by Villeroy's secretariat upon decipherment).
3. **Two Historical Foliation Layers:** Zoomed crops (`f68r_folio_stamp.png`, `f69r_folio_stamp.png`, `f70r_folio_stamp.png`) show two ink folio numbers at the upper-right corner of every recto, continuing unbroken onto f. 71r:
   - **f. 68r:** `68` (active) next to cancelled `89̶`
   - **f. 69r:** `69` (active) next to cancelled `90̶.`
   - **f. 70r:** `70` (active) next to cancelled `91̶.`
   - **f. 71r:** `71` (active) next to cancelled `92̶.`
   This definitively confirms the shelfmark **ff. 68r–70v** and refutes issue #2978's erroneous reference to view 76 as "ff. 69v–70r".
4. **Library Ownership Stamps:** Circular `BIBLIOTHÈQUE ROYALE` ink stamps (crowned fleur-de-lis / royal monogram) appear on **f. 68v** (ll. 17–18), **f. 69r** (immediately below l. 10 `voudrois`), and **f. 70r** (l. 19 over `requis`), confirming that f. 69 was already bound in sequence between f. 68 and f. 70 before the early modern royal library stamping and both foliation campaigns.

### 2.2 Verification of f. 69v (Blank Verso Check)
Inspection of `fr15568_v77_L_f69v.jpg` and its contrast-stretched derivative (`f69v_enhanced.png`, plus `f69v_ink_mark.png`) confirms that **f. 69v is completely blank of text**:
- The faint reversed lines visible in the upper half are solely ink show-through (bleed-through) from the 10 lines on f. 69r.
- There are two horizontal fold creases, damp/foxing spotting along the top-left edge, and one small dark curved ink transfer/speck near the right-middle margin (`f69v_ink_mark.png`, ~4 mm, no letterforms).
- Along the far right gutter edge of view 77 left, the inner left margin of f. 70r is visible protruding beside the paper guard. No endorsement, cipher note, or archival annotation exists on f. 69v.

### 2.3 Date, Place, Signature & Addressee Verification
- **Date (`5 May 1584`, NOT 3 May):**
  - At the bottom left of **f. 70r** (`native_f70r_postscript_date.jpg`, `f70r_date_sig_zoom.png`, and peeking under f. 69r in `f69r_bottom_peek.png`): **`daubeterre ce 5 may`**. The digit has a clear flat-curved horizontal top bar, angled short neck, and open rounded lower bowl—unmistakably Arabic **`5`**, not `3`.
  - In the contemporary chancery docket on **f. 70v** (`native_f70v_docket_upright.png`, `zoom_f70v_docket.png`, rotated 90° CCW):
    ```
    Mʳ Daubeterre
    du 5ᵉ May
    1584 Re[ceu]
    le x[ij/iij/v]ᵉ [uncertain receipt day]
    ```
    The digit **`5`** in `du 5ᵉ May` is paleographically identical to the **`5`** in **`1584`** immediately below it. The preposition **`du`** is fully legible (clearing `profile.json`'s `"du(?)"`).
  - **Receipt day (explicitly marked uncertain):** Line 4 reads `le` followed by a large looped 16th-century French chancery Roman **`x`** (`10`), two compressed minims (possibly `ij`, `iij`, or `v`/`u`), and a heavy sweeping superscript **`ᵉ`** flourish—hence `xijᵉ` (12 May), `xiijᵉ` (13 May), or `xvᵉ` (15 May), corresponding to a plausible 7–10 day courier transit from Aubeterre-sur-Dronne to the Court. Because the minims between `x` and superscript `ᵉ` cannot be separated with certainty, the exact receipt day must remain marked **uncertain** (`le x[ij/iij/v]ᵉ`).
- **Signature (`AUBETERRE`):** On f. 70r (`native_f70r_postscript_date.jpg`), d'Aubeterre signs **`AUBETERRE`** (without `D-`) in large sweeping calligraphic capitals/mixed letters, identical stroke-for-stroke to his signature on BnF fr. 15567 f. 72 (`sources/henryiii_AubeterreSig.png`, dated `daubeterre ce 7 feuurier`).
- **Addressee (`f. 70v`, rotated 180° upright, `native_f70v_address_upright.png`):** Written in d'Aubeterre's own hand (with his characteristic spellings `an` for *en*, `mageste` with `g`, and single-`l` `Vileroy`):
  ```
  A Mōsieur
  Mōsieur de vileroy cōse[ille]ʳ
  du roy an sō priue cōseil
  et secretaire destat de
  sa mageste
  ```
  Expanded: *À Monsieur, Monsieur de Villeroy, conseiller du Roy en son privé conseil et secrétaire d'Estat de Sa Majesté* — **Nicolas de Neufville, seigneur de Villeroy** (1543–1617).

---

## 3. Complete Clear-Text Transcriptions (ff. 68r, 68v, 70r, 70v)

*Conventions:* Line breaks follow the manuscript. Nasal macrons (`ā`, `ē`, `ī`, `ō`, `ū`) are preserved diplomatically and expanded in square brackets `[n]`/`[m]` where helpful; clipped gutter letters are supplied in `[ ]`; uncertain readings are marked `[?]`.

### 3.1 Folio 68r (Opening Clear Text — 17 lines; `native_f68r_top.png`, `native_f68r_bottom.png`)

**Diplomatic transcript:**
```
1  Monsieur  Je vous ay escrit du dernier
2  dauril et suplie quil vous pleust me
3  fauoriser anuers sa mageste affinque
4  je peusse jouir de la pansion quil
5  ma accordee  lasseurāce que jay
6  de lhōneur que vous me faictes
7  de maimer me dōne sertitude que
8  vous antandres a ma suplication
9  Je vous touchoy aussi du faict de
10 maissac et des paquets despagne
11 et vous ay anuoie un double de letre
12 de maillac par ou vous verres an quel
13 estat est ce premier chef.
14 Jay tousjours eu mōsieur depuis
15 que la chābre est an guiēne
16 un facheus prosses deuāt eulx cōtre
17 un huguenot qui mi fit aller cuidāt
```
*Paleographic notes on f. 68r:*
- l. 5: `lasseurāce` = *l'asseura[n]ce* (macron over `a`).
- l. 6: `lhōneur` = *l'ho[n]neur*; l. 7: `dōne` = *do[n]ne*; `sertitude` spelled with initial long `ſ`.
- l. 9: `touchoy` = archaic 1st-sg. imperfect (*je vous touchois*).
- ll. 10 & 12: Note the orthographic contrast between **`maissac`** (l. 10, clear double descending long `ſſ`) and **`maillac`** (l. 12, clear double ascending `ll`), referring either to two linked matters/correspondents or to a spelling slip for the same southern person/place (*Maillac* / *Meyssac*) tied to intercepted or relayed *paquets d'Espagne*.
- l. 15: `chābre` (*cha[m]bre*, slight ink retouch on `b`), `guiēne` (*guie[n]ne*).
- l. 16: `deuāt` (*deua[n]t*), `cōtre` (*co[n]tre*, tight at right edge); l. 17: `cuidāt` (*cuida[n]t*, "believing/supposing").

### 3.2 Folio 68v Clear-Text Opening & Embedded Clear Spans (`f68v_clear_top.png`, `zoom_f68v_l04_bouclier.png`, `zoom_f68v_l14_end.png`, `zoom_f68v_l15_start.png`, `zoom_f68v_l16_start.png`)

**Clear-text opening (ll. 1–4):**
```
1  an auoir meilleur marche que dautre[s]
2  juges  toutesfois je lay faict cōdan[ner]
3  dauoir la teste trāchee  il faict son
4  bouclier [crossed bt-sign] ∴ [CIPHER BEGINS: de monsieur le...]
```
- **Critical Correction to `NOTES.md` (the `bt`-ligature at clear-to-cipher boundaries):** `NOTES.md` previously read the glyph after `bouclier` on l. 4 as plain-text `"et"` (`"il faict son bouclier et"`). Direct comparison with every plain-text `et` in d'Aubeterre's hand (f. 68r ll. 2, 10, 11; f. 68v l. 14 end `zoom_f68v_l14_end.png`; f. 70r l. 21; f. 70v l. 4) shows that d'Aubeterre ALWAYS writes plain `et` as low lowercase `e` + crossed `t`. By contrast, **`zoom_f68v_l04_bouclier.png`** (after `bouclier`) and **`zoom_f68v_l15_start.png`** (after `m'an serois`) display the **exact same tall two-stem crossed `6t`/`bt`-ligature** in two positions where French syntax **forbids** `et` (*"il faict son bouclier de Monsieur le prince de Condé"* and *"et m'an serois presques asseurer"*). It is therefore **not plain `et`**, but a **cipher null / clear-to-cipher entry sign**.
- **Embedded clear-text spans inside the f. 68v cipher block:**
  - l. 7 (start): `a lauanture` *(no `d`, unlike f. 69r `aladuanture`)*
  - l. 12 (start): `a quoy`
  - l. 14 (end, `zoom_f68v_l14_end.png`): `et` *(genuine plain-text `et`, confirming Fable 5.2 against Opus 5.5's `E TZ`)*
  - l. 15 (start, `zoom_f68v_l15_start.png`): **`m'an serois`** *(clearly written with a small dot/apostrophe mark above `a` and final long `s`—NOT `m'au seroit` as in `NOTES.md`/`reading.md`! Followed immediately by the crossed `bt`-ligature null/transition sign)*
  - l. 16 (start, `zoom_f68v_l16_start.png`): **`~~auparauāt~~`** *(clear word `auparaua[n]t`, **explicitly struck through** with a diagonal pen-stroke from bottom-left to top-right, and rightly omitted by the secretary on f. 69r)*

### 3.3 Folio 70r Clear-Text Transition, Closing, Signature & Bottom-Left Postscript (`f70r_header_l1.png`, `f70r_clear_mid.png`, `f70r_clear_bottom.png`, `zoom_f70r_l11_anuoes.png`, `zoom_f70r_l15_jaysay.png`, `native_f70r_postscript_date.jpg`)

**Transition into second cipher block (l. 1):**
```
1  honores moy tant mōsieur ∴ [CIPHER: de me randre... through l. 5]
```
*(Note: single `n`, no written accent on `honores`, macron over `o` in `mōsieur`, followed by 3-dot divider `∴`.)*

**Clear-text closing (ll. 6–23):**
```
6  Je parts presantemāt pour
7  man aller a sainctes car ma partie
8  qui se nōme la roche chalais a
9  mis antre les mains des jans du
10 roy certais escrits que je luy ay
11 ci deuāt āuoies par ou il pretāt
12 que je laye vouleu cōbatre sur quoy
13 il me faut aller respōdre  un mot
14 de recōmandation de vostre part
15 me seruiroit infinemāt  jay say [?seu]
16 mōsieur ce que vous an fites depuis quils
17 estoiēt a perigeus de quoy je vous suis
18 de tant plus oblige que je ne vous
19 an auoy poīt requis  cōtinues moy
20 tousjours sil vous plaict vostre amitie
21 car je suis et demeureray jusques a la fin
22                         vostre hūble seruiteur
23                         AUBETERRE
```
*Paleographic notes on f. 70r clear text:*
- l. 6: `presantemāt` (*presantema[n]t*); l. 8: `nōme` (*no[m]me*); **`la roche chalais`** unambiguously names d'Aubeterre's Huguenot adversary.
- l. 10: `certais` carries a nasal macron over `i` (`certaīs` = *certai[n]s*).
- l. 11 (`zoom_f70r_l11_anuoes.png`): `ci deuāt āuoies` = *ci deva[n]t a[n]voies* (*envoyés*, clear macron over `a`–`u`), `pretāt` (*preta[n]t*).
- l. 12: `cōbatre` (*co[m]batre*); l. 13: `respōdre` (*respo[n]dre*); l. 14: `recōmandation` (*reco[m]mandation*); l. 15: `infinemāt` (*infinema[n]t*).
- l. 15 end (`zoom_f70r_l15_jaysay.png`): reads visually **`jay say`** (`j a y  ſ a y`, with descending `y` matching `jay`), almost certainly a syntactic blend/slip by d'Aubeterre for *j'ay sceu* / *je sçay* ("I have learned / I know"); flagged explicitly as `say [?seu]`.
- l. 17: `estoiēt a perigeus` (*estoie[n]t à Périgueux*); l. 19: `an auoy poīt requis` (*en avois poi[n]t requis*, with `requis` visible directly beneath the circular `BIBLIOTHÈQUE ROYALE` stamp), `cōtinues` (*co[n]tinues*).
- l. 22: `vostre hūble seruiteur` (*hu[m]ble*).

**Previously Untranscribed 3-Line Bottom-Left Postscript & Dateline (`native_f70r_postscript_date.jpg`):**
Squeezed into three tight lines at the bottom-left corner beside ll. 22–23 (leftmost characters touch the binding gutter):
```
PS1  [Je] desireroy bien quil vous pleust
PS2  [m]e faire prōtemāt ātandre de vos
PS3  nouuelles   daubeterre ce 5 may
```
Expanded: *"[Je] désirerois bien qu'il vous pleust [m]e faire pro[mp]teme[n]t e[n]tendre de vos nouvelles. D'Aubeterre, ce 5 may."*  
*(Note d'Aubeterre's consistent 1st-sg. `-oy` ending in `touchoy`, `auoy`, `desireroy`, and nasal macrons in `prōtemāt` and `ātandre`.)*

### 3.4 English Translation of the Clear-Text Frame (Contextualizing the Cipher)
> **f. 68r–68v l. 4:** "Monsieur, I wrote to you on the last day of April and begged that it might please you to favour me with His Majesty so that I may enjoy the pension he has granted me; the assurance I have of the honour you do me in holding me in affection gives me certainty that you will heed my supplication. I also touched upon the matter of Maissac and the dispatches from Spain, and sent you a copy of a letter from Maillac, whereby you will see in what state that first head stands.  
> I have constantly had, Monsieur, ever since the Chamber [of Justice] has been in Guyenne, a vexatious lawsuit before them against a Huguenot who forced me to go before them, expecting to get better terms from them than from other judges; nevertheless I had him condemned to have his head cut off. He makes his shield **[-> CIPHER: of Monsieur the Prince of Condé, ...]**"
>
> **f. 70r ll. 6–23 + PS:** "I am departing at once to go to Saintes, for my adversary, who is named La Roche-Chalais, has placed in the hands of the King's attorneys [*gens du roy*] certain writings that I formerly sent him, by which he claims that I sought to fight him [in a duel], to which I must go and answer. A word of recommendation from you would serve me infinitely. I have learned [MS: *jay say*], Monsieur, what you did about it ever since they were at Périgueux, for which I am all the more obliged to you because I had never requested it of you. Continue to grant me always, if you please, your friendship, for I am and shall remain to the end your humble servant, **AUBETERRE**.  
> *[Postscript:]* [I] would greatly desire that it please you to let [m]e hear promptly your news. From Aubeterre, this 5 May [1584]."

---

## 4. Independent Line-by-Line Verification of f. 69r (Contemporary 1584 Secretary Decipherment)

Inspected independently from native BnF IIIF `/max/` strips (`native_f69r_strip1_ll1_4.png`, `native_f69r_strip2_ll4_7.png`, `native_f69r_strip3_ll7_10.png`) and ultra-zooms (`native_f69r_ll5_6_zoom.png`, `native_f69r_l8_zoom.png`, `native_f69r_l10_zoom.png`, `zoom_f69r_faire_chose.png`, `zoom_f69r_desplust.png`).

### 4.1 Diplomatic & Regularized Transcript of f. 69r (10 lines)

| Line | Diplomatic Reading (Exact MS Orthography & Punctuation) | Regularized Reading (Word Division / Apostrophes / Expansions) |
|---|---|---|
| **1** | `De Monsieur le prince de Condé, et ne part` | `De Monsieur le prince de Condé, et ne part` |
| **2** | `daupres de luy, Ou je pourrois aladuanture bien trouuer` | `d'auprès de luy, Ou je pourrois a l'advanture bien trouver` |
| **3** | `moyen de latraper, Mais non pas sans me randre` | `moyen de l'atraper, Mais non pas sans me randre` |
| **4** | `le plus fort dans la ville de St Jehan, a quoy` | `le plus fort dans la ville de St Jehan, a quoy` |
| **5** | `je me mectrois voluntiers en debvoir de parvenir —` | `je me mectrois voluntiers en debvoir de parvenir —` |
| **6** | `Et man serois presque asseure de n'y faillir, Mais` | `Et m'an serois presque asseuré de n'y faillir, Mais` |
| **7** | `Je doubte q[ue] le Roy le trouvast bon / honnorez —` | `Je doubte que le Roy le trouvast bon / honnorez —` |
| **8** | `moy tant Monsieur de me randre esclarcy` | `moy tant Monsieur de me randre esclarcy` |
| **9** | `de sa volunté, Car po[u]r mourir je ne` | `de sa volunté, Car po[u]r mourir je ne` |
| **10** | `Voudrois f[air]e chose qui luy despleust [flourish ʒ,]` | `Voudrois f[air]e chose qui luy despleust [?desplust].` |

### 4.2 Word-for-Word Collation Against `targets/aubeterre1584/texts/contemporary_f69r.txt`

| Line | `contemporary_f69r.txt` (21 Dec 2026 rev.) | Independent Native-IIIF Reading | Status & Detailed Paleographic Verdict |
|---|---|---|---|
| **1** | `De Monsieur le prince de Condé, et ne part` | `De Monsieur le prince de Condé, et ne part` | **Exact match.** Clear acute accent on `Condé`, comma after `Condé`, secretary `et`. |
| **2** | `d'auprès de luy, ou je pourrois a l'advanture bien trouver` | `daupres de luy, Ou je pourrois aladuanture bien trouuer` | **Word match; minor diplomatic diffs.** Capital `O` (center-dotted) in `Ou`; no written grave accent on `daupres`; `aladuanture` joined without apostrophe. |
| **3** | `moyen de l'atraper. Mais non pas sans me randre` | `moyen de latraper, Mais non pas sans me randre` | **Word match.** Single `t` in `atraper` confirmed; punctuation after `latraper` is a comma/short stop before large flourished capital `Mais`. |
| **4** | `le plus fort dans la ville de St Jehan, a quoy` | `le plus fort dans la ville de St Jehan, a quoy` | **Exact match.** Figure-8 `S` + crossed `t` = `St`; comma after `Jehan`. |
| **5** | `je me mectrois voluntiers en debvoir de parvenir` | `je me mectrois voluntiers en debvoir de parvenir —` | **100% confirmed** (disputed spot settled). Clear `c` in `mectrois`; clear `en` (`e` + secretary hooked final `n`, matching `bon` l. 7 & `bien` l. 2); clear looped `b` in `debvoir`; trailing horizontal line-filler dash `—`. Refutes early PR #2925 `"sy debvois je"`. |
| **6** | `et m'an serois presque asseuré de n'y faillir. Mais` | `Et man serois presque asseure de n'y faillir, Mais` | **100% word-confirmed** (disputed spot settled). Capitalized `Et`; unambiguous `man` (`m-a-n`, 3+2 minims) + `serois` (long `ſ` + `-erois` matching `pourrois`/`mectrois`/`voudrois`); `presque` (no `-s`); `asseure` (double long `ſſ`, lighter ink, no visible acute accent); `n'y` (2 minims = `n`, NOT `m`, with tick/apostrophe above); `faillir,` (comma); heavily inked `Mais` (fresh pen dip, no erasure underneath). Refutes #2978's `"m'asseure presque assuré de m'y faire"`. |
| **7** | `je doubte que le Roy le trouvast bon / honnorés` | `Je doubte q[ue] le Roy le trouvast bon / honnorez —` | **GENUINE CORRECTION: `honnorez` (NOT `honnorés`)!** Final letter of `honnorez` (`native_f69r_strip3_ll7_10.png`) is unmistakably a curly secretary **`z`** (2nd-pl. imperative `-ez`), never `-és`. Also capital `Je`, abbreviated `q[ue]`, heavily inked/retouched capital `R` in `Roy`, and trailing dash `—`. Crucially, the explicit diagonal **slash `/`** after `bon` marks the **exact page turn from f. 68v l. 18 (`bon`) to f. 70r l. 1 (`honores moy tant mōsieur`)**! Nothing appears between `doubte` and `que le Roy`. |
| **8** | `moy tant Monsieur de me randre esclarcy` | `moy tant Monsieur de me randre esclarcy` | **100% confirmed** (disputed spot settled). Only **`de`** (`d-e` ligature) stands between `Monsieur` and `me`—zero trace of `"que de"`. Confirmed **`esclarcy`** (no `i` between `a` and `r`, unlike d'Aubeterre's cipher `esclaircy`). |
| **9** | `de sa volunté, car pour mourir je ne` | `de sa volunté, Car po[u]r mourir je ne` | **Word match; diplomatic details.** Bold acute accent on `volunté`, comma, huge capital `C` in `Car`, standard chancery abbreviation `poʳ` = `po[u]r`. |
| **10** | `voudrois f[air]e chose qui luy desplust.` | `Voudrois f[air]e chose qui luy despleust [?desplust]` | **`f[air]e` 100% confirmed; `despleust` preferred over `desplust`!** Flourished capital `V` in `Voudrois` (no `l`); unmistakable tall `f` with superscript `ʳᵉ`/`ᵉ` curl = **`f[air]e`** (`zoom_f69r_faire_chose.png`); clear `chose` (`c-h-o-ſ-e`), `qui`, `luy`. On the final word (`zoom_f69r_desplust.png`), between figure-8 `p` and long `ſ` four compressed stroke elements appear: short `l` + tiny looped **`e`** + two-minim `u` -> **`despleust`** (matching both 16th-c. subjunctive *despleust* and d'Aubeterre's cipher `despleut` on f. 70r l. 5; because `le` is compressed, `desplust` remains a paleographically intelligible secondary reading and should be noted). Followed by a calligraphic terminal flourish `ʒ,` (no erasures anywhere on f. 69r). |

### 4.3 Secretary Orthography vs. d'Aubeterre's Autograph & Cipher
Comparing f. 69r against d'Aubeterre's clear text and cipher shows that Villeroy's secretary systematically normalized d'Aubeterre's southwestern/phonetic orthography to Parisian chancery conventions while deciphering:
- `a lauanture` (f. 68v l. 7 clear) -> `aladuanture` (f. 69r l. 2)
- `sainct ian` (cipher) -> `St Jehan` (f. 69r l. 4)
- `metrois` / `uoulontiers` / `an deueir` / `presques` / `aseu[~~auparauāt~~]urer` (cipher) -> `mectrois` / `voluntiers` / `en debvoir` / `presque` / `asseure` (f. 69r ll. 5–6; silently dropping the struck-out `auparauant` and cancelled l. 16 words, and grammatically correcting `asseurer` to `asseure`)
- `doute` (cipher) -> `doubte` (f. 69r l. 7)
- `honores` (f. 70r l. 1 clear) -> `honnorez` (f. 69r l. 7)
- `esclaircy` / `uoulonte` / `uouldrois` / `chouse` / `despleut` (cipher) -> `esclarcy` / `volunté` / `Voudrois` / `chose` / `despleust` (f. 69r ll. 8–10).

---

## 5. Prior Publication Audit & Historical Context

### 5.1 Archival Cataloguing & Prior Publication Search
Searches across BnF *Archives et manuscrits*, Gallica, Persée, OpenEdition, Cairn, Archive.org, DECODE (`de-crypt.org`), and printed 19th–20th-century French correspondence corpora (*Lettres de Henri III*, *Lettres de Catherine de Médicis*, *Mémoires/Correspondance de Villeroy*, regional Périgord/Saintonge/Guyenne historical series) yielded the following exact prior-art record:
1. **BnF Printed & Online Catalogue (`fr. 15568`):** Henri Omont et al., *Catalogue général des manuscrits français* (Ancien Saint-Germain français, mirrored verbatim at `http://archivesetmanuscrits.bnf.fr/ark:/12148/cc459423/cd0e7448`) calendars the volume's correspondents only briefly: `« Aubeterre » (f. 68 et 104)`—without noting that f. 68v–70r is enciphered (whereas the same notice explicitly flags enciphered dispatches of Matignon at f. 151 and Bellièvre-Hautefort at f. 207).
2. **Satoshi Tomokiyo (*Cryptiana*, `henryiii.htm`):** Reconstructed the table *"Aubeterre's Cipher"* from the interlinearly glossed letter **BnF fr. 15567, f. 71** (7 Feb 1584) and explicitly cited **BnF fr. 15568, f. 68v** as using that cipher (`"fr. 15568 f. 68v: uses Aubeterre's Cipher"`), without publishing a transcription or decipherment of ff. 68v–70r.
3. **DECODE Database (`de-crypt.org`):** No DECODE record was found for BnF fr. 15568 ff. 68–70 (consistent with Cyphersolver catalogue #11373 vetting).
4. **Printed Historical Editions:** No prior printed edition, calendar summary of the text, or full transcription of BnF fr. 15568 ff. 68r–70v was located in public online catalogues or historical literature searches. *(Standard archival caveat: absence in indexed online corpora does not guarantee total absence in unindexed 19th-century local bulletins.)*
5. **Priority & Attribution:** The cipher was **deciphered contemporaneously in May 1584** by Villeroy's secretariat on f. 69r (plus partial interlinear glosses on f. 68v ll. 15–17). Within Cyphersolver, catalogue #11373 was promoted in #2917 (20 Dec 2026), and f. 69r was identified and transcribed in PR #2925 (Brice Dudout / Claude Opus 5.5, 21 Dec 2026) and independently reported in issues #2978 and #2979 later the same day. **Neither Tomokiyo's table nor f. 69r is claimed as a new cryptographic break.**

### 5.2 Confirmed Historical Identity & May 1584 Context
- **Author — David Bouchard, vicomte d'Aubeterre (c. 1554–10 August 1593):** Son of the prominent Huguenot leader François III Bouchard d'Aubeterre (assassinated at Saintes in 1573) and Gabrielle Laurensanne. Born in Geneva during his father's exile, David returned to France, abjured Protestantism, married **Renée de Bourdeille** (niece of the memorialist Brantôme) on 16 February 1579, recovered his ancestral seat of **Aubeterre-sur-Dronne** (on the Périgord/Angoumois border), and was appointed **Sénéchal and Governor of Périgord** (c. 1582–1593, famously thwarting Brantôme's own hopes for the office). He remained active in royal and regional politics until he was mortally wounded at the siege of Lisle (Périgord) in August 1593. *(Caution against a common catalogue confusion: François d'Esparbès de Lussan only became vicomte/marquis d'Aubeterre after marrying David's sole heiress Hippolyte Bouchard in 1597, so the 1584 writer is unequivocally **David Bouchard**.)*
- **The Chambre de justice de Guyenne (1582–1584) at Périgueux and Saintes:** Established by Henry III following the Peace of Fleix (Nov 1580) and staffed by elite Parisian magistrates (including Président Antoine Séguier, Pierre Pithou, Antoine Loisel, and Jacques-Auguste de Thou) to suppress local abuses and partisan violence in Guyenne, this itinerant royal court sat in **Périgueux from 27 June 1583 to 10 January 1584** and then relocated to **Saintes** for its final session, closing on **8 June 1584** (marked by Loisel's celebrated closing remonstrance *Dicé*). D'Aubeterre's letter of **5 May 1584** fits this exact chronology to the week: he thanks Villeroy for his unsolicited support *"depuis qu'ils estoient à Périgueux"* (f. 70r l. 17) and announces *"Je parts présentement pour m'en aller à Sainctes"* (f. 70r ll. 6–7) just one month before the court closed.
- **The Adversary ("La Roche-Chalais") & Refuge with Condé at Saint-Jean-d'Angély:** La Roche-Chalais is a strategic Huguenot stronghold on the Dronne river immediately adjacent to Aubeterre-sur-Dronne (~12 km southwest). In 1583–1584, the barony/seigneurie of La Roche-Chalais was held by the Protestant **de Lanes** family—specifically **Guy-Odet de Lanes**, baron/seigneur de La Roche-Chalais (son of Jeannot de Lanes and Anne Bouchard d'Aubeterre, making him a kinsman and neighboring rival of David Bouchard). *(Marked as **probable identification**, pending verification of the surviving Chambre de justice criminal arrêts, since the letter names him solely as `la roche chalais`.)* Having been condemned to beheading (*d'avoir la teste tranchée*, evidently *par contumace*) through d'Aubeterre's prosecution, La Roche-Chalais took refuge beside **Henri I de Bourbon, prince de Condé** (1552–1588) in Condé's fortress stronghold of **Saint-Jean-d'Angély** (`St Jehan`, ~35 km north of Saintes), while simultaneously counter-attacking d'Aubeterre legally by handing the Crown prosecutors (*gens du roy*) at Saintes earlier writings alleging that d'Aubeterre had challenged him to a forbidden duel (*combattre*). D'Aubeterre therefore writes in cipher to ask Villeroy whether King Henry III would approve if he seized the upper hand inside Saint-Jean-d'Angély to capture his condemned enemy—an explosive proposal during the fragile peace of May 1584 (just weeks before the Duke of Anjou's death on 10 June 1584 triggered the War of the Three Henries).

---

## 6. Inventory of Verification Crops (`work/crops_archivist/`)
- Foliation: `f68r_folio_stamp.png`, `f69r_folio_stamp.png`, `f70r_folio_stamp.png`
- f. 68r clear text: `native_f68r_top.png`, `native_f68r_bottom.png` (`f68r_top.png`, `f68r_bottom.png`)
- f. 68v clear text & transitions: `f68v_clear_top.png`, `zoom_f68v_l04_bouclier.png`, `zoom_f68v_l14_end.png`, `zoom_f68v_l15_start.png`, `zoom_f68v_l16_start.png`
- f. 69r contemporary decipherment (native IIIF `/max/`): `native_f69r_strip1_ll1_4.png`, `native_f69r_strip2_ll4_7.png`, `native_f69r_strip3_ll7_10.png`, `native_f69r_ll5_6_zoom.png`, `native_f69r_l8_zoom.png`, `native_f69r_l10_zoom.png`, `zoom_f69r_faire_chose.png`, `zoom_f69r_desplust.png`, `f69r_bottom_peek.png`
- f. 69v blankness check: `f69v_enhanced.png`, `f69v_ink_mark.png`
- f. 70r clear text, postscript, signature & date: `f70r_header_l1.png`, `f70r_clear_mid.png`, `f70r_clear_bottom.png`, `zoom_f70r_l11_anuoes.png`, `zoom_f70r_l15_jaysay.png`, `f70r_date_sig_zoom.png`, `native_f70r_postscript_date.jpg`
- f. 70v address & docket (native IIIF `/max/`, rotated upright): `native_f70v_address_upright.png`, `native_f70v_docket_upright.png`, `zoom_f70v_docket.png`, `zoom_f67v_docket.png`
