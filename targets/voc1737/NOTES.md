# VOC Secret Committee Wartime Sea-Recognition Signals, 1744–1748 (`NL-HaNA 1.04.02 inv. 4532`)

## 1. Plain Statement of Status: Known Key in the Same Volume (Not a Break)

These four wartime recognition-signal sheets of the Dutch East India Company (*Verenigde Oostindische Compagnie*, VOC) sit in Nationaal Archief (The Hague), collection `1.04.02`, `inv. 4532` (*Minuut- en kopie-uitgaande stukken van de commissie tot de secrete zaken*), scans `0020–0048`. The physical cipher key sits right beside the signals inside the very same volume:

- **The 25 September 1737 Key (`N. 1`, scans `0020–0023`):** `30` drawn naval word signs, `34` drawn place/port signs, and `24` single-letter codes for the numbers `1–24` (*Caracters van getallen*: `a–d = 21–24`, `e–g = 20–18`, `h–m = 11–7`, `n–s = 17–12`, `t–z = 6–1`; `88` entries in total), ratified at The Hague on `25 September 1737` by seven members and advocates of the Secret Committee: **Ewout van Dishoeck, heer van Domburg** (Zeeland), **Balthasar Boreel** (Amsterdam), **Nicolaas Boogaert van Beloys** (Delft), **Gillis van Hoven** (Amsterdam), **Dirk Pietersz. Haak** (Enkhuizen), Second Advocate **Abraham Westerveen**, and First Advocate **Nicolaas Hartman**. Companion specimens `N. 2` (`0025–0026`) and interlinear `N. 3` (`0029–0030`) immediately follow.

Reading the four signals is therefore **reading with a known key preserved beside the texts (`already solved` / `read with known key`), not a cryptanalytic break**.

A later wartime recognition signal from the same volume (9 September 1756, `inv. 4532` scans `0073–0076`) uses the Company's 1749 key and is filed under `voc1782`.

## 2. Summary of the Four Wartime Recognition Signals and Strict Counts

Strict word counts ignore tokens without letters (the 13 single-letter number codes per signal, which decode to Arabic digits) and count only words settled before comparing the two independent transcriptions (`0` words were settled after comparison):

| Document | Archive Scans (`inv. 4532`) | Key | Day Shots / Pennant Dips (Return -> Cruisers) | Night Lanterns / Dips / Shots (Return -> Cruisers) | Hail Shots (Weather / Lee) & Port Replies (Lee / Weather) | Cipher Tokens | Strict Words |
|---|---|---|---|---|---|---:|---:|
| `1744-09-20` | `0041–0042` (docket `0044`: `20 7ber 1744 / 28 7ber 1747`; body redated `25. Sept: 1747`) | 1737 | `5` shots, `5` dips main -> `7` shots, `3` dips fore | `3` lanterns, `4` dips main, `5` shots -> `4` (`2` main + `2` fore), `3` shots | `3` / `5` shots; `Hoorn` / `Rotterdam` | `73 / 73` | `76 / 76` (`100%`) |
| `1745-10-08` | `0033–0034` (signed `Nicolaas. Hartman`) | 1737 | `6` shots, `6` dips fore -> `5` shots, `4` dips main | `4` lanterns, `6` dips fore, `7` shots -> `3` (`2` main + `1` fore), `5` shots | `5` / `3` shots; `Delff` / `Rotterdam` | `73 / 73` | `75 / 75` (`100%`) |
| `1746-09-26` | `0037` (docket `0040`: `26 7ber 1746`) | 1737 | `4` shots, `3` dips fore -> `7` shots, `4` dips main | `3` lanterns, `4` dips fore, `6` shots -> `5` (`3` fore + `2` main), `6` shots | `4` / `3` shots; `St. Heleen` / `Caab finisterre` | `73 / 73` | `77 / 77` (`100%`) |
| `1748-09-23` | `0045` (docket `0048`: `8 October 1745 / 23 7ber 1748`) | 1737 | `6` shots, `6` dips fore -> `5` shots, `4` dips main | `4` lanterns, `6` dips fore, `7` shots -> `3` (`2` main + `1` fore), `5` shots | `5` / `3` shots; `Delff` / `Rotterdam` | `73 / 73` | `75 / 75` (`100%`) |
| **Total** | **4 signals** | **1737** | | | | **`292 / 292`** | **`303 / 303` (`100%`)** |

