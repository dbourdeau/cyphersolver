# VOC Secret Committee Wartime Sea-Recognition Signals, 1744–1756 (`NL-HaNA 1.04.02 inv. 4532`)

## 1. Plain Statement of Status: Known Key in the Same Volume (Not a Break)

These five wartime recognition-signal sheets of the Dutch East India Company (*Verenigde Oostindische Compagnie*, VOC) sit in Nationaal Archief (The Hague), collection `1.04.02`, `inv. 4532` (*Minuut- en kopie-uitgaande stukken van de commissie tot de secrete zaken*), scans `0020–0076`. Both physical cipher keys sit right beside the signals inside the very same volume:

1. **The 25 September 1737 Key (`N. 1`, scans `0020–0023`):** `30` drawn naval word signs, `34` drawn place/port signs, and `24` single-letter codes for the numbers `1–24` (*Caracters van getallen*: `a–d = 21–24`, `e–g = 20–18`, `h–m = 11–7`, `n–s = 17–12`, `t–z = 6–1`), ratified at The Hague on `25 September 1737` by seven members and advocates of the Secret Committee: **Ewout van Dishoeck, heer van Domburg** (Zeeland), **Balthasar Boreel** (Amsterdam), **Nicolaas Boogaert van Beloys** (Delft), **Gillis van Hoven** (Amsterdam), **Dirk Pietersz. Haak** (Enkhuizen), Second Advocate **Abraham Westerveen**, and First Advocate **Nicolaas Hartman**. Companion specimens `N. 2` (`0025–0026`) and interlinear `N. 3` (`0029–0030`) immediately follow.
2. **The 20 August 1749 Key (`N:o 1`, scans `0049–0057`; visual table on `0055–0056`):** `31` drawn naval word signs (`30` in the main column plus a left-margin entry for singular `schip` beside plural `scheepen`), `63` drawn place and North-about sea-route signs, and `26` bidirectional letter-number codes (`1–26`), ratified on `20 August 1749` (scan `0057`) and followed by worked examples `N:o 2–4` (`0059–0068`). Nearly all 1737 graphic glyphs were retained in 1749 with shuffled meanings (for example, `SUN_DOT` shifted from `Lantaarns` in 1737 to `Seijn` in 1749, `PP` from `dagh` to `Lesard`, and `M` from `naght` to `Pleijmouth`).

Reading the five signals is therefore **reading with a known key preserved beside the texts (`already solved` / `read with known key`), not a cryptanalytic break**.

Note on key grouping: the four War of the Austrian Succession signals (`1744-09-20`, `1745-10-08`, `1746-09-26`, `1748-09-23`) use the **1737 key**, while the Seven Years' War signal (`1756-09-09`) uses the **1749 key** (the same key used for three 1782 dispatches in companion target `voc1782`). All five recognition signals from `inv. 4532` (`0033–0076`) are presented together here so the signal series and the 1737-to-1749 key rotation can be read side by side; if strict single-key target separation is preferred when `voc1782` is merged, `1756-09-09` can move to `voc1782`.

## 2. Summary of the Five Wartime Recognition Signals and Strict Counts

Strict word counts ignore tokens without letters (the 13 single-letter number codes per signal, which decode to Arabic digits) and count only words settled before comparing the two independent transcriptions (`0` words were settled after comparison):

| Document | Archive Scans (`inv. 4532`) | Key | Day Shots / Pennant Dips (Return -> Cruisers) | Night Lanterns / Dips / Shots (Return -> Cruisers) | Hail Shots (Weather / Lee) & Port Replies (Lee / Weather) | Cipher Tokens | Strict Words |
|---|---|---|---|---|---|---:|---:|
| `1744-09-20` | `0041–0042` (docket `0044`: `20 7ber 1744 / 28 7ber 1747`; body redated `25. Sept: 1747`) | 1737 | `5` shots, `5` dips main -> `7` shots, `3` dips fore | `3` lanterns, `4` dips main, `5` shots -> `4` (`2` main + `2` fore), `3` shots | `3` / `5` shots; `Hoorn` / `Rotterdam` | `73 / 73` | `76 / 76` (`100%`) |
| `1745-10-08` | `0033–0034` (signed `Nicolaas. Hartman`) | 1737 | `6` shots, `6` dips fore -> `5` shots, `4` dips main | `4` lanterns, `6` dips fore, `7` shots -> `3` (`2` main + `1` fore), `5` shots | `5` / `3` shots; `Delff` / `Rotterdam` | `73 / 73` | `75 / 75` (`100%`) |
| `1746-09-26` | `0037` (docket `0040`: `26 7ber 1746`) | 1737 | `4` shots, `3` dips fore -> `7` shots, `4` dips main | `3` lanterns, `4` dips fore, `6` shots -> `5` (`3` fore + `2` main), `6` shots | `4` / `3` shots; `St. Heleen` / `Caab finisterre` | `73 / 73` | `77 / 77` (`100%`) |
| `1748-09-23` | `0045` (docket `0048`: `8 October 1745 / 23 7ber 1748`) | 1737 | `6` shots, `6` dips fore -> `5` shots, `4` dips main | `4` lanterns, `6` dips fore, `7` shots -> `3` (`2` main + `1` fore), `5` shots | `5` / `3` shots; `Delff` / `Rotterdam` | `73 / 73` | `75 / 75` (`100%`) |
| `1756-09-09` | `0073` (verso `0074`, docket `0076`; signed `C. Van der Hoop`) | 1749 | `5` shots, `5` dips main -> `7` shots, `3` dips fore | `3` lanterns, `4` dips main, `5` shots -> `6` (`4` main + `2` fore), `3` shots | `3` / `5` shots; `Hoorn` / `Rotterdam` | `73 / 73` | `89 / 89` (`100%`) |
| **Total** | | | | | | **`365 / 365`** | **`392 / 392` (`100%`)** |

