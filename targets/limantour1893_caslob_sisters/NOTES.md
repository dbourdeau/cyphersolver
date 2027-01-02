# limantour1893_caslob_sisters — Forensic Notes (catalogue #10821, #10822, #11422)

**Outcome:** `read in part` — **24/28** code tokens (**85.7%**) decoded verbatim from *The ABC Universal Commercial Electric Telegraphic Code*, 4th ed. (1881), excluding 3 opening Christian-name shift indicators (`Henry`, `Alfred`, `Charles`).

## Prior-art & collision audit (live 2027-01-02)

Checked live `https://raw.githubusercontent.com/dbourdeau/cyphersolver/main/catalogue.json` (7,936 entries) and GitHub PR/Issue searches on `dbourdeau/cyphersolver`:
- `#10821` (`CDLIV.Copiadores.Ministro-I.1.Libro2.420`, record 248629): `outcome = null`, `cls = B`, `S = 3`. No competing PR/issue claim.
- `#10822` (`CDLIV.Copiadores.Ministro-I.1.Libro2.426`, record 248636): `outcome = null`, `cls = B`, `S = 3`. No competing PR/issue claim.
- `#11422` (`CDLIV.Copiadores.Ministro-I.2.Libro6.412`, record 250139): `outcome = null`, `cls = B`, `S = 3`. No competing PR/issue claim. (Issue `#2976` covers only the Spanish Núñez 1899 cables `#10820`, `#10823–#10825`; `#10823` is `Libro2.427`.)
- **Related PR disclosure:** Open sister PR **`#6197`** (`targets/limantour1893_caslob`, claiming only `#12927` `Libro1.3` + companion `Libro1.18`) cross-references these three cables as corroboration, and merged PR **`#5788`** (`targets/limantour1893`, cat. `#11956`, Frankfurt cable) mentions `caslob`. Neither claims `#10821`, `#10822`, or `#11422`.
- **Uncatalogued 1894 Caslob openings (`Edgar` check):** Live `catalogue.json` has no *separate* catalogued `Edgar` row, but `#11422`'s `vetting.searches[0].query` quotes three uncatalogued 1894 Caslob openings verbatim: `"\"Caslob\" London 1894 Limantour with \"Charles incentive\", \"Edwin stamp proven\", \"Edgar inspecteur\", \"Alfred what eruginous\""`. Two already match our verified shifts:
  - `"Alfred what eruginous"` (`Alfred = +90`): `05568 Eruginous` + 90 = `05658 Excise` (`"Is (are) expected"`) → `"what is (are) expected"`.
  - `"Edwin stamp proven"` (`Edwin = -200`): `11027 Proven` - 200 = `10827 Prepondtr` (`"Proceeds."`) → `"[stamp] proceeds."` (`stamp` is absent from `abc4_exact_page.tsv`).
  - `"Edgar inspecteur"`: a 5th Christian-name indicator (`Edgar`); `inspecteur` is absent from `abc4_exact_page.tsv` and `abc4_djvu.txt` (unparsed OCR, private supplement, or another edition).

## Archival provenance & scan hashes

All three outgoing letterpress copybook scans come from the public CEHM-Carso viewer (`visor.cehm.org.mx`, Fondo CDLIV, *Colección José Y. Limantour*). Zero images or crops are included in this package.

| Cat. | Shelfmark | Scan Date | Indicator | Shift | Size (bytes) | SHA-256 |
| --- | --- | --- | --- | ---: | ---: | --- |
| `#10821` | `CDLIV.Copiadores.Ministro-I.1.Libro2.420.0001.jpg` | 12 Aug 1893 | `Henry` | `-100` | 1,194,035 | `d365bc3101a8e362d49921cbac5c59bdd3ad2a79e08b26b8b1719f19170dca71` |
| `#10822` | `CDLIV.Copiadores.Ministro-I.1.Libro2.426.0001.jpg` | 14 Aug 1893 | `Alfred` | `+90` | 1,191,515 | `4aa0afa9531557a98d29fd02ae8311987b15f4e69565ef1123788389c19c6ff4` |
| `#11422` | `CDLIV.Copiadores.Ministro-I.2.Libro6.412.0001.jpg` | 1 Feb 1894 | `Charles` | `+50` | 1,346,571 | `91efb6675218277b8070c82915e21c7a460078fc0fefb77865abfd81c6d9611f` |