Every night-reply clause carries an internal arithmetic check (`total = main + fore` or `fore + main`): `2 + 2 = 4` (`1744/1747`), `2 + 1 = 3` (`1745` and `1748`), and `3 + 2 = 5` (`1746`). Across the four signals, `36` of the `88` key entries appear (`29` of `64` drawn signs and `7` of `24` letter-numerals).

## 3. Drawn Signs and Picture Places (`signs.tsv`)

Full machine-readable coordinates and Nationaal Archief 2000 px IIIF URLs for all `64` drawn signs of the 1737 key are in [`signs.tsv`](signs.tsv) and [`key.tsv`](key.tsv). All pixel bounding boxes (`x,y,w,h`) refer to the 2000 px wide scans of `NL-HaNA 1.04.02 inv. 4532`:

| Token | Plain ASCII Shape | Scan / Place | BBox (`x,y,w,h` at 2000 px) | Visual Description | Key Entry | Occurrences |
|---|---|---|---|---|---|---:|
| `37_CIRCLE_TRI` | `CIRCLE_TRI` | `0021` left r1 | `585,520,70,60` | circle enclosing upright triangle | Schoten | 20 |
| `37_SWORD` | `SWORD` | `0021` left r2 | `535,580,200,55` | horizontal sword pointing right with round pommel and crossguard | schieten | 12 |
| `37_T_VBAR` | `T_VBAR` | `0021` left r3 | `555,645,115,75` | T-bar with V-shaped stem | groff Canon | 12 |
| `37_STAR8` | `STAR8` | `0021` left r4 | `565,725,110,70` | eight-spoked star | Wimpel | 8 |
| `37_CROSS_BOX_V` | `CROSS_BOX_V` | `0021` left r5 | `590,800,70,85` | vertical rectangle with diagonal X inside | Groote steng | 9 |
| `37_WAVE_CURL` | `WAVE_CURL` | `0021` left r6 | `560,890,115,50` | looped wave arch with curled left tail | op en nederhalen | 12 |
| `37_XX` | `XX` | `0021` left r7 | `565,965,115,70` | double X (XX) | kruijssers off Oorlogscheepe | 8 |
| `37_SATURN` | `SATURN` | `0021` left r8 | `565,1045,105,70` | h-shape with horizontal bar across ascender (Saturn sign) | Voorsteng | 11 |
| `37_RING_3LINES` | `RING_3LINES` | `0021` left r9 | `585,1135,205,45` | small circle on left with three horizontal lines to right | Waaijen | 4 |
| `37_VENUS` | `VENUS` | `0021` left r10 | `585,1195,65,70` | circle over small cross (Venus sign) | langsaam | 16 |
| `37_SUN_DOT` | `SUN_DOT` | `0021` left r11 | `595,1280,70,50` | circle with central dot | Lantaarns | 8 |
| `37_TRIDENT` | `TRIDENT` | `0021` left r12 | `580,1345,95,85` | trident (Psi) with crossbar on lower stem | fokke want | 0 |
| `37_OMEGA_BAR` | `OMEGA_BAR` | `0021` left r13 | `530,1425,165,50` | arch (Omega) with long flat base bars left and right | groote want | 0 |
| `37_GRID_HULL_R` | `GRID_HULL_R` | `0021` left r14 | `500,1490,280,55` | gridded oval hull followed by capital R | retourscheepen | 12 |
| `37_GRID_HULL` | `GRID_HULL` | `0021` left r15 | `515,1555,215,50` | gridded oval hull (one horizontal, three/four vertical lines) | Scheepen | 16 |
| `37_HOOK_WAVE` | `HOOK_WAVE` | `0021` left r16 | `520,1625,185,40` | C-hook on left extending into horizontal wavy line ending in dark tip | Seijn | 12 |
| `37_FLAG_STAFF` | `FLAG_STAFF` | `0021` left r17 | `570,1665,95,85` | swallowtail pennant flying left on vertical staff | preijen | 8 |
| `37_CROSS_TRAP_BAR` | `CROSS_TRAP_BAR` | `0021` left r18 | `530,1745,165,70` | horizontal bar with upright cross at left top and trapezoid hanging at right | loefwaart | 12 |
| `37_TRAP_RING_BAR` | `TRAP_RING_BAR` | `0021` left r19 | `555,1845,160,60` | horizontal bar with trapezoid hanging at left and small circle at right | leijwaarste | 8 |
| `37_BOWTIE` | `BOWTIE` | `0021` left r20 | `555,1915,115,70` | two triangles pointing toward each other | Ontmoeten | 4 |
| `37_ZERO_17` | `ZERO_17` | `0021` left r21 | `560,2020,120,50` | numeral group 017 | Vergadering van 17ne | 0 |
| `37_BARRED_TRI` | `BARRED_TRI` | `0021` left r22 | `575,2090,105,70` | upright triangle pierced by horizontal crossbar | Galjots | 0 |
| `37_TAURUS` | `TAURUS` | `0021` left r23 | `585,2170,95,70` | circle with two upward horns (Taurus sign) | antwoorden | 16 |
| `37_SPLIT_RECT` | `SPLIT_RECT` | `0021` left r24 | `530,2265,180,60` | long horizontal rectangle divided by middle horizontal line | roepen | 4 |
| `37_PP` | `PP` | `0021` left r25 | `565,2345,115,75` | letters PP | dagh | 4 |
| `37_M` | `M` | `0021` left r26 | `575,2440,95,65` | letter M | naght | 4 |
| `37_TREFOIL` | `TREFOIL` | `0021` left r27 | `580,2505,80,80` | three-lobed clover/trefoil with short curly stem | Zee | 4 |
| `37_UP_ARROW` | `UP_ARROW` | `0021` left r28 | `615,2585,55,90` | vertical arrow pointing up from flat base bar | Oorlogh | 0 |
| `37_FEATHER` | `FEATHER` | `0021` left r29 | `600,2665,100,85` | slanted palm/feather branch | Vreede | 0 |
| `37_THREE_HUMPS` | `THREE_HUMPS` | `0021` left r30 | `555,2740,165,60` | three-humped coastline/cloud profile on flat base | Ontdekken | 8 |
| `37_CROSS_4DOTS` | `CROSS_4DOTS` | `0021` right r1 | `1235,1575,75,65` | upright cross with four dots in the quadrants | St. Heleen | 1 |
| `37_WIDE_TRI` | `WIDE_TRI` | `0021` right r2 | `1225,1640,105,50` | wide hollow upright triangle | Caab de Goede Hoop | 0 |
| `37_VR` | `VR` | `0021` right r3 | `1245,1695,70,60` | ligature VR | Ascension | 0 |
| `37_LOOP_CROSS` | `LOOP_CROSS` | `0021` right r4 | `1215,1760,130,75` | cross on base bar with small loops at ends of horizontal arm | Soute Eijlanden | 0 |
| `37_TRIPLE_BAR_BOX` | `TRIPLE_BAR_BOX` | `0021` right r5 | `1210,1850,130,55` | long horizontal double-chambered rectangle | Canarise Eijlanden | 0 |
| `37_XXX` | `XXX` | `0021` right r6 | `1220,1910,105,60` | three Xs in a row (XXX) | Caab finisterre | 1 |
| `37_CROSSED_FORKS2` | `CROSSED_FORKS2` | `0021` right r7 | `1220,1970,100,75` | two crossed two-pronged forks | heijsand | 0 |
| `37_SQ_DIAMOND_SQ` | `SQ_DIAMOND_SQ` | `0021` right r8 | `1220,2055,105,40` | square, diamond, square in horizontal row | de sorlings | 0 |
| `37_BOOT_LEFT` | `BOOT_LEFT` | `0021` right r9 | `1195,2105,135,65` | L-shaped boot pointing left | Lezard | 0 |
| `37_HAND_RIGHT` | `HAND_RIGHT` | `0021` right r10 | `1210,2185,110,60` | cuffed hand pointing right with spread fingers | Pleijmouth | 0 |
| `37_PLUMED_6` | `PLUMED_6` | `0021` right r11 | `1260,2240,90,75` | numeral 6 with long sweeping top plume | Wigt | 0 |
| `37_NUM_69` | `NUM_69` | `0021` right r12 | `1230,2320,90,55` | numerals 69 | Engelse havens | 0 |
| `37_PILLARS_CROSS` | `PILLARS_CROSS` | `0021` right r13 | `1235,2380,90,85` | double vertical post between top bar and thick base with small cross below | France havens | 0 |
| `37_RING_ARROW` | `RING_ARROW` | `0021` right r14 | `1215,2475,135,50` | small circle on left with horizontal arrow pointing right | Spaanse havens | 0 |
| `37_FORK_POUCH` | `FORK_POUCH` | `0021` right r15 | `1225,2535,115,65` | horizontal pouch forked on left and rounded on right | Portugeese havens | 0 |
| `37_WAVY_PAIR` | `WAVY_PAIR` | `0021` right r16 | `1210,2605,140,60` | two parallel horizontal wavy lines | Deense havens | 0 |
| `37_TWO_DOT_BOX` | `TWO_DOT_BOX` | `0021` right r17 | `1225,2690,125,55` | horizontal rectangle containing two dots | Sweedse havens | 0 |
| `37_SCROLL_CROWN` | `SCROLL_CROWN` | `0021` right r18 | `1225,2745,85,80` | scrolled double-loop crown flourish on flat base | Bevesier | 0 |
| `37_CUP_SHIELD` | `CUP_SHIELD` | `0022` left r1 | `535,215,70,80` | shield/cup closed at top with short bottom peg | Amsterdam | 0 |
| `37_DOUBLE_CROSS_POST` | `DOUBLE_CROSS_POST` | `0022` left r2 | `540,300,85,70` | vertical post with two crossbars on wide base | Middelburg | 0 |
| `37_Y_FOOT` | `Y_FOOT` | `0022` left r3 | `550,385,55,70` | capital Y on short foot bar | Delff | 2 |
| `37_RIBBON_LOOP` | `RIBBON_LOOP` | `0022` left r4 | `540,470,70,60` | upright looped ribbon with two curled feet | Rotterdam | 3 |
| `37_CROSSED_SWORDS` | `CROSSED_SWORDS` | `0022` left r5 | `510,540,115,85` | two crossed curved swords pointing upward | Hoorn | 1 |
| `37_TULIP_CROWN` | `TULIP_CROWN` | `0022` left r6 | `555,640,65,95` | three-pointed tulip/crown cup with curved tail below | Enchuijsen | 0 |
| `37_THREE_RINGS` | `THREE_RINGS` | `0022` right r1 | `1175,195,85,60` | three small circles (two over one) | Noordhoek van Hitland | 0 |
| `37_CRESCENT_CURL` | `CRESCENT_CURL` | `0022` right r2 | `1185,265,60,70` | crescent open to right with inner curl | Zuijdhoek van Hitland | 0 |
| `37_DUMBBELL` | `DUMBBELL` | `0022` right r3 | `1160,355,115,40` | two small circles connected by horizontal bar (dumbbell) | Canaal | 0 |
| `37_TUBE_UNDERLOOP` | `TUBE_UNDERLOOP` | `0022` right r4 | `1130,415,160,50` | horizontal cannon/spyglass tube tilted slightly up-right with under-loop | fulo | 0 |
| `37_HOLLOW_CROSS` | `HOLLOW_CROSS` | `0022` right r5 | `1190,470,90,70` | hollow Greek cross | Orcades | 0 |
| `37_SPECTACLES` | `SPECTACLES` | `0022` right r6 | `1180,545,85,55` | pair of spectacles (two circles joined by top arch) | fero | 0 |
| `37_TILT_TOWER` | `TILT_TOWER` | `0022` right r7 | `1180,600,80,90` | tilted banded cylinder/tower with cap | Hitland | 0 |
| `37_ANCHOR` | `ANCHOR` | `0022` right r8 | `1190,695,100,75` | anchor with wide top stock and upturned flukes | fayerhil | 0 |
| `37_CROSSED_ARROWS` | `CROSSED_ARROWS` | `0022` right r9 | `1195,765,90,75` | two crossed arrows pointing up-left and up-right | Sorles | 0 |
| `37_LENS_LOOP` | `LENS_LOOP` | `0022` right r10 | `1150,840,180,50` | horizontal lens loop with crossed ends | 's Gravenhage | 0 |