Every night-reply clause carries an internal arithmetic check (`total = main + fore` or `fore + main`): `2 + 2 = 4` (`1744/1747`), `2 + 1 = 3` (`1745` and `1748`), `3 + 2 = 5` (`1746`), and `4 + 2 = 6` (`1756`).

## 3. Drawn Signs and Picture Places (`signs.tsv`)

Full machine-readable coordinates and Nationaal Archief 2000 px IIIF URLs for all `158` drawn signs (`64` in the 1737 key and `94` in the 1749 key) are in [`signs.tsv`](signs.tsv) and [`key.tsv`](key.tsv). All pixel bounding boxes (`x,y,w,h`) refer to the 2000 px wide scans of `NL-HaNA 1.04.02 inv. 4532`:

| Token | Plain ASCII Shape | Key | Scan / Place | BBox (`x,y,w,h` at 2000 px) | Visual Description | Key Entry | Occurrences |
|---|---|---|---|---|---|---|---:|
| `37_CIRCLE_TRI` | `CIRCLE_TRI` | 1737 | `0021` left r1 | `585,520,70,60` | circle enclosing upright triangle | Schoten | 20 |
| `37_SWORD` | `SWORD` | 1737 | `0021` left r2 | `535,580,200,55` | horizontal sword pointing right with round pommel and crossguard | schieten | 12 |
| `37_T_VBAR` | `T_VBAR` | 1737 | `0021` left r3 | `555,645,115,75` | T-bar with V-shaped stem | groff Canon | 12 |
| `37_STAR8` | `STAR8` | 1737 | `0021` left r4 | `565,725,110,70` | eight-spoked star | Wimpel | 8 |
| `37_CROSS_BOX_V` | `CROSS_BOX_V` | 1737 | `0021` left r5 | `590,800,70,85` | vertical rectangle with diagonal X inside | Groote steng | 9 |
| `37_WAVE_CURL` | `WAVE_CURL` | 1737 | `0021` left r6 | `560,890,115,50` | looped wave arch with curled left tail | op en nederhalen | 12 |
| `37_XX` | `XX` | 1737 | `0021` left r7 | `565,965,115,70` | double X (XX) | kruijssers off Oorlogscheepe | 8 |
| `37_SATURN` | `SATURN` | 1737 | `0021` left r8 | `565,1045,105,70` | h-shape with horizontal bar across ascender (Saturn sign) | Voorsteng | 11 |
| `37_RING_3LINES` | `RING_3LINES` | 1737 | `0021` left r9 | `585,1135,205,45` | small circle on left with three horizontal lines to right | Waaijen | 4 |
| `37_VENUS` | `VENUS` | 1737 | `0021` left r10 | `585,1195,65,70` | circle over small cross (Venus sign) | langsaam | 16 |
| `37_SUN_DOT` | `SUN_DOT` | 1737 | `0021` left r11 | `595,1280,70,50` | circle with central dot | Lantaarns | 8 |
| `37_TRIDENT` | `TRIDENT` | 1737 | `0021` left r12 | `580,1345,95,85` | trident (Psi) with crossbar on lower stem | fokke want | 0 |
| `37_OMEGA_BAR` | `OMEGA_BAR` | 1737 | `0021` left r13 | `530,1425,165,50` | arch (Omega) with long flat base bars left and right | groote want | 0 |
| `37_GRID_HULL_R` | `GRID_HULL_R` | 1737 | `0021` left r14 | `500,1490,280,55` | gridded oval hull followed by capital R | retourscheepen | 12 |
| `37_GRID_HULL` | `GRID_HULL` | 1737 | `0021` left r15 | `515,1555,215,50` | gridded oval hull (one horizontal, three/four vertical lines) | Scheepen | 16 |
| `37_HOOK_WAVE` | `HOOK_WAVE` | 1737 | `0021` left r16 | `520,1625,185,40` | C-hook on left extending into horizontal wavy line ending in dark tip | Seijn | 12 |
| `37_FLAG_STAFF` | `FLAG_STAFF` | 1737 | `0021` left r17 | `570,1665,95,85` | swallowtail pennant flying left on vertical staff | preijen | 8 |
| `37_CROSS_TRAP_BAR` | `CROSS_TRAP_BAR` | 1737 | `0021` left r18 | `530,1745,165,70` | horizontal bar with upright cross at left top and trapezoid hanging at right | loefwaart | 12 |
| `37_TRAP_RING_BAR` | `TRAP_RING_BAR` | 1737 | `0021` left r19 | `555,1845,160,60` | horizontal bar with trapezoid hanging at left and small circle at right | leijwaarste | 8 |
| `37_BOWTIE` | `BOWTIE` | 1737 | `0021` left r20 | `555,1915,115,70` | two triangles pointing toward each other | Ontmoeten | 4 |
| `37_ZERO_17` | `ZERO_17` | 1737 | `0021` left r21 | `560,2020,120,50` | numeral group 017 | Vergadering van 17ne | 0 |
| `37_BARRED_TRI` | `BARRED_TRI` | 1737 | `0021` left r22 | `575,2090,105,70` | upright triangle pierced by horizontal crossbar | Galjots | 0 |
| `37_TAURUS` | `TAURUS` | 1737 | `0021` left r23 | `585,2170,95,70` | circle with two upward horns (Taurus sign) | antwoorden | 16 |
| `37_SPLIT_RECT` | `SPLIT_RECT` | 1737 | `0021` left r24 | `530,2265,180,60` | long horizontal rectangle divided by middle horizontal line | roepen | 4 |
| `37_PP` | `PP` | 1737 | `0021` left r25 | `565,2345,115,75` | letters PP | dagh | 4 |
| `37_M` | `M` | 1737 | `0021` left r26 | `575,2440,95,65` | letter M | naght | 4 |
| `37_TREFOIL` | `TREFOIL` | 1737 | `0021` left r27 | `580,2505,80,80` | three-lobed clover/trefoil with short curly stem | Zee | 4 |
| `37_UP_ARROW` | `UP_ARROW` | 1737 | `0021` left r28 | `615,2585,55,90` | vertical arrow pointing up from flat base bar | Oorlogh | 0 |
| `37_FEATHER` | `FEATHER` | 1737 | `0021` left r29 | `600,2665,100,85` | slanted palm/feather branch | Vreede | 0 |
| `37_THREE_HUMPS` | `THREE_HUMPS` | 1737 | `0021` left r30 | `555,2740,165,60` | three-humped coastline/cloud profile on flat base | Ontdekken | 8 |
| `37_CROSS_4DOTS` | `CROSS_4DOTS` | 1737 | `0021` right r1 | `1235,1575,75,65` | upright cross with four dots in the quadrants | St. Heleen | 1 |
| `37_WIDE_TRI` | `WIDE_TRI` | 1737 | `0021` right r2 | `1225,1640,105,50` | wide hollow upright triangle | Caab de Goede Hoop | 0 |
| `37_VR` | `VR` | 1737 | `0021` right r3 | `1245,1695,70,60` | ligature VR | Ascension | 0 |
| `37_LOOP_CROSS` | `LOOP_CROSS` | 1737 | `0021` right r4 | `1215,1760,130,75` | cross on base bar with small loops at ends of horizontal arm | Soute Eijlanden | 0 |
| `37_TRIPLE_BAR_BOX` | `TRIPLE_BAR_BOX` | 1737 | `0021` right r5 | `1210,1850,130,55` | long horizontal double-chambered rectangle | Canarise Eijlanden | 0 |
| `37_XXX` | `XXX` | 1737 | `0021` right r6 | `1220,1910,105,60` | three Xs in a row (XXX) | Caab finisterre | 1 |
| `37_CROSSED_FORKS2` | `CROSSED_FORKS2` | 1737 | `0021` right r7 | `1220,1970,100,75` | two crossed two-pronged forks | heijsand | 0 |
| `37_SQ_DIAMOND_SQ` | `SQ_DIAMOND_SQ` | 1737 | `0021` right r8 | `1220,2055,105,40` | square, diamond, square in horizontal row | de sorlings | 0 |
| `37_BOOT_LEFT` | `BOOT_LEFT` | 1737 | `0021` right r9 | `1195,2105,135,65` | L-shaped boot pointing left | Lezard | 0 |
| `37_HAND_RIGHT` | `HAND_RIGHT` | 1737 | `0021` right r10 | `1210,2185,110,60` | cuffed hand pointing right with spread fingers | Pleijmouth | 0 |
| `37_PLUMED_6` | `PLUMED_6` | 1737 | `0021` right r11 | `1260,2240,90,75` | numeral 6 with long sweeping top plume | Wigt | 0 |
| `37_NUM_69` | `NUM_69` | 1737 | `0021` right r12 | `1230,2320,90,55` | numerals 69 | Engelse havens | 0 |
| `37_PILLARS_CROSS` | `PILLARS_CROSS` | 1737 | `0021` right r13 | `1235,2380,90,85` | double vertical post between top bar and thick base with small cross below | France havens | 0 |
| `37_RING_ARROW` | `RING_ARROW` | 1737 | `0021` right r14 | `1215,2475,135,50` | small circle on left with horizontal arrow pointing right | Spaanse havens | 0 |
| `37_FORK_POUCH` | `FORK_POUCH` | 1737 | `0021` right r15 | `1225,2535,115,65` | horizontal pouch forked on left and rounded on right | Portugeese havens | 0 |
| `37_WAVY_PAIR` | `WAVY_PAIR` | 1737 | `0021` right r16 | `1210,2605,140,60` | two parallel horizontal wavy lines | Deense havens | 0 |
| `37_TWO_DOT_BOX` | `TWO_DOT_BOX` | 1737 | `0021` right r17 | `1225,2690,125,55` | horizontal rectangle containing two dots | Sweedse havens | 0 |
| `37_SCROLL_CROWN` | `SCROLL_CROWN` | 1737 | `0021` right r18 | `1225,2745,85,80` | scrolled double-loop crown flourish on flat base | Bevesier | 0 |
| `37_CUP_SHIELD` | `CUP_SHIELD` | 1737 | `0022` left r1 | `535,215,70,80` | shield/cup closed at top with short bottom peg | Amsterdam | 0 |
| `37_DOUBLE_CROSS_POST` | `DOUBLE_CROSS_POST` | 1737 | `0022` left r2 | `540,300,85,70` | vertical post with two crossbars on wide base | Middelburg | 0 |
| `37_Y_FOOT` | `Y_FOOT` | 1737 | `0022` left r3 | `550,385,55,70` | capital Y on short foot bar | Delff | 2 |
| `37_RIBBON_LOOP` | `RIBBON_LOOP` | 1737 | `0022` left r4 | `540,470,70,60` | upright looped ribbon with two curled feet | Rotterdam | 3 |
| `37_CROSSED_SWORDS` | `CROSSED_SWORDS` | 1737 | `0022` left r5 | `510,540,115,85` | two crossed curved swords pointing upward | Hoorn | 1 |
| `37_TULIP_CROWN` | `TULIP_CROWN` | 1737 | `0022` left r6 | `555,640,65,95` | three-pointed tulip/crown cup with curved tail below | Enchuijsen | 0 |
| `37_THREE_RINGS` | `THREE_RINGS` | 1737 | `0022` right r1 | `1175,195,85,60` | three small circles (two over one) | Noordhoek van Hitland | 0 |
| `37_CRESCENT_CURL` | `CRESCENT_CURL` | 1737 | `0022` right r2 | `1185,265,60,70` | crescent open to right with inner curl | Zuijdhoek van Hitland | 0 |
| `37_DUMBBELL` | `DUMBBELL` | 1737 | `0022` right r3 | `1160,355,115,40` | two small circles connected by horizontal bar (dumbbell) | Canaal | 0 |
| `37_TUBE_UNDERLOOP` | `TUBE_UNDERLOOP` | 1737 | `0022` right r4 | `1130,415,160,50` | horizontal cannon/spyglass tube tilted slightly up-right with under-loop | fulo | 0 |
| `37_HOLLOW_CROSS` | `HOLLOW_CROSS` | 1737 | `0022` right r5 | `1190,470,90,70` | hollow Greek cross | Orcades | 0 |
| `37_SPECTACLES` | `SPECTACLES` | 1737 | `0022` right r6 | `1180,545,85,55` | pair of spectacles (two circles joined by top arch) | fero | 0 |
| `37_TILT_TOWER` | `TILT_TOWER` | 1737 | `0022` right r7 | `1180,600,80,90` | tilted banded cylinder/tower with cap | Hitland | 0 |
| `37_ANCHOR` | `ANCHOR` | 1737 | `0022` right r8 | `1190,695,100,75` | anchor with wide top stock and upturned flukes | fayerhil | 0 |
| `37_CROSSED_ARROWS` | `CROSSED_ARROWS` | 1737 | `0022` right r9 | `1195,765,90,75` | two crossed arrows pointing up-left and up-right | Sorles | 0 |
| `37_LENS_LOOP` | `LENS_LOOP` | 1737 | `0022` right r10 | `1150,840,180,50` | horizontal lens loop with crossed ends | 's Gravenhage | 0 |
| `49_SUN_DOT` | `SUN_DOT` | 1749 | `0055` left r1 | `485,555,40,40` | circle with central dot | Seijn | 3 |
| `49_DOUBLE_T` | `DOUBLE_T` | 1749 | `0055` left r2 | `475,610,65,35` | cursive double-t monogram (tt) | bij dag | 1 |
| `49_BARBELL_TUBE` | `BARBELL_TUBE` | 1749 | `0055` left r3 | `445,680,95,30` | horizontal cylinder with small circles at both ends | de Rethourscheepen | 3 |
| `49_NOTCH_BARS` | `NOTCH_BARS` | 1749 | `0055` left r4 | `440,760,105,55` | two horizontal bars, the lower dipping in a central U-notch | ontdekken | 2 |
| `49_DOWN_ARROW_T` | `DOWN_ARROW_T` | 1749 | `0055` left r5 | `455,840,75,70` | downward-pointing arrow under horizontal top bar | scheepen | 3 |
| `49_L_TRICIRCLE` | `L_TRICIRCLE` | 1749 | `0055` left_margin r5 | `155,855,80,55` | L-bracket with small circles at base ends and diagonal arm ending in circle | schip | 1 |
| `49_PLUS_CROSS` | `PLUS_CROSS` | 1749 | `0055` left r6 | `440,915,105,80` | thin upright cross (+) | schooten | 5 |
| `49_X_4TICKS` | `X_4TICKS` | 1749 | `0055` left r7 | `435,1000,110,85` | large X with four short ticks in top, bottom, left, right quadrants | schieten | 3 |
| `49_TALL_BARRED_TRI` | `TALL_BARRED_TRI` | 1749 | `0055` left r8 | `470,1110,50,70` | tall narrow upright triangle with two internal crossbars | grof Canon | 3 |
| `49_INV_TRI` | `INV_TRI` | 1749 | `0055` left r9 | `470,1200,50,35` | small inverted hollow triangle | langsaam | 4 |
| `49_VENUS` | `VENUS` | 1749 | `0055` left r10 | `475,1260,45,55` | circle over small cross (Venus sign) | wimpel | 2 |
| `49_V_3LOOPS` | `V_3LOOPS` | 1749 | `0055` left r11 | `465,1325,55,60` | V-fork with small circles at bottom vertex and both upper tips | voorsteng | 2 |
| `49_VA_LIG` | `VA_LIG` | 1749 | `0055` left r12 | `460,1400,75,60` | ligature VA | op en nederhalen | 3 |
| `49_E_CROSS_POST` | `E_CROSS_POST` | 1749 | `0055` left r13 | `445,1480,110,70` | vertical post on right-pointing L-base crossed by two horizontal bars | de kruijssers of Oorlogschepen | 2 |
| `49_LOOP_NINE` | `LOOP_NINE` | 1749 | `0055` left r14 | `455,1565,80,50` | looped stroke beside small 9-loop | antwoorden | 4 |
| `49_RIBBED_STAFF` | `RIBBED_STAFF` | 1749 | `0055` left r15 | `470,1625,85,95` | slanted staff with nine parallel diagonal ribs to right | groote Steng | 3 |
| `49_SEVEN_DOTS` | `SEVEN_DOTS` | 1749 | `0055` left r16 | `455,1740,70,50` | seven dots arranged 1 over 3 over 3 | waaijen | 1 |
| `49_OMEGA_BAR` | `OMEGA_BAR` | 1749 | `0055` left r17 | `445,1800,100,35` | arch (Omega) with flat horizontal extensions left and right | bij nagt | 1 |
| `49_CRESCENT_DBL` | `CRESCENT_DBL` | 1749 | `0055` left r18 | `470,1850,45,65` | double-contoured crescent open to right | lantaarns | 2 |
| `49_TRIDENT` | `TRIDENT` | 1749 | `0055` left r19 | `450,1915,80,80` | trident (Psi) with crossbar near base | praaijen | 2 |
| `49_SPLIT_OVAL` | `SPLIT_OVAL` | 1749 | `0055` left r20 | `470,2025,35,40` | oval split by vertical line | in zee | 1 |
| `49_XX` | `XX` | 1749 | `0055` left r21 | `445,2080,95,55` | double X (XX) | ontmoetende | 1 |
| `49_JUPITER` | `JUPITER` | 1749 | `0055` left r22 | `470,2150,55,60` | Jupiter sign (24-like monogram) | roepen | 1 |
| `49_NUM_69` | `NUM_69` | 1749 | `0055` left r23 | `475,2215,65,70` | numerals 69 | de loefwaarste | 3 |
| `49_MARS` | `MARS` | 1749 | `0055` left r24 | `480,2300,75,55` | circle with arrow pointing up-right (Mars sign) | de lijwaarste | 2 |
| `49_ORB_CROSS_4DOTS` | `ORB_CROSS_4DOTS` | 1749 | `0055` left r25 | `475,2365,45,60` | circle topped by cross flanked by four small dots | Fokkewant | 0 |
| `49_TAURUS_SQBAR` | `TAURUS_SQBAR` | 1749 | `0055` left r26 | `450,2435,95,50` | horned circle pierced by horizontal bar with small squares at ends | groote want | 0 |
| `49_S_SCROLL` | `S_SCROLL` | 1749 | `0055` left r27 | `460,2505,85,40` | horizontal S-scroll curling inward at both ends | oorlog | 0 |
| `49_SATURN` | `SATURN` | 1749 | `0055` left r28 | `480,2555,50,70` | h-shape with horizontal bar across ascender (Saturn sign) | vreede | 0 |
| `49_OVAL_FORK_KEY` | `OVAL_FORK_KEY` | 1749 | `0055` left r29 | `445,2630,100,55` | split oval on left connected by horizontal shaft to three-pronged fork on right | Vergadering van 17:ne | 0 |
| `49_CIRCLE_TRI` | `CIRCLE_TRI` | 1749 | `0055` left r30 | `470,2705,45,60` | circle enclosing upright triangle | [?Galjods] | 0 |
| `49_TRIPLE_CELL_BOX` | `TRIPLE_CELL_BOX` | 1749 | `0055` right r1 | `1160,2320,95,65` | horizontal rectangle divided by two internal horizontal bars | Haarlem | 0 |
| `49_WAVY_PAIR` | `WAVY_PAIR` | 1749 | `0055` right r2 | `1160,2405,100,50` | two parallel horizontal wavy lines | Delft | 0 |
| `49_STAR8` | `STAR8` | 1749 | `0055` right r3 | `1165,2465,90,80` | eight-spoked star | Leyden | 0 |
| `49_EV_LOOP` | `EV_LOOP` | 1749 | `0055` right r4 | `1195,2570,70,45` | looped eV monogram | Amsterdam | 0 |
| `49_UPRIGHT_TOWER` | `UPRIGHT_TOWER` | 1749 | `0055` right r5 | `1205,2605,40,110` | upright banded cylindrical tower with rounded top cap | Gouda | 0 |
| `49_CROSS_BOX_H` | `CROSS_BOX_H` | 1749 | `0055` right r6 | `1155,2720,105,50` | horizontal rectangle with diagonal X inside | Rotterdam | 1 |
| `49_CROSS_4RINGS` | `CROSS_4RINGS` | 1749 | `0055` right r7 | `1150,2775,115,110` | upright cross with four small open circles in the quadrants | Hoorn | 1 |
| `49_LONG_CROSS_RECT` | `LONG_CROSS_RECT` | 1749 | `0056` left r1 | `160,225,250,120` | long horizontal bar with upright cross at left top and vertical rectangle hanging at right | Enkhuijsen | 0 |
| `49_TWO_CROSS_BAR` | `TWO_CROSS_BAR` | 1749 | `0056` left r2 | `320,365,95,65` | horizontal bar with two small crosses on top and crossed stem hanging below | Middelburg | 0 |
| `49_SPECTACLES` | `SPECTACLES` | 1749 | `0056` left r3 | `300,455,95,55` | pair of spectacles (two circles joined by curved arch) | Vlissingen | 0 |
| `49_RING_3LINES` | `RING_3LINES` | 1749 | `0056` left r4 | `310,540,80,35` | small circle on left with three horizontal lines to right | Schravenhaage | 0 |
| `49_TAURUS` | `TAURUS` | 1749 | `0056` left r5 | `340,590,40,45` | small circle with two upward horns (Taurus sign) | Caap de goede hoop | 0 |
| `49_UP_ARROW` | `UP_ARROW` | 1749 | `0056` left r6 | `340,650,45,115` | tall vertical arrow pointing up from flat base bar | St. Heleen | 0 |
| `49_XX_GRILLE` | `XX_GRILLE` | 1749 | `0056` left r7 | `305,790,100,65` | rectangular grille framing double X | Adscension | 0 |
| `49_WIDE_TRI` | `WIDE_TRI` | 1749 | `0056` left r8 | `310,870,85,45` | wide hollow upright triangle | Zoute Eijlanden | 0 |
| `49_ONE_HUMP_BAR` | `ONE_HUMP_BAR` | 1749 | `0056` left r9 | `300,930,100,45` | horizontal rectangular bar with central rounded hump on top | Canarise Eijlanden | 0 |
| `49_X_4SQUARES` | `X_4SQUARES` | 1749 | `0056` left r10 | `305,1000,85,70` | diagonal X with small squares at four tips and central circle | Vlaamse Eijlanden | 0 |
| `49_FORK_POUCH` | `FORK_POUCH` | 1749 | `0056` left r11 | `315,1100,70,70` | pouch forked on left and rounded on right | Feijal | 0 |
| `49_ANCHOR` | `ANCHOR` | 1749 | `0056` left r12 | `305,1185,100,85` | anchor with top stock and upturned flukes | Lisbon | 0 |
| `49_TRAP_RING_BAR` | `TRAP_RING_BAR` | 1749 | `0056` left r13 | `305,1285,120,60` | horizontal bar with trapezoid hanging at left and small circle at right | Cabo finis terrae | 0 |
| `49_BOWTIE` | `BOWTIE` | 1749 | `0056` left r14 | `310,1345,100,75` | two triangles pointing toward each other | Heijsant | 0 |
| `49_ZIGZAG` | `ZIGZAG` | 1749 | `0056` left r15 | `330,1445,35,70` | vertical double zig-zag lightning stroke | Sorlings | 0 |
| `49_STEP_Z_RINGS` | `STEP_Z_RINGS` | 1749 | `0056` left r16 | `280,1510,100,75` | stepped Z-bar ending in small circles at bottom-left and top-right | 't Canaal | 0 |
| `49_CUFF_3POINTS` | `CUFF_3POINTS` | 1749 | `0056` left r17 | `325,1590,85,55` | horizontal cuff/hand rectangle with three points on right | 'T Yland Wigt | 0 |
| `49_CROSS_BOX_V` | `CROSS_BOX_V` | 1749 | `0056` left r18 | `350,1650,45,115` | tall vertical rectangle with diagonal X inside | Bevesier | 0 |
| `49_PP` | `PP` | 1749 | `0056` left r19 | `330,1790,90,50` | letters P.P. | Lesard | 0 |
| `49_M` | `M` | 1749 | `0056` left r20 | `340,1865,55,55` | letter M | Pleijmouth | 0 |
| `49_GAMMA_RING` | `GAMMA_RING` | 1749 | `0056` left r21 | `330,1935,70,55` | gamma-post pointing right with small circle on left stem | Porsmouth | 0 |
| `49_RIBBON_LOOP` | `RIBBON_LOOP` | 1749 | `0056` left r22 | `340,2020,55,55` | upright looped ribbon with curled feet | Wielingen | 0 |
| `49_CLUSTER_3RINGS` | `CLUSTER_3RINGS` | 1749 | `0056` left r23 | `345,2090,50,65` | three small clustered circles with wavy tail below | De. Maas | 0 |
| `49_PI_ARCH` | `PI_ARCH` | 1749 | `0056` left r24 | `330,2190,65,60` | square arch (Pi) with foot serifs | De Terraneufse banken | 0 |
| `49_CROSSED_SWORDS` | `CROSSED_SWORDS` | 1749 | `0056` left r25 | `315,2270,80,80` | two crossed swords pointing upward | Ysland | 0 |
| `49_Y_FOOT` | `Y_FOOT` | 1749 | `0056` left r26 | `325,2375,55,80` | capital Y on horizontal foot bar | Fero | 0 |
| `49_BARRED_CRESCENT` | `BARRED_CRESCENT` | 1749 | `0056` left r27 | `310,2480,70,75` | crescent open to right pierced by horizontal crossbar | Suderoe | 0 |
| `49_CROWN_3LOBES` | `CROWN_3LOBES` | 1749 | `0056` left r28 | `295,2550,110,70` | three-lobed scrolled crown on flat base | [?Fulo/Tulo] | 0 |
| `49_SCRIPT_X` | `SCRIPT_X` | 1749 | `0056` left r29 | `315,2665,55,50` | bold script x | de Lewijs Eijlanden | 0 |
| `49_TILT_TUBE_LOOP` | `TILT_TUBE_LOOP` | 1749 | `0056` left r30 | `300,2735,70,60` | diagonal cannon/spyglass tube tilted up-right with small top loop | 't Eijland Barro | 0 |
| `49_CUP_SHIELD` | `CUP_SHIELD` | 1749 | `0056` left r31 | `295,2825,65,60` | shield/cup closed at top with short bottom peg | de Orcades | 0 |
| `49_CIRCLE_X` | `CIRCLE_X` | 1749 | `0056` right r1 | `1100,250,70,70` | small circle crossed by diagonal X | Hitland | 0 |
| `49_TRI_ON_CROSS` | `TRI_ON_CROSS` | 1749 | `0056` right r2 | `1120,330,35,65` | small upright triangle over crossed vertical stem | Fayerhil | 0 |
| `49_TWO_DOT_BOX` | `TWO_DOT_BOX` | 1749 | `0056` right r3 | `1065,410,135,35` | long narrow horizontal rectangle containing two dots | Zuijdhoek van Hitland | 0 |
| `49_TUBE_CROSS` | `TUBE_CROSS` | 1749 | `0056` right r4 | `1055,455,150,100` | cross on base bar whose horizontal arm is a cylinder with open ends | Noordhoek van Hitland | 0 |
| `49_HOLLOW_CROSS` | `HOLLOW_CROSS` | 1749 | `0056` right r5 | `1100,580,85,100` | hollow Greek cross | Boekenesse | 0 |
| `49_FLAG_STAFF` | `FLAG_STAFF` | 1749 | `0056` right r6 | `1120,700,70,95` | swallowtail pennant flying left on tall staff with base | 't Land van Stad | 0 |
| `49_THREE_RINGS` | `THREE_RINGS` | 1749 | `0056` right r7 | `1110,825,70,70` | three small open circles (two over one) | Bergen in Noordweegen | 0 |
| `49_DROP_LOOP` | `DROP_LOOP` | 1749 | `0056` right r8 | `1125,915,35,80` | vertical drop/pendulum loop pointed at top | 't liet van Bergen | 0 |
| `49_AAA_MACRON` | `AAA_MACRON` | 1749 | `0056` right r9 | `1065,1025,135,50` | three lowercase a letters with macrons (a. a. a.) | Shager Rack | 0 |
| `49_QUINCUNX_DOTS` | `QUINCUNX_DOTS` | 1749 | `0056` right r10 | `1095,1100,55,50` | five dots in quincunx pattern | Schagen | 0 |
| `49_V_KEY_WARDS` | `V_KEY_WARDS` | 1749 | `0056` right r11 | `1065,1160,120,60` | small circle with two V-arms ending in key wards | De Eijder | 0 |
| `49_DOUBLE_GATE` | `DOUBLE_GATE` | 1749 | `0056` right r12 | `1075,1230,120,100` | two vertical posts crossed by double horizontal bar | Tonningen | 0 |
| `49_FIVE_POINT_CUP` | `FIVE_POINT_CUP` | 1749 | `0056` right r13 | `1095,1335,50,95` | vertical hand/tulip cup with five top points and bottom stem | De Elve | 0 |
| `49_CIRCLE_CROSSES` | `CIRCLE_CROSSES` | 1749 | `0056` right r14 | `1070,1455,65,70` | circle enclosing small diagonal crosses | Doggers sand | 0 |
| `49_MERCURY_ARCH` | `MERCURY_ARCH` | 1749 | `0056` right r15 | `1090,1530,85,55` | horned Mercury-like figure joined to small arch and flat right tail | Ameland | 0 |
| `49_RECT_RING_ROD` | `RECT_RING_ROD` | 1749 | `0056` right r16 | `1095,1580,115,90` | tilted rectangle pierced diagonally by rod with circles at both ends | Ter Schelling | 0 |
| `49_IBEAM_DOTBOXES` | `IBEAM_DOTBOXES` | 1749 | `0056` right r17 | `1120,1690,55,130` | vertical shaft connecting two small horizontal boxes of three dots | 'T' Vlie | 0 |
| `49_AA` | `AA` | 1749 | `0056` right r18 | `1115,1850,100,50` | letters A A | Texel | 0 |
| `49_LENS_LOOP` | `LENS_LOOP` | 1749 | `0056` right r19 | `1100,1930,135,40` | horizontal lens loop with crossed ends | halver Zee | 0 |
| `49_BOOT_LEFT` | `BOOT_LEFT` | 1749 | `0056` right r20 | `1100,1975,135,65` | L-shaped boot pointing left | Spaanse havens | 0 |
| `49_RING_CURVED_HORN` | `RING_CURVED_HORN` | 1749 | `0056` right r21 | `1115,2065,80,60` | small segmented curved horn rising up-right from bottom-left ring | Portugeese havens | 0 |
| `49_CROSSED_FORKS3` | `CROSSED_FORKS3` | 1749 | `0056` right r22 | `1135,2115,100,85` | two crossed three-pronged pitchforks | Franse havens | 0 |
| `49_VR` | `VR` | 1749 | `0056` right r23 | `1135,2220,100,55` | ligature VR | Engelse Havens | 0 |
| `49_RING_SQ_ARROW` | `RING_SQ_ARROW` | 1749 | `0056` right r24 | `1120,2315,130,40` | small circle on left with arrow pointing right through split square | Sweedse Havens | 0 |
| `49_SQ_TRI_SQ` | `SQ_TRI_SQ` | 1749 | `0056` right r25 | `1130,2380,130,35` | square, right-pointing triangle, square in horizontal row | Deense Havens | 0 |