Codebook: W. Clauson-Thue, *The ABC Universal Commercial Electric Telegraphic Code*, 4th ed. (third issue), London: Eden Fisher & Co., 1881 (`https://archive.org/details/abcuniversalco00clau`; `leafNum = printed_page + 28`, BookReader 0-indexed `n = printed_page + 27`, 50 entries per page).

## Paleographic notes & date correction

- **`Libro2.420` (`#10821`):** Crisp handwriting. Line 02 writes `á` (Spanish clerk acute accent on English `a`); line 05 ends `were I—` with a dash; line 07 writes `governments` without apostrophe (`government's`). Line 08 writes `noetz` (short telegraphic form for Édouard Noetzlin, corroborated by Limantour's 10 July 1893 letter to Camacho in `Libro1.259` mentioning *"La llegada de Noetzlin"*).
- **`Libro2.426` (`#10822`):** Crisp handwriting. Line 02 writes `viceregent` (clerk transposition of `14898 Vicegerent`) and capitalized `Constants` (no apostrophe, parallel to `governments` in `Libro2.420`). Line 04 writes `sixes` (plain English London market slang for Mexico's 6% external gold bonds) and `initiative` (plain English, same word as `Libro6.412`).
- **`Libro6.412` (`#11422`):** Fainter letterpress copy. Zoomed high-contrast inspection of the upper-right header confirms **`México Febrero 1/94`** (**1 February 1894** — sharp hooked serif `1` followed by `/` and `94`), correcting `catalogue.json`'s `"February 1894, about the 4th"`. Line 04 begins with a very faint `we` at the left margin (`may / we escapement soundable from Germany`).

## Complete visually verified ABC 4th ed. (1881) mapping

Every single source and destination entry below was verified directly on the Archive.org page scan (`abcuniversalco00clau`).

**OCR verification notes caught directly on the Archive.org page scans:**
1. **`00464 Adventurer`** (p. 10, leaf 38): raw Archive.org OCR (`abc4_exact_page.tsv`) already assigns `00464 Adventurer` (`00465` is `Adverb`), yielding **`00464 - 100 = 00364 Addendum = Action.`** (p. 8, leaf 36; confirmed visually on both leaves).
2. **`00948 Anemone`** (p. 19, leaf 47): raw `abc4_exact_page.tsv` shifted `Anemone` `+1` to **`00949`** (placing `Anemometer = "It cannot appear"` at `00948`). True printed target is **`01048 - 100 = 00948 Anemone = "It does not appear"`**.
3. **`10181 Paroxysm`** (p. 204, leaf 232): raw `abc4_exact_page.tsv` shifted `Paroxysm` `-1` to `10180` (`10180` is actually `Parotid`). True printed target is **`10181 + 90 = 10271 Patter = "Payment in full"`** (p. 206, leaf 234).
4. Also confirmed on p. 304 (leaf 332): **`15160 Weepingly`** is printed cleanly (OCR misread `Wecpingly`).

### `Libro2.420` (`#10821`, 12 Aug 1893, `Henry` = `-100`)

| Line | Token | Src | Dst | Printed Entry | Pages (leaf) |
| --- | --- | --- | --- | --- | --- |
| 01 | `Henry` | - | - | `[SHIFT -100]` | - |
| 01 | `adventurer` | `00464 Adventurer` | `00364 Addendum` | `Action.` | p.10->p.8 (38->36) |
| 01 | `cendre` | - | - | `[open private supplement]` | - |
| 02 | `anthem` | `01048 Anthem` | `00948 Anemone` | `It does not appear` | p.21->p.19 (49->47) |
| 02 | `tithable` | `14351 Tithable` | `14251 Theistic` | `Think.` | p.288->p.286 (316->314) |
| 03 | `militated` | `08707 Militated` | `08607 Meeting` | `Matter(s).—(See Affairs)` | p.175->p.173 (203->201) |
| 03 | `sunlit` | `13901 Sunlit` | `13801 Styptique` | `Subject to` | p.279->p.277 (307->305) |
| 03 | `wardens` | `15055 Warden` (+`-s`) | `14955 Voiceless` | `View.` | p.302->p.300 (330->328) |
| 04 | `incursion` | `07244 Incursion` | `07144 Implorer` | `Inclined.` | p.145->p.143 (173->171) |
| 05 | `jaspear` | `07576 Jaspear` | `07476 Intrigue` | `Interfere.` | p.152->p.150 (180->178) |
| 05 | `cendre` | - | - | `[open private supplement]` | - |
| 06 | `alecost` | `00680 Alecost` | `00580 Agistant` | `Advised.` | p.14->p.12 (42->40) |
| 07 | `accrue` | `00258 Accrue` | `00158 Absolution` | `Accept.` | p.6->p.4 (34->32) |
| 07 | `wardens` | `15055 Warden` (+`-s`) | `14955 Voiceless` | `View.` | p.302->p.300 (330->328) |
| 08 | `lacerating` | `07730 Lacerating` | `07630 Jouvenceau` | `30th day of July` | p.155->p.153 (183->181) |

### `Libro2.426` (`#10822`, 14 Aug 1893, `Alfred` = `+90`)

| Line | Token | Src | Dst | Printed Entry | Pages (leaf) |
| --- | --- | --- | --- | --- | --- |
| 01 | `Alfred` | - | - | `[SHIFT +90]` | - |
| 01 | `swingingly` | `14016 Swingingly` | `14106 Tapestried` | `Your telegram to hand` | p.281->p.283 (309->311) |
| 02 | `viceregent` | `14898 Vicegerent` (tr.) | `14988 WABBLE` | `WAIT.` | p.298->p.300 (326->328) |
| 02 | `Constants` | - | - | `[open name / handle]` | - |
| 02 | `verminates` | `14865 Verminate` (+`-s`) | `14955 Voiceless` | `View.` | p.298->p.300 (326->328) |
| 03 | `offset` | `09517 Offset` | `09607 Opacity` | `Only.` | p.191->p.193 (219->221) |
| 04 | `lurid` | `08275 Lurid` | `08365 Majoration` | `Make.` | p.166->p.168 (194->196) |
| 04 | `aloud` | `00781 Aloud` | `00871 Amid` | `Announce.` | p.16->p.18 (44->46) |
| 04 | `paroxysm` | `10181 Paroxysm` | `10271 Patter` | `Payment in full` | p.204->p.206 (232->234) |
| 05 | `weepingly` | `15160 Weepingly` | `15250 Whitebait` | `Will.` | p.304->p.305 (332->333) |

### `Libro6.412` (`#11422`, 1 Feb 1894, `Charles` = `+50`)

| Line | Token | Src | Dst | Printed Entry | Pages (leaf) |
| --- | --- | --- | --- | --- | --- |
| 01 | `Charles` | - | - | `[SHIFT +50]` | - |
| 01 | `incentive` | `07198 Incentive` | `07248 Indecorous` | `Have private information` | p.144->p.145 (172->173) |
| 01 | `calomnie` | - | - | `[open private supplement]` | - |
| 03 | `swarming` | `13995 Swarming` | `14045 Tabbinet` | `Take.` | p.280->p.281 (308->309) |
| 04 | `escapement` | `05574 Escapement` | `05624 Evading` | `Expect.` | p.112->p.113 (140->141) |
| 04 | `soundable` | `13412 Soundable` | `13462 Spearmint` | `Something.` | p.269->p.270 (297->298) |

## Plain-English checks

Checked every plain English word present in ABC 4th ed. (1881):
- `breach` (`L2.420`, line 02): `02158 Breach - 100 = 02058 Bonify` (`"What is the rate of brokerage"`) — incoherent; plain English `"a breach"`.
- `solicited` (`L2.426`, line 03): `13310 Solicited + 90 = 13400 Sottish` (`"Have sold cost, freight, and insurance"`) — incoherent; plain English `"am strongly solicited on all sides"`.
- `initiative` (`L2.426`, line 04; `L6.412`, line 03): `07356 Initiative + 90 = 07446 Interline` (`"That is my (our) intention"`) and `+ 50 = 07406 Inspect` (`"At what rate can you insure against fire"`) — incoherent; plain English `"initiative"` in both cables.
- `sixes` (`L2.426`, line 04): absent from ABC 4th ed. (1881); standard London Stock Exchange slang for Mexico's 6% external gold bonds (1888, 1890, and 1893 issues).
- `diverse`, `friendly`, `probabilities`, `constant`, `governments`, `transmitted`, `warn`, `strongly`, `sides`, `confer`, `confirming`, `unlikelihood`, `american`, `government`, `Germany`: plain English (absent as ABC 4th headwords/codewords). **Sensitivity note:** lowercase `constant` (`L2.420` line 07, `"probabilities constant [accept]"`) is conservatively read as plain English, though `L2.420`'s clerk also wrote `noetz` lowercase while `L2.426` capitalized `Camacho` and `Constants`; if `constant` is the same proper name/handle as `Constants`, `L2.420` becomes `12/15 (80.0%, 3 holes)` and the combined total `24/29 (82.8%)`.

## Non-circular statistical control (`control.py`)

`control.py` is 100% standalone: it embeds the raw 15,500-byte phrase word-count vector generated directly from Archive.org `abcuniversalco00clau` OCR (`15,396/15,500` parsed, **zero** `OCR_HEADWORD_FIXES`, **zero** target vocabulary, **zero** hardcoded paths, **zero** reads of `NOTES.md`/`decryption/`). On the blind 1-word bold headword count metric, **all three sister cables rank #1 among all valid shifts**:

- **`Libro2.420` (`#10821`, `Henry = -100`, `n=11`, `14,395` valid shifts):** **7/11** raw OCR (8/11 on print; `00580 Agistant = Advised.` OCR-merged into 3 tokens) vs null `0.75 ± 0.83` (**Z = +7.51**, rank **1/14,395**, *p* = `6.947e-05`); mean `1.73` words vs null `4.64 ± 0.66` (**Z = +4.41**, *p* = `6.947e-05`).
- **`Libro2.426` (`#10822`, `Alfred = +90`, `n=8`, `14,696` valid shifts):** **6/8** vs null `0.55 ± 0.72` (**Z = +7.58**, rank **1/14,696**, *p* = `6.805e-05`); mean `1.62` words vs null `4.64 ± 0.79` (**Z = +3.82**, *p* = `6.805e-05`).
- **`Libro6.412` (`#11422`, `Charles = +50`, `n=4`, `15,092` valid shifts):** **3/4** vs null `0.27 ± 0.51` (**Z = +5.38**, rank **1/15,092**, *p* = `1.325e-03`); mean `1.50` words vs null `4.64 ± 1.10` (**Z = +2.86**, *p* = `4.638e-04`).

## Remaining open gaps

- `cendre` (2x, `Libro2.420`, also 2x in `Libro1.18`) — **no-key-material**: fixed private French supplement word for a counterparty/firm.
- `Constants` (1x, `Libro2.426`) — **no-key-material**: unverified capitalized possessive (`"Constant's views"`), proper name/telegraphic handle or private supplement word (cf. lowercase `constant` in `Libro2.420`).
- `calomnie` (1x, `Libro6.412`) — **no-key-material**: private French supplement word for an information source/name.