## Checks

- **Key replay (`docs/_replay.py voc1737 --check`):** Reproduces `reading.md` from `transcription.txt` and `key.tsv` with `0` unmarked differences (`303` of `303` reading words exact = `100.0%`, `292` of `292` units exact = `100.0%`, `0` marked, `0` silent, `0` dropped, `0` unread).
- **Statistical validation (`docs/_validate.py voc1737`):** Recorded in `profile.json` (`outcome.validation`): `292` read tokens (`0` unread), `36` types (`8.11` tokens/type), `2,215` letters, `nl-modern` order-4 model: reading `-2.535` per letter; random keys `-2.684` (`sd 0.120`, `max -2.365`, `z = 1.2`, `p = 0.1294`, `n = 200`); annealed shuffled-ciphertext refit `-2.365` (`max -2.346`, `sd 0.012`, `z = -14.4`, `p = 1.0`, `n = 6`); annealer power on real text `-2.322`; verdict: `underdetermined` (expected for short word-level nomenclator signals, so the reading rests on the physical 1737 key in the same volume).
- **Profile check (`docs/_check_profile.py voc1737`):** `valid, 0 unknown field(s)`.

## Transcription doubts

- **Document cipher tokens:** Two independent blind AI transcriptions from the 2000 px scans agreed on `292 / 292` cipher tokens (`73 / 73` on each of the four signals) and `88 / 88` key meanings. Six visually subtle drawn-sign occurrences decide counted words (no human check yet):
  1. `1745-10-08` scan `0034` L03 (`37_Y_FOOT` = `Delff`): carries two tiny stray dots above the `Y`, checked on the 2000 px image against `37_Y_FOOT` on scan `0022` (`550,385,55,70`) and matching parallel `0045` L19 (`Delff` paired with `Rotterdam`); checked: image, decode, transcription.
  2. `1744-09-20` scan `0041` L19 (`37_CROSSED_SWORDS` = `Hoorn`): checked on a 2000 px image enlargement showing curved blades and bottom sword-hilts (`Hoorn`, `0022` left r5), distinct from straight barbed arrows (`Sorles`, `0022` right r9); checked: image, decode, transcription.
  3. `1748-09-23` scan `0045` L20 (`37_RIBBON_LOOP` = `Rotterdam`): preceded by a rubbed-out horned circle where the clerk began repeating `antwoorden` after `van` and erased it before drawing `Rotterdam`; checked: image, decode, transcription.
  4. `1746-09-26` scan `0037` L18 (`37_CROSS_4DOTS` = `St. Heleen`): cross with four quadrant dots (`0021` right r1), paired with `37_XXX` (`Caab finisterre`) on L19; checked: image, decode, transcription.
  5. `1744-09-20` scan `0041` L15 (`37_FLAG_STAFF` = `preijen`): staff touches the struck-out duplicate heading line immediately above; checked: image, decode, transcription.
  6. `1745-10-08` scan `0033` L03 (`37_SWORD` = `schieten`): drawn tilted up-right immediately after `37_CIRCLE_TRI` (`Schoten`); checked: image, decode, transcription.