## Transcription doubts

- **Document cipher tokens:** Two independent blind AI transcriptions from the 2000 px scans agreed on `365 / 365` cipher tokens (`73 / 73` on each of the five signals) and `208 / 208` key meanings. Seven visually subtle drawn-sign occurrences decide counted words (no human check yet):
  1. `1745-10-08` scan `0034` L03 (`37_Y_FOOT` = `Delff`): carries two tiny stray dots above the `Y`, checked at 2000 px against `37_Y_FOOT` on scan `0022` (`550,385,55,70`) and matching parallel `0045` L19 (`Delff` paired with `Rotterdam`).
  2. `1744-09-20` scan `0041` L19 (`37_CROSSED_SWORDS` = `Hoorn`): checked on a 2000 px enlargement showing curved blades and bottom sword-hilts (`Hoorn`, `0022` left r5), distinct from straight barbed arrows (`Sorles`, `0022` right r9).
  3. `1748-09-23` scan `0045` L20 (`37_RIBBON_LOOP` = `Rotterdam`): preceded by a rubbed-out horned circle where the clerk began repeating `antwoorden` after `van` and erased it before drawing `Rotterdam`.
  4. `1746-09-26` scan `0037` L18 (`37_CROSS_4DOTS` = `St. Heleen`): cross with four quadrant dots (`0021` right r1), paired with `37_XXX` (`Caab finisterre`) on L19.
  5. `1756-09-09` scan `0073` L18 (`49_L_TRICIRCLE` = `schip`): matches the singular `schip` sign added in the left margin of scan `0055` (`155,855,80,55`) beside plural `scheepen`.
  6. `1744-09-20` scan `0041` L15 (`37_FLAG_STAFF` = `preijen`): staff touches the struck-out duplicate heading line immediately above.
  7. `1745-10-08` scan `0033` L03 (`37_SWORD` = `schieten`): drawn tilted up-right immediately after `37_CIRCLE_TRI` (`Schoten`).
- **Unused 1749 key spellings (`49_CIRCLE_TRI` = `[?Galjods]`, `49_CROWN_3LOBES` = `[?Fulo/Tulo]`):** neither sign occurs in `1756-09-09`; both are marked doubtful in `key.tsv` to remain consistent with companion target `voc1782`.

## Remaining gaps

- none: `{total_strict_words} / {total_strict_words}` lettered cipher words (`365 / 365` cipher tokens) across all five signals are read directly from the 1737 and 1749 keys in the same volume (`0` holes).

## Escalation

- **Keys and worked examples in the same volume (`inv. 4532`):** inspected in full at 2000 px (`0020–0023` and `0025–0030` for 1737; `0055–0057` and `0059–0068` for 1749).
- **Dockets and verso pages (`0035–0036`, `0038–0040`, `0043–0044`, `0046–0048`, `0074–0076`):** inspected in full, establishing the `7ber` (September) docket dates on `0040` (`26 7ber 1746`), `0044` (`20 7ber 1744 / 28 7ber 1747`), and `0048` (`8 October 1745 / 23 7ber 1748`) and the clear North-about sailing order on `0074`.
- **Printed monographs and Cape incoming archives:** Karl de Leeuw (*Cryptology and Statecraft in the Dutch Republic*, 2000), Bruijn/Gaastra/Schöffer (*Dutch-Asiatic Shipping*, 1987), and physical Cape Town Archives Repository (`KAB`) secret packets could not be consulted online and remain noted as closed in [`PRIOR_ART.md`](PRIOR_ART.md).

## AI Disclosure and Human Review

Anthropic Claude and Google Gemini models located the manuscripts in Nationaal Archief `1.04.02 inv. 4532`, performed two independent blind transcriptions of the 1737 and 1749 keys and all five signals, ran the programmatic comparisons and validation checks, and prepared these files. All model reviews are internal. Human review: none yet. Craig Vander Galien directed the work and takes responsibility for the submission.