## Remaining gaps

- none: `303 / 303` lettered cipher words (`292 / 292` cipher tokens) across all four signals are read directly from the 1737 key in the same volume (`0` holes).

## Escalation

- **Key and worked examples in the same volume (`inv. 4532`):** inspected in full at 2000 px (`0020–0023` and `0025–0030`).
- **Dockets and blank leaves (`0035–0036`, `0038–0040`, `0043–0044`, `0046–0048`):** inspected in full, establishing the `7ber` (September) docket dates on `0040` (`26 7ber 1746`), `0044` (`20 7ber 1744 / 28 7ber 1747`), and `0048` (`8 October 1745 / 23 7ber 1748`).
- **Printed monographs and Cape incoming archives:** Karl de Leeuw (*Cryptology and Statecraft in the Dutch Republic*, 2000), Bruijn/Gaastra/Schöffer (*Dutch-Asiatic Shipping*, 1987), and physical Cape Town Archives Repository (`KAB`) secret packets could not be consulted online and remain noted as closed in [`PRIOR_ART.md`](PRIOR_ART.md).

## AI Disclosure and Human Review

Anthropic Claude and Google Gemini models located the manuscripts in Nationaal Archief `1.04.02 inv. 4532`, performed two independent blind transcriptions of the 1737 key and all four signals, ran the programmatic comparisons and validation checks, and prepared these files. All model reviews are internal. Human review: none yet. Craig Vander Galien directed the work and takes responsibility for the submission.
