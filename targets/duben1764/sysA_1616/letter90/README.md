# duben1764, system A (catalogue 1616): the letter on images 90R-93L, read in part with key_c01; 87-89 is not system A

Work of 17 Nov 2026 on Chiffer n:o 1 (Riksarkivet K 259, IIIF A0073297), following `dudout/system_a/INVENTORY_chiffer1.md`.
Text files only; images on the Riksarkivet IIIF server (`https://lbiiif.riksarkivet.se/arkis!A0073297_NNNNN/full/max/0/default.jpg`).

| file | what it is |
|---|---|
| `c90R-93L_pass1.txt`, `c90R-93L_pass2.txt` | two transcriptions of 90R, 91L, 91R, 92L, 92R, 93L (93 number lines, 1,585 groups of 100 or above). Pass 1 from full-width 4-line strips, pass 2 from zoomed half-lines, made without re-reading pass 1 |
| `disagreements.txt` | the 36 groups where the passes differ and the reading kept (settled on the image) |
| `c90R-93L_merged.txt` | the merged transcription (header explains the one normalisation: this scribe writes 3 open, like 0; 370, 420, 580 are 373, 423, 583) |
| `decode_90R-93L_key_c01.txt` | the merged text decoded with `key_c01` unchanged (`<nnn>` = group not in the key) |
| `reading_90R-93L_tagged.txt` | the reading line by line: sure words, {probable} words, ‹n› = an unresolved span of about n words |
| `c87L_first3lines_test.txt`, `decode_87L_first3lines_key_c01.txt` | three lines of 87L and their decode with key_c01 (no French) |
| `decode_plain.py` | the decoder used (groups below 100 dropped, unknown groups shown) |

## Findings

1. **90R-93L is a system A letter with no contemporary decipherment found.** key_c01 (unchanged, SHA 3fcecea8...) decodes
   1,265 of the 1,585 groups of 100 or above (80 %); the decode is French from the first line ("il seroit difficile, mon cher
   Comte, de ..."). Nothing is written above or between the cipher lines on 90R-93L (one inserted cipher group string on 91L.03
   and 91L.13 only). The clear of 30 Jan [1764] on 94-95 is **not** its decipherment: its opening ("La maniere dont on a recu
   ici ...") and its content (Orlov, Poniatowski, Rakief) do not follow the decode, and no line of the decode places in it.
   The letter ends on 93L.02 with the nulls 16.136.96.743, as it began with 96.70.

2. **Reading (Daniel's rule): read in part, about 44 %.** Word count from `reading_90R-93L_tagged.txt`: 349 sure + 32 probable
   out of about 876 words (the unresolved spans are estimated at 495 words from the group count). The unread part is mostly
   where key_c01 has no value (320 groups, 158 distinct values) or a value cut badly by the 27 Oct alignment ("limp", "kie",
   "uran", "sama"). No new key is proposed or frozen here; values suggested by the sense are only marked {probable}.

3. **87L-89R is not system A.** Three lines of 87L decoded with key_c01 give no French ("in sama t t so ac r ...", see the
   two 87L files); its value profile already differed (INVENTORY). It is in another hand. Whether the 30 Jan clear on 94-95
   is its decipherment is open (it would need another key).

4. **Interlinear check, Chiffer n:o 1.** Images 87-93 and 104-107 and 112-115 were looked at for interlinear decipherment
   (full-size images, 17 Nov 2026): there is none; the contemporary decipherments of this file are separate clear pages
   (97R-99L, 102R-103R, 106R-107L, 109R-110L, 116-117), as the INVENTORY lists. Only the 15 Nov 1765 letter (124R-126, outside
   Chiffer n:o 1) carries an interlinear gloss.

## What the letter says (from the readable parts; English)

Düben (the hand and system of the St Petersburg letters to "mon cher Comte", Gyldenstolpe) writes that it would be difficult
to express [his feelings] about what he has just [received]; he has been reproached with little zeal for the service of Her
Majesty at the very time when he did everything in the world to prove his attachment, but his efforts were useless. He gave
the Empress the assurances of the King's friendship and reported her dispositions; he neglected nothing to press her to fulfil
them, did all he could, but "the unhappy turn of affairs" prevented success: "it is assuredly not my fault"; the promises the
Empress had made to take an interest [in the King's affairs] ... on condition of a perfect reciprocity, on which he had given
strong assurances. Count Panin disapproved of measures taken; he began to show doubts about [the] sincerity [of the Swedish
court], about the little confidence shown to its old servants and its visible predilection for [one] party, and then the
election of the Marshal of the Diet made the same ideas ... useless; [the Empress acts] in concert with the King of
[Prussia]. Later passages speak of what he has always done for the Empress, of "persecution", of an invariable [attachment],
of his very unhappy position, of justice, asks [the Count] above all to help his cause, mentions what comes "from the
Empress's side", and closes with the measures taken by Her Majesty and "the bottom of my heart".

The date is not in the cipher read so far. The content (Diet marshal election, Panin's doubts, promises of the Empress)
fits the late summer or autumn of 1765 (Diet opened in Feb 1765) better than early 1764; to be checked.

## Limits

Transcription by one reader (an AI agent), two passes, not checked by a palaeographer. The second pass was made by the same
reader, so it is not fully independent. No measure was run (the letter has no clear); nothing here is a new key.

## Re-run (from `targets/duben1764/`)
```
python3 -I sysA_1616/letter90/decode_plain.py dudout/system_a/key_c01.json sysA_1616/letter90/c90R-93L_merged.txt
```

## Addendum, 17 Nov 2026 (later): re-read with key_c02
`../keyc02/key_c02.json` (324 groups) knows 1,492 of the 1,585 groups (94 %). Decode: `decode_90R-93L_key_c02.txt`;
tagged reading: `reading_90R-93L_key_c02_tagged.txt`: 698 sure + 23 probable of about 895 words, strict share **0.78**
(0.435 with key_c01). Still "read in part" under the 95 % rule. Caution: about 48 key_c02 values were read by sense in this
letter, and key_c02 failed its pre-registered bar on 20/31 Aug 1764 (CA 0.831 < 0.85; `../aug1764/`).

## Addendum, 17 Nov 2026 (latest): strict recount after key_c02 passed on 15/4 May 1764
key_c02 unchanged (passed its second pre-registered test, `../may1764/`). Two groups re-read on the image (393 -> 323, 930 -> 233); the
13 key_c02 values read by sense here and never met in a period clear now make a word probable; 30 conjectured values for missing groups
are kept apart (`check_c02/`). Strict count: **651 sure + 81 probable of about 860 words (sure 0.757; sure + probable 0.851): read in part.**
87L with key_c02 (39 of 46 groups known on the three transcribed lines) still gives no French ("autr man ... in ti sa t t so ac r"): 87-89
is not system A, as found with key_c01; not pursued.

## Addendum, 26 Nov 2026: four sense values counted probable (review of PR #759)
Four key_c02 values had been counted as "confirmed by a period clear", though the clears give as many or more mismatching
emissions as matches: 252 eil (2 matches, 4 mismatches), 355 ig (2/2), 360 jo (1/4) and 405 leursma (1/2). The words on
them are now **probable** in `check_c02/reading_90R-93L_key_c02_strict_plate1711.txt` (Leurs Majestés ×5, témoignoit,
ajouter, pareille; `check_c02/sense_values_vs_period_clears.tsv` gives the new status). Count:
**641 sure + 93 probable of about 858 words (sure 0.747; sure + probable 0.855): read in part.** key_c02, the transcriptions
and the measures are unchanged. `reading_90R-93L_key_c02_tagged.txt` is marked superseded: it counted the sense values as
sure on the ground that key_c02 had passed on 20/31 Aug 1764, which it did not. The blind digit sheet of 17 Nov, with the
answers and their SHA-256, is in `../blind_digit_sheet_1711/`.

## Third reading of 90R04–06

[Three corrections](90r-third-reading.tsv) have support from the manuscript and both keys. Counts in the table start at one on each physical line and exclude the vertical rulings. The original merged and D copies record the two readings being compared.

Use the [Riksarkivet full image of folio 90](https://lbiiif.riksarkivet.se/arkis!A0073297_00090/full/max/0/default.jpg) at 6600 × 4296. Crop x=3520–6450 for line 4 (y=1300–1390) and line 5 (y=1470–1550). For line 6, crop x=3500–6490, y=1625–1730.

- **90R04 g19 = 218 (de).** The final figure has the dark head and returning foot of the 8 earlier in 218 before 512. The line break then gives *que de / me voir*.
- **90R05 g2 = 675 (voir).** The middle digit has a short head over a diagonal, like the 7 in 271 later in the line.
- **90R06 g16 = 283 (fait).** The terminal sign opens left and has rounded upper and lower strokes, like the 3 in the first group of the line. The sequence gives *que j'ai fait tout au / monde*.

Replay these replacements with `../keyc02/key_c02.json` or Kvant's `key_490_plus_30_provenance.tsv` in `../../kvant_90R-93L/r31_2026-12-09/`. Both tables give the values shown. The word counts in the earlier reports apply to their respective transcriptions. [Visual comparison and replay discussion](https://github.com/dbourdeau/cyphersolver/issues/1594#issuecomment-7616688447)

### Further checks on 90R11–14

For these lines use x=3510–6480 and y=2480–2590, 2650–2760, 2820–2950 and 3000–3110, respectively. The last column of the table continues to give the value used in the cited replay. For 533 the tables record different cuts of the plaintext.

- **90R11 g15 = 533.** The first digit's upper hook resembles the 5 at the opening of the same line. Under C02, 533 gives *princesse*, already supplied in D's reading of *de cette Princesse*. Kvant's table gives *tepri* for 533, whereas D copies 433 and its replay gives *met*.
- **90R12 g5 = 302.** The first digit is open at upper left. C02 gives *g*. In `492 302 406 305` that gives *ne g li ge*. Under Kvant's table this individual value is also *g*, while 492 gives *os*.
- **90R12 g18 = 373.** The last sign is the scribe’s open 3. Both keys give *is*, at the line break in *réalis|er*.
- **90R13 g5 = 667.** The last digit has a short head and slanting stem. Both keys give *vo* here. It is followed by 344 and 399 in *voilà*.
- **90R14 g15 = 649.** The last digit descends below the neighboring 4; compare final 9 in 419 and 399 on the same line. Both keys give *ur* here, completing the middle of *malheureuse* under C02.

### Last three lines of 90R

Crop x=3500–6480 with y=3150–3290, 3330–3460 and 3500–3650 for lines 15–17 respectively.

- **90R15 g20 = 449 (n).** The terminal digit has a fine rounded head and a descending tail. Both keys give 449 as witnessed N, giving *n'est* across the line break with Kvant's values for 549 and 263. D's 447 needs its alphabetical conjecture for N.
- **90R16 g6 = 431 (ment).** The middle figure opens on the left with two rounded strokes. Both keys give *ment*, completing *assurément* after 131 586 555.
- **90R16 g10 = 278 (fa).** The final figure shows a knotted upper and lower stroke, like the 8 ending 528 farther right. C02 gives *fa* for both candidates; Kvant gives *fa* for 278. This supports *faute* with 660 and 243.
- **90R16 g14 = 403 (les).** The final digit opens to the left above a rounded lower stroke. Both keys read *les*. Group 70 still precedes it and has no value in either key.
- **90R17 g10 = 367.** The thin final head and descending oblique stroke match the 7 in 17 immediately to the left. The TSV gives C02's *rets*. Kvant's *intere* yields *s'intéresser* in this line with 579 17 before and 583 552 after.

## Opening of 91L

The [91L comparison table](91l-third-reading.tsv) records tentative visual preferences with question marks. Use the [6600 × 4296 folio 91 image](https://lbiiif.riksarkivet.se/arkis!A0073297_00091/full/max/0/default.jpg), x=450–3340. The y-ranges for lines 1, 2 and 4 are 710–864, 900–1050 and 1240–1400. The key columns give values for the visually preferred groups with the question marks stripped. A blank means the table has no entry.

- **91L01 g1 looks like 520**, with the first digit resembling the 5 in 595 later in the line. Both keys give *pour*, whereas 220 gives *do* and the published D reading uses it with 660 and 243 for *doute*. The page break and resulting syntax need further checking.
- **91L02 g3 is 218.** The last digit has a small loop and low return, similar to the 8 of g2. Both keys give *de*, consistent with *réciprocité de la part de celle-ci*. The variant 217 also gives *de* in C02 but has a different value in Kvant's table.
- **91L04 g6 is 683.** The initial digit has the open, rising curve of the two 6s in 609 on this line. Compare the short head of the initial 5 in 583 at g15. Kvant's key reads both 683 and 583 as *se*, the first syllable of the proposed *semblant*. C02 lacks 683.
- **91L04 g8 and g17 have nearly identical final digits.** They are rounded with openings at left, perhaps the scribe’s open 3. With 143, both keys give B. The nearby groups can then read *semblant* in D's first occurrence if the next disputed group is 472 = *nt*. The latter group has an open rounded ending visually closer to the final group of the line (470 in both copies). Keep the exact digits and the repetition provisional.

### 91L05–08

For these comparisons use x=390–3340 on the same folio 91 image and y=1410–1560, 1590–1740, 1760–1900 and 1930–2070 for lines 5–8.

- **91L05 g12 = 435 (mi).** The final 5 has a short hooked head like the final digit of 505 earlier in the line. There is no long descender like the one on the 9 immediately before 526. Both keys give *mi*. With the surrounding groups in D's *premiers*, the replacement yields literal `premiere` (526 435 261 279) in Kvant's key, closer to the proposed reading.
- **91L06 g8 = 78.** Just after the ruling the second digit loops back, unlike the open top and extending crossbar of 4 in the following 421. Kvant's key gives *i*. This removes the unknown 74 from D's *Mais*, although the raw string with 421 and 370 is `imas`.
- **91L07 g12 = 453 (ni).** Its last digit has the curved upper and lower strokes of open 3, like the last digit in 183 later on the line. Both keys give *ni*. With 499 453 448, Kvant's replay gives *Panin* exactly.
- **91L08 g13–14 = 553 223.** Both terminal digits open to the left, unlike the oval ending of the following 220. Kvant's key gives *r des*, so the sequence 421 552 540 553 223 220 660 262 gives *marquer des doutes*. D had supplied *des* over a group it copied as a second 220. C02 agrees on *r* and assigns only *s* to 223.

### 91L09–12

Use x=340–3340 on the folio 91 image and y=2100–2240, 2270–2410, 2430–2580 and 2590–2740 for lines 9–12.

- **91L09 g6 and g8 are 618 and 118.** Both have a compact final loop without the long hanging stroke of a 9. The first gives *te* at the end of *sincérité*. The second gives *al* at the start of *alléguant*, replayed as `allegant` in Kvant's table.
- **91L09 g15 and g21 stay provisional.** The final figure of g15 has a thin downward extension consistent with 9. Both keys give *di* on that reading, and the syntax suggests *de*. For g21 the middle figure is faint. It appears to have a short sloping stroke like the 7 in g4, but `la cour` in D requires 190. Keep the digit uncertain.
- **91L10 g9 is 123 (an).** The rounded terminal has an opening like the open 3 in 583. Both keys have *an* for 123. Kvant also uses an alphabetically inferred *an* for 120, but the entry for 123 is witnessed in a gloss. This yields *anciens* without relying on the alphabetical inference.
- **91L11 g5 tentatively reads 168.** The terminal digit is dark and looks folded at its foot; the 6s of 666 on the same line are open and sweep higher. Both keys give *c* for 168. In Kvant's replay `526 219 402 168 622` gives literal `predilectio`.
- **91L12 g4 is 607.** Compare its final short stroke with the longer loop and curved descender of 9 in 499 three groups earlier. With Kvant's key the sequence `499 579 581 607` gives *passat*; C02 assigns doubled *tt* to the last group.

### 91L13–16

For these lines use x=320–3340 and y=2780–2930, 2950–3100, 3120–3270 and 3280–3440 respectively. The table marks a witnessed null as `(null)` and an unresolved value as `?` here.

- **91L13 g16 is 218** (both keys *de*). The terminal 8 resembles that in the opening 218. At g18 the rising figure immediately before 219 is crossed by a curving stroke from above. The visible written sequence favors **17**, a null, over 117.
- **91L14 g3 is 508** (*pour*). The last figure has a compact paired loop like the ending of 628 later in the line. At g5 the central figure appears angled like 4, favoring **142?**. Neither key has a value for 142, so *pour les … autres* remains partial.
- **91L15 g18 is 539.** Compare the middle digit's upper bend and rounded lower end with the 3 of the preceding 553. The final digit has a long descending stroke much like the 9 in the following 609. Kvant's value *qua* yields literal `remarquat` from `555 421 553 539 609`. The syntax and ending still need interpretation.
- **91L16 g6 is 406** (*li* in both tables), with a closed middle figure. The four groups `507 406 619 540` give *politique* in both keys.
- **91L16 g12 is 362.** Its initial digit has the same open form as the 3 of 395 earlier on the line. It gives *imperatrice* in C02 and *perat* in Kvant's key.
- **91L16 g18–19 are 136 401.** The middle digit of the first group has two rounded strokes. The second group ends in a straight slanted stroke, as in 401 at the end of 91L17. Kvant's key now gives *avec le*, immediately before the group read as *Roi* at the start of the next line.

## Opening of 91R

The [91R comparison table](91r-third-reading.tsv) uses the same folio 91 image as the 91L table. Crop x=3500–6490 and y=760–900, 930–1070 and 1090–1230 for the disputed groups in lines 1–3.

- **91R01 g11 is 431.** The middle sign has a rounded lower stroke like that of 431 on the following line. Both tables give *ment*. With 257 304 305 before it and 579 after it, the sequence replays as literal `engagements` in Kvant's table, where the copy with 421 gave `engagemas`.
- **91R02 g2 may be 619.** The last figure dips slightly below the preceding stroke. Kvant's reading *contractés* across the page break needs 618 (*te*), while 619 gives *ti*. The small and ink-heavy last figure leaves both options open.
- **91R03 g3 and g11 both favor 423.** Their final figures resemble one another and the open 3 in 373 at g8. Both tables give *me*. The second occurrence follows 182 (*comm* in Kvant), producing literal `commme` before *un homme* in Kvant’s key and `come` in C02, both consistent with intended *comme*. The first follows an ink-heavy 51? with unresolved ending.
- **91R03 g5 may be 304** (*ga*), with a round, dark lower stroke like 304 on line 1. The following *r* from 552 would give `regar` from 555 304 552 in Kvant's table. This supports the start of *regardant*, with the rest of the word still uncertain. Its g8 looks like 373 (*is*) under the scribe's open-3 convention.

### 91R05–10

Use x=3500–6490. For lines 5, 6, 8, 9 and 10 the y-ranges are 1480–1650, 1650–1820, 1985–2155, 2150–2320 and 2320–2480. A question mark in a key column denotes an unavailable value.

- **91R05 g4 and 91R08 g20 are both 503** (*par* in both keys). Their final figures have a rounded stroke that opens to the left. At the end of line 8, 503 and the opening 401 of line 9 replay as *parle*, supplying the letters for *parlé*.
- **91R06 g12 is 423** (*me*). Its final digit looks open, like the 3 in 203 later on the same line.
- **91R09 g10–11 are 281 373** (*fo is* in both keys). The middle of 281 has a rounded double stroke comparable to 8 in the opening 218. The last digit of 373 opens on the left. The preceding groups between the numeral and *fois* still need explanation.
- **91R10 g14 is 453** (*ni*). Its last figure opens on the left and resembles the final 3 of 243 at the start of this line. At **g16, 521** begins with the short upper hook typical of 5. Kvant's key reads the resulting sequence `351 448 17 117 453 452 521 138 552` as `jenaininepuisavoir`, or *je n'ai ni ne puis avoir*. C02 has no value for 521.

### 91R11–14

Use x=3470–6490 and y=2490–2645, 2660–2810, 2820–2980 and 2990–3140 for lines 11–14.

- **91R11 g10 favors 96.** A heavy stroke overlaps the first figure, but there is room for two digits between the period after 254 and the period before 581. Kvant's key takes 96 as a null, giving *d'elle sa* from `213 254 96 581`. The competing 196 introduces *ch* before *sa*. At **g19 read 130**, with the open middle digit resembling the scribe's 3. The 130 value differs across the two tables (*ar* in C02, *r* in Kvant), so *égard* still needs editorial interpretation.
- **91R12 g10 is 423** (*me* in both keys). Its final open 3 resembles that ending the earlier 263. Under Kvant's key `505 361 243 423` gives *peine me*, across the boundary in *à peine me regarde-t-elle*.
- **91R13 g10 is 233** (*dre*). Its final two figures have the same open form. This gives *rendre* from `555 448 233` in Kvant's key. At **g15 read 63**, with an open terminal stroke. It acts as a null in Kvant's key, allowing the next two groups 199 and 583 to yield *chose*.
- **91R14 g7 is 263** (*est*), with an open last digit resembling the final 3 of 473 later in the same line. Under Kvant's key the next three groups complete *est témoin*.

## Combined replay against D

Run `python targets/duben1764/sysA_1616/letter90/replay_third_reading.py` from the repository root. It checks all table positions against Kvant's archived D transcription and applies the numeric readings with no question mark. For each changed line it prints the original and revised groups alongside both direct replays under Kvant's key. Unknown groups remain in brackets and the key's nulls disappear from the plaintext columns. The current tables change 69 groups across 46 lines of D. These are changed cipher groups, and some already supported the same reading. The replay does not recalculate word coverage.

## Opening of 92L

The [92L comparison table](92l-third-reading.tsv) uses the [6728 × 4424 archive image of folio 92](https://lbiiif.riksarkivet.se/arkis!A0073297_00092/full/max/0/default.jpg). Crop x=680–3490 and y=1000–1190, 1330–1530, 1500–1710 and 1670–1890 for lines 2, 4, 5 and 6, respectively.

- **92L02 g2–3 are 374 418.** The first digit of g2 is rounded and open, like the 3 in the later 357. The last digit of g3 has a compact double loop with no long descender. With the preceding 220 this gives *doit m…* in both keys.
- **92L04 g6, g9 and g14 are 213, 618 and 556.** G6 has the scribe's rounded open 3. The final digit of 618 has a small double loop rather than the high arc of 6. The middle digit of 556 resembles its neighboring 5 more than the 8 of 618. Kvant's key gives *d'un côté* and *rien* from the corrected groups and their neighbors.
- **92L05 g7 and g11 are 218 and 351.** The former matches 218 twice elsewhere in the line; the latter ends with the narrow slanted stroke of 1. The groups give *de* and *je* in *que de l'autre je déteste*.
- **92L06 g2 and g5 are 368 and 283.** The terminal digit of 368 is looped like the 8 within 283. The latter has a rounded open 3 at the end, distinct from the closed 0 of the following 620. Under Kvant's key the resulting phrase is *toujours fait* across the line break.
- **92L06 g13 is 505**, with the same two short hooks separated by an oval as the later instance at g16. It gives *pe*, restoring *s'appelle* in Kvant's replay. **G17–18 are 553 583**, each with an open curved end, and the middle figure of 583 has paired loops. With the preceding 505, both tables give *perse* at the start of the proposed *persécution*.

### 92L07–11

Use x=510–3470 on the full folio 92 image. The y-ranges for lines 7, 9, 10 and 11 are 1840–2070, 2190–2420, 2350–2570 and 2520–2750.

- **92L07 g4–5, g9 and g11 are 278 184, 583 and 595.** In g4 the first digit has the sloping top stroke of 2 and the last a tight double loop. The middle digit of g5 looks looped like 8. G9 has an open 3 at the end. G11 has a central loop and sloping tail like 9. These choices give `mafacondepensersurcesujet` under both keys. The earlier D interpretation *Ma conduite* was supplied over a different literal output. Kvant's code for *sur* here is now witnessed (595), replacing the inferred homophone 575.
- **92L09 g2 is 704.** The first digit begins with a short head followed by a diagonal, unlike the first digit of 401 immediately after it. It contributes *ze* to *mon zèle* under Kvant's key. At **g15 read 373**, with an open rounded final figure, giving the *is* of *jamais*.
- **92L10 g9 tentatively favors 538**. The middle figure looks open with an upper bend, but its outline is faint. Both keys give *qu*, and with the adjacent null and 257 it supports *qu'en*.
- **92L11 g8 and g13 are 449 and 280.** G8's last figure extends below its neighbors, supporting 9. The middle digit of g13 has a compact body with no separate descender, favoring 8. Kvant's *n* and *fi* for these digits are witnessed in glosses, whereas D's 447 and 290 required alphabetical inference. *Sacrifié* now replays with witnessed groups.

### 92L12–16

Crop x=450–3460. Use y=2710–2910 for line 12, 2870–3080 for line 13, 3200–3420 for line 15 and 3370–3590 for line 16.

- **92L12 g8 is 636**, with the scribe's open 3 between the two larger curves. Both keys give *u*, completing *peu*. At **g16–17 read 628 578**. Both final digits have the double loop of 8. The first two groups after the ruling, omitting null 1, now give *très* in both keys. Kvant's next groups give literal `malheuureux` across the line break. The ending **272** at 92L13 g3 has a short sloping middle figure like 7, giving *eux* in Kvant's key.
- **92L13 g9 is 552.** Its first two digits have matching hooks, unlike the rounded open 3 at the start of 352 later on the line. In Kvant's key, `505 552 616` gives *pertes* exactly.
- **92L15 g4 remains uncertain.** The two final figures appear looped, suggesting 588, but that gives literal `jusseici` under Kvant's key. D's 538 gives the expected *jusqu'ici*. At **g12–13 read 132 618**. The middle digit of the first group is open, and the last digit of the second ends without the long tail of 9. Kvant's key reads `289 132 618` as *flatte* with witnessed values. At **g16 read 373**, with an open rounded last digit like the initial 3. This gives *raison* over the line break.
- **92L16 g12 is 243**. The comma-shaped stroke beneath the group belongs to the punctuation. Above it the terminal digit is open, consistent with 3. Kvant's key gives *e* to finish *générosité*.

## Opening of 92R

Use the folio 92 image linked above and crop x=3650–6600. The y-ranges for lines 1–6 are 885–1080, 1055–1260, 1225–1430, 1390–1590, 1560–1760 and 1730–1930.

- **92R01 g6 favors 553?** The dark lower stroke may be the rounded return of an open 3. Both alternatives give *r*. On **92R02**, g7 and g14 continue to be uncertain. The middle figure of g7 looks like a narrow slanted 1, and the middle of g14 like a small round 0. Kvant's readings *vous* and *instamment* require the other candidates 679 and 431 respectively, so the replay keeps those.
- **92R03 g3 favors 578**, with a final double loop. This gives *s* under both keys, the same value as 579. The merged copy's extra possible 1 after 176 has no counterpart in D. The current positional table leaves that insertion and the resulting offset open.
- **92R04 g5 and 92R06 g15 are 373.** Their rightmost figures resemble the scribe's rounded open 3. Both keys give *is*. Kvant's sequences `346 421 373` and `583 557 373` yield *jamais* and *serois*.
- **92R05 g1 is 218**, with a paired final loop, giving *de*. G10 looks like 495?, with a heavier upper loop in the middle, but the French suggests 485 (*oit*) for *vouloit*. **G18–19 are 313 213.** Both endings show a rounded open 3. The first figure in g18 has the same rounded opening as the last. Kvant's key reads `194 552 313 213 647` across the line break as *charger d'une*. The D copy instead repeated 210, whose value is inferred alphabetically.
- **92R06 g7 is 435.** The middle digit has rounded open strokes like 3, and the last has a short upper hook like 5. Kvant's key gives *commission* from `183 435 579 584 475 449`.

### 92R07–11

Use x=3550–6550 and y=1930–2110, 2090–2270, 2260–2450, 2430–2630 and 2600–2800 for lines 7–11.

- **92R07 g19 is 431.** The middle digit has an open rounded return. Both keys give *ment*, producing literal `seeuleement` in Kvant's replay of the last four groups. Earlier on the line, g5 has a faint final figure that favors an open 3, but Kvant's 418 gives *m* in *de m'en*. Keep that position provisional.
- **92R08 g5 and g9 are 213 and 623.** Both terminal figures curl back low and open left like the scribe's 3. In Kvant's key `213 107 665 553 623` gives literal `davert` before the separate 107 613 (*à tems*). This supports editorial *d'avertir* and leaves its ending uncertain.
- **92R09 g1 remains provisional.** The middle figure looks rounded and suggests 285, but Kvant's 235 gives *dro* and fits *droit* with the following 374. At **92R10 g2 read 697**, with the thin middle descender of 9. It gives *y* under Kvant, after 508 (*pour*).
- **92R11 g12–13 are 352 136.** G12's middle digit has the short hook of 5 and g13's middle is an open 3. Kvant's values are *je* and *avec*. The first group leaves the transition uncertain, while the sequence starting at 136 gives literal `avectousnosvoisins` across the next line break if the lightly written **g17 is 667**, with a short straight terminal 7. D's *forces* was based on copying 392 196 at g12–13.
- **92R11 g11–13 `504 352 136` = *partie avec*, probable** (18 Dec 2026, issue #2650). 352 = *je* = *ie* (the table does not separate i and j, as in 126.09C of `tx/g1765-11-15.txt`), giving *elle a lié sa partie avec tous [nos] [voisins]*. Proposed by Avi Schuckman (Avatron02), assisted by GPT-6.3 Astra; digits 352 136 checked by the maintainer on image 92 at full size, 17 Dec 2026. The 504 before *elle* and *nos* stay open. Word counts for 90R–93L wait for the next recount.

### 92R13–17

Use x=3550–6550 and y=2930–3150, 3100–3330, 3270–3500, 3440–3670 and 3610–3840 for lines 13–17.

- **92R13 g3 and g9 are 585 and 564.** The final figure of g3 has the short hooked head of 5. The middle figure of g9 has a tall upper curve like 6 in the following 618. Both keys now give *souhaitant* from `585 636 330 374 127` and *reste* from `564 618`.
- **92R14 g4 is 214**, with a cross-stroke on the last digit. The group gives *da* in C02 and *d* in Kvant. Reading *du fond de mon cœur* still involves supplying the vowel in Kvant's replay.
- **92R15 g17 is 218.** The final figure has a small double loop. Both keys give *de*, followed by 406 (*li*). G11 on this line looks like 167?, with a short final stroke. The similar group opening line 16 is **169**, with an extended last stroke. It gives *ca*. The next digit group on line 16 remains provisional (619? by shape; D's 618 gives the *te* of *délicate*).
- **92R17 g9 and g15 are 578 and 409.** G9 ends in a small looped figure like 8; g15 has a long terminal descender like the 9 of 449 later on the line. Under both keys the readings complete *sans cesse* and *les grands*.

## Closing on 93L

Use the [6728 × 4296 folio 93 image](https://lbiiif.riksarkivet.se/arkis!A0073297_00093/full/max/0/default.jpg). Crop x=750–3470 and y=925–1090 for the second and final line.

- **93L02 g6 is 667.** Its third figure begins with a short head and descends obliquely. Compare the 7 at the start of 742, two groups farther right, and the simpler upright 1 opening 16. Under Kvant's key, `667 272` gives *voeux* directly using two witnessed values. The previous D copy used the alphabetically inferred 661 (*v*) and produced literal `veux`.
- **93L02 g10 is 36.** There are only two figures between the period ending 16 and the period preceding 96. The first has the rounded open form of 3. Both tables treat 36 as a null; 136 has a letter value. The closing groups 742 and 743 are still unassigned in both tables. Their position around the nulls supports treating them as a closing sequence, with no specific expansion established.

Add `--words` to compare affected rows of Kvant's numbered reading. The script checks that the reading's flattened cipher groups agree exactly with all 1,665 groups of archived D before using its word boundaries. The results cover 63 source reading rows, with original status and any revised groups lacking witnessed values. As in the line replay, each code uses the last entry in Kvant's TSV when more than one row gives the same code. The original boundaries sometimes split a newly readable phrase across two rows, as in *ma façon de penser*.

Examples where the revised replay gives the intended reading and all values are witnessed include row 220 (*des*), row 236 (*anciens*), row 544 (*sacrifié*), row 576 (*flatte*), rows 635–636 (*charger d'une*), row 729 (*les*) and row 740 (*vœux*). A blank in `revised_unwitnessed` means every code is witnessed. The plaintext still needs checking, as shown by row 106, where the proposed *Princesse* gives `tepri` under this key. The output retains the original statuses for comparison.

## A second date-position occurrence of 732

The closing line of another letter gives a useful control for the date proposal. On [Riksarkivet image 100](https://lbiiif.riksarkivet.se/arkis!A0073297_00100/full/max/0/default.jpg), crop x=3460–5150, y=2520–2690 of the 6600 × 4296 frame. Immediately after the last text and a run of small groups, it reads `170.732.709`, then resumes small groups before the flourish. The three groups match the existing transcription in [c100R_letter96_end.txt](../c100R_letter96_end.txt). The first gives *ce* and the third is the month code for February in the repository's comparison of dated clears. This places 732 in a standalone day slot in another letter. *Ce 20 février* is a plausible reading. The [contemporary clear of letter 96](../../dudout/system_a/clears/L096_clear_contemporary.txt) finishes with *fausses demarches* and gives no explicit calendar day, so it supplies no direct witness for **20**.

In the [folio 90r image](https://lbiiif.riksarkivet.se/arkis!A0073297_00090/full/max/0/default.jpg), x=3750–4660, y=755–880 shows `732.727.710` at the opening. At x=5860–6430, y=950–1050 the sequence `732.727.70?` is visible, with the last digit meeting a vertical stroke. Both date-like slots share 732 727. The independent use of 732 on folio 100r supports a day-number reading of that group in this setting. It leaves the numerical value, the final figure of the second month group on 90r, and the year provisional. Kvant's TSV lists both a gloss-aligned `732=nt` and the date-series conjecture `732=20`; the replay's last-entry convention alone cannot decide between them.

### Independent chronology for the proposed year

On 91L06–13, the reading has the Diet approaching, Panin expressing doubts, and the already completed *élection du Maréchal de la Diète*. In the archive folder's 1764–65 range, this fits the January 1765 opening of the Diet. Thure Gustaf Rudbeck's printed address is explicitly dated **21 January 1765** and was delivered when he received the marshal's staff. This identifies the likely election discussed in the cipher and supports 1765 over 1764. The cipher passage gives the office without Rudbeck's name. [Rudbeck's contemporary address, National Library of Finland](https://kansalliskirjasto.finna.fi/Record/fikka.5928651) · [Printed Diet proceedings, National Library of Sweden](https://riksdagstryck.kb.se/standsriksdagen.html)

Arnheim's diplomatic chronology reports a sharp disagreement after Rudbeck's election, the Swedish royal couple's withdrawal to Ulriksdal in early March, and the Petersburg court's displeasure. This independently fits the letter's account of Panin's doubts and the Empress's coldness. The dated records concern the same political circumstances. They supply no direct witness for the cipher's exact day or calendar style. [Arnheim, *Beiträge zur Geschichte der Nordischen Frage*, pp. 333–335](https://de.wikisource.org/wiki/Beitr%C3%A4ge_zur_Geschichte_der_Nordischen_Frage_in_der_zweiten_H%C3%A4lfte_des_18._Jahrhunderts#333)

### Exact word matches newly backed by witnessed values

[Fourteen rows](witnessed-reading-gains.tsv) previously marked `supplied` or `alphabetical_only` now reproduce the same French reading using only witnessed values. This is an exact text comparison after dropping accents, punctuation and case and expanding œ to oe. The table comes from the `--words` replay, selecting rows with an empty `revised_unwitnessed` column and comparing `original_word` with `revised_replay`.

The comparison also exposes losses. Among changed rows formerly marked sure whose earlier replay matched the reading under that normalization, row 267 gives *pour* in place of *par*, and row 651 gives only *d* in place of *de*. The latter may simply attach to the following vowel in *d'avertir*, which needs a fresh word division. These are row-level comparisons against D's edition. The overall coverage awaits a review of changed word divisions and of cases where the revised text reads differently.

## Comparison with the maintainers' third reading of 90R (maintainer note, review of PR #1851, 11 Dec 2026)

The maintainers read the 37 differing places of 90R a third time on 10 Dec 2026 (`../../kvant_90R-93L/third_reading_2026-12-10.tsv`, NOTES.md, round 37). Of the 13 places in `90r-third-reading.tsv`, four agree with that reading (90R11 g15 533, 90R12 g5 302, 90R14 g15 649, 90R16 g14 403). Six were left undecided there and are decided here: 90R04 g19 218 (218 or 219), 90R06 g16 283 (282 or 283), 90R12 g18 373 (370 or 373), 90R15 g20 449 (447 or 449), 90R16 g6 431 (401 or 431), 90R16 g10 278 (274 or 278). Three disagree: 90R05 g2 675 (there 615), 90R13 g5 667 (there 661) and 90R17 g10 367 (there 361?). In all three the digit is a short-headed 1 or 7 in this hand, and the value chosen here is the one that gives the expected French (*voir*, *vo* in *voilà*, *intere* in *s'intéresser*). Treat these three as open until a reading made without the keys settles them; the replay applies them, so its 69 changed groups include them. The places on 91L-93L had no third reading before this PR.

### 12 December 2026 · Distinguishing 1 and 7 on 90R

Of the three disagreements highlighted in the review above, **90R17
group 10 favors 367**. Its last digit has a horizontal stroke that
persists as the contrast requirement rises. The tests leave **615/675**
at 90R05 g2 and **661/667** at 90R13 g5 unresolved.

Run from this directory with Pillow and the public [K 259 image 90](https://lbiiif.riksarkivet.se/arkis!A0073297_00090/full/max/0/default.jpg)
at 6600 × 4296.

    python figure_test.py /path/to/90.jpg

[Figure centers](figure_boxes.tsv) use native pixels from the upper
left. Line, group and digit numbers start at one and omit vertical
rules. I marked the centers manually on line strips. For the 74
comparison figures the script requires agreement on the **entire group**
between D and the merged transcription. The three test labels are
masked. The comparison uses no key file or French text. I had already
seen the proposed readings and inspected the crops while developing
the test. This is an exploratory comparison, not a blind transcription.

For each center the program measures how far a fine stroke extends
across the upper part of the figure. On each row from y−24 to y+4 it
counts columns in a 32-pixel strip where the pixel is darker than
both pixels seven rows above and below it. It takes the largest count
on any one row. The minimum difference is a fraction of local contrast
(median minus 71st darkest grey value in the 32 × 60 crop). A broken
or faint head can thus register even when it has gaps. An ordinary
diagonal without a horizontal head tends to score lower.

For each figure, omit all controls on its line. Call 7 above the
midpoint of the two remaining class medians and 1 otherwise.
The first two columns of counts below use the original centers.
The other columns count calls of 7 at the center and with the test
crop displaced three pixels left, right, up and down.

| Fraction | Correct 1 of 41 | Correct 7 of 33 | 05 g2 of 5 | 13 g5 of 5 | 17 g10 of 5 |
| --- | ---: | ---: | ---: | ---: | ---: |
| .05 | 40 | 29 | 5 | 5 | 5 |
| .10 | 39 | 32 | 5 | 4 | 5 |
| .15 | 38 | 28 | 5 | 0 | 5 |
| .20 | 37 | 28 | 2 | 0 | 5 |
| .25 | 38 | 25 | 0 | 0 | 5 |
| .30 | 36 | 25 | 0 | 0 | 5 |

Of the controls, 17 of 33 sevens and none of 41 ones receive 30
calls of 7. The highest count for a one is 21 at 90R05 g10, digit 3.
The disputed figures receive 17, 9 and 30 respectively. These are
repeated tests of the same pixels. The controls are selected agreement
cases and may be easier than the disputed figures. Thin writing and
strokes of neighboring digits can affect the score. Earlier exploratory
checks using uninterrupted dark runs and whole-crop similarity were
sensitive to gaps and crop placement.

In [Kvant's table](../../kvant_90R-93L/r31_2026-12-09/key_490_plus_30_provenance.tsv),
361 gives *in* and 367 gives *intere*. With 17 null, the latter gives
literal *sintereser* for 579 17 367 583 552, supporting the editorial
*s'intéresser* in [row 154](../../kvant_90R-93L/r31_2026-12-09/reading_90R_93L.tsv).
This comparison tests the digit only. It leaves the difference between
Kvant's value and C02's *rets* open. No earlier transcription, key or
word count has been changed.

### 12 December 2026 · What does 367 supply at 90R17?

Run `python check_367.py` here. I checked the four cipher groups below
on the scans. The French comes from the repository transcriptions of
the contemporary decipherments. The script checks the selected passages
and removes the neighboring values in Kvant's r31 table, keeping 367
unknown. Brackets show the letters left over. Coordinates are x,y of
the upper left corner of a 1200 × 136 pixel strip in each full image.

| Cipher and scan | x,y | Groups | Clear witness | Alignment |
|---|---|---|---|---|
| [97L03–04](https://lbiiif.riksarkivet.se/arkis!A0073297_00097/full/max/0/default.jpg) | 2100,862 | 141 367 221 | L096, *nuiroit aux interets du Roi* | aux[interets]du |
| [102L03–04](https://lbiiif.riksarkivet.se/arkis!A0073297_00102/full/max/0/default.jpg) | 2160,752 | 218 397 8 367 218 400 | 102R.17 | de l'[interet] de la |
| [108R04](https://lbiiif.riksarkivet.se/arkis!A0073297_00108/full/max/0/default.jpg) | 5110,1692 | 213 367 581 472 106 | 109R.02–03, *interes= / sant* | d'[interes]sant a |
| [114R13–14](https://lbiiif.riksarkivet.se/arkis!A0073297_00114/full/max/0/default.jpg) | 3500,3382 | 135 690 367 505 553 | 116.22, *aux interets personels* | aux[interets]per… |

The two plurals even spell *aux* differently. At 97L the single
group 141 supplies it all. C02's *rets* would leave *inte* unaccounted
for there. The four passages share *intere*, with varying endings.
These letters contributed to key recovery, so this is an audit of
the alignment. The boundaries depend on neighboring values and on how
the decipherer expanded the spelling.

June gives a more specific local prediction. With 581 = *sa* and
472 = *nt*, stripping *sant* from *interessant* leaves *interes*.
Applying that same stem at 90R17 gives 579 17 367 583 552 =
*s + ∅ + interes + se + r*, exactly *sinteresser* after removing
the apostrophe and accent. This accounts for the second s in the
existing proposal without changing 583. The clear's line break is
a feature of the copy and does not prove a code boundary.

Keep this reading **probable**. The other two occurrences of 367 in
Kvant D, 90R03 before 649 and 92R15 after 184, still resist this
expansion. In particular, *conjoncture* would require an explanation
for the middle of 184 367 169 621 555. A comparison for 90R03 is
101R.01, where 368 649 578 corresponds to *jours* in 102R.01.
The similar sequence alone cannot justify changing 367 to 368.
No global key replacement, new clear for 90R–93L or score change.

### 12 December 2026 · A shared 7/9 error at 92R15?

I propose **369** at 92R15 g10. Both the merged text and D have
367, so the previous comparison of disagreements skipped this group.
On [image 92](https://lbiiif.riksarkivet.se/arkis!A0073297_00092/full/max/0/default.jpg)
inspect x=5180–5460, y=3350–3480. The final figure has a curved head,
a faint return on the left and a long descending stroke below the
base of the 6. Compare the end of 169 at the start of line 16.

The payoff is a reading of *conjoncture* that accounts for the
middle of [row 713](../../kvant_90R-93L/r31_2026-12-09/reading_90R_93L.tsv).
Holding the merged reading of g11 fixed, C02 gives

| 92R15 g9–13 | Literal output |
|---|---|
| 184 367 167 621 555 | conretscture |
| 184 369 167 621 555 | conioncture |

Interpreting the i of *ion* as consonantal j is an editorial step.
C02 learned 369 from training alignments. Compare 364 369 in
[100R.10](../c100R_letter96_end.txt) with *instruction* in the
[L096 clear](../../dudout/system_a/clears/L096_clear_contemporary.txt)
and 175 132 369 with the end of *negociation* in
[125R.01–02](../../tx/g1765-11-15.txt). Kvant's table has *on* for 369.
C02's 167 = *c* was inferred by sense from this very letter.
G11 is short and dark. Both 167 and 168 yield *c* under C02.
D's 169 would yield *ca*. The spelling therefore remains **probable**.

#### Measuring the final figures

Run `python height92.py /path/to/92.jpg` with Pillow using the full
6728 × 4424 image above. The script prints the image comparison before
opening the key. I selected the figures in [figures92.tsv](figures92.tsv)
by hand after seeing the disputed readings. The 56 comparison labels
use agreement on the final digit only. Group numbers follow the merged
text, accounting for D's missing 1 on line 3.

For each 34 × 82 pixel window centered horizontally at x and starting
at y−36, measure the tallest run of rows with at least three dark
pixels, bridging gaps of up to three rows. Darkness is measured from
the 90th toward the 2nd percentile of local brightness. At 30% and
the listed centers, the 31 sevens have median height 43 pixels and
maximum 49. The 25 nines have median 55 and maximum 68. Sixteen
nines exceed the tallest seven. G10 measures **60**, g11 **38**,
and 92R16 g1 **65**.

At five contrast levels from 20% to 60% and horizontal offsets of
−3, 0 and +3 pixels, g10 exceeds the tallest comparison seven in all
15 settings. Some left shifts catch the previous 6 and inflate the
height. I moved the center from x=5260 to 5264 after seeing that
overlap. Strong thresholds break faint strokes, even reversing the
order of the control medians at 60%. A short span cannot settle g11.
These are sensitivity checks on the same scan. The earlier editions,
scores and the unresolved 90R03 reading stand.

### 12 December 2026 · 90R03, ces jours passés

I propose reading the end of the first sentence as *votre lettre du
28 févr. que je viens de recevoir ces jours passés.* The next sentence
opens *En effet, que pourroit-il m'arriver de plus sensible…*
The phrase means he received the letter a few days ago.

In [Kvant D](../../kvant_90R-93L/r31_2026-12-09/transcription_90R_93L_D.tsv)
change g11 from 367 to **368** and g13 from 678 to **578?**. With
the unmodified r31 key the whole line becomes
`jeviensderecevoircesjourspasseseneffet`. This uses D's 555 at g6.
The other edition has 557 there. Both agree on the two groups I question.

| Groups | r31 output |
|---|---|
| 170 578 | ces |
| 368 649 578 | jours |
| 499 578 583 579 17 | passes |
| 257 249 279 608 | eneffet |

This replaces the uncertain *seroit* and the hole in rows 30–31.
The group 678 used for *vous* in row 31 belongs to the proposed
*jours*. The vertical stroke after it falls just before *passés*.
The same triplet 368 649 578 occurs after 721 in [101R.01](../../tx/c1764-03-06.txt)
where the [period clear at 102R.01](../../tx/p1764-03-06.txt)
reads *Deux jours*. For contemporary usage compare
[Ledermüller, Deuxième cinquantaine des Amusemens microscopiques, Nuremberg, 1766, p. 62](https://www.microscopemuseum.eu/books/Martin_Ledermuller_1764_Amusement_microscopique_tant_pour_l_esprit_que_pour_les_yeux_vol_2.pdf#page=64),
“J'ai reçu ces Jours passés une Lettre”. This is a usage parallel only.

#### Image comparison and uncertainty

Inspect x=4820–5420, y=1130–1235 on [image 90](https://lbiiif.riksarkivet.se/arkis!A0073297_00090/full/max/0/default.jpg).
The disputed end of g11 has a loop on the left and a stroke to the
right of the stem like the upper portion of nearby eights. The lower
loop is incomplete. The low head of g13 fits a 5, though the curve
at the bottom makes a 6 plausible. I had already conjectured the
phrase when selecting the comparison figures.

Run here with Pillow and NumPy using the original JPEG.

```sh
python days90.py /path/to/90.jpg
python figure_test.py /path/to/90.jpg --omit-90R03-g11
```

The first script compares the first digits of groups beginning with
5 or 6 and the last digits of three-digit groups ending in 7 or 8
on lines 1–8. It reads [days90.tsv](days90.tsv) and reuses sevens
from figure_boxes.tsv. Only the digit under study has to agree between
the two editions. Each comparison excludes the entire query line.
The score is the mean cosine similarity of the three closest examples
of each digit after resizing to 12 × 19 and measuring ink against the
local background. Outputs give half-width, ink exponent, correct
control counts, central scores and calls at offsets (0,0), (−3,0),
(3,0), (0,−3), (0,3), (7,0). The last offset includes the earlier
x=5005 center for g11. The script also repeats the central test with
1,000 equal-sized draws per setting (seed 90).

- **G11** favors 8 in 36/36 settings and every balanced draw.
  The central comparisons identify 11–12 of 13 sevens and all 23 eights.
  The earlier 1/7 test used this disputed figure as a control. Omitting
  it leaves the three original vote counts unchanged at 17, 9 and 30.
- **G13** favors 5 in 29/36 settings. Central comparisons identify
  25–26 of 30 fives and 21–23 of 25 sixes. At half-width 24 with
  linear ink all balanced draws favor 6. With square-root ink at
  that width 995 of 1,000 favor 5.

The repeated settings reuse the same pixels. Treat *ces jours passés*
as a conjectural restoration, especially the second 578. Neither
edition, key nor published count has been changed.

### 12 December 2026 · The August witness for 732

The round 29 and 31 notes understate the evidence for *vingt*.
Kvant's [r31 table](../../kvant_90R-93L/r31_2026-12-09/key_490_plus_30_provenance.tsv)
already cites 1721 at 112L for the date hypothesis, and [Vander Galien's
attestations](../../cvg_87-89/counts/key_attestations.tsv) cite it for
720. I checked the cipher and clear images and replayed the alignment
without using either r31 value of 732. Run `python date732.py` here.

On [112L13](https://lbiiif.riksarkivet.se/arkis!A0073297_00112/full/max/0/default.jpg)
(x=1240–3300, y=3210–3490), there are small crosses before 740 and
732, and a struck group between 732 and 720. Both transcription passes
agree on the surviving numbers. On [116.09](https://lbiiif.riksarkivet.se/arkis!A0073297_00116/full/max/0/default.jpg)
(x=900–3520, y=2010–2350), the decipherer spells out the year.

| Groups | Period French |
|---|---|
| 218 435 397 401 583 497 607 | de mille sept |
| 740 732 [struck] 720 | cent vingt un |
| 6 265 538 254 | ∅ et qu'Elle |

The ordinary r31 values reproduce both flanks exactly. One number
word per surviving group yields 740 = *cent*, **732 = vingt** and
720 = *un*. This fits 401 720 at 107R09 (*Le premier*, 107L.08),
and the independent day slot 170 732 709 on 100R.11. In November,
[125R.11C and 125R.10G](../../tx/g1765-11-15.txt) give another
check on the tens. Removing the readings of 401 6 and 218 170 436 373
from *le 30 de ce mois* leaves 733 for 30. See [image 125](https://lbiiif.riksarkivet.se/arkis!A0073297_00125/full/max/0/default.jpg)
(x=4600–6520, y=2460–2910). The automatic *ce* + *nt* for 740 732
accounts only for *cent*, leaving *vingt* unexplained.

Both copies of 90R have 732 727 twice. Interpolating 727 = 8 between
726 = 7 (101R.02) and 729 = 10 (105R02) gives **28** in both places.
This depends on consecutive units, additive composition and the same
use of 732 with and without the cross. I leave the function of the
cross open.

The month evidence is mixed. February at 709 and June at 713 suggest
710 for March. But [105R03](https://lbiiif.riksarkivet.se/arkis!A0073297_00105/full/max/0/default.jpg)
(x=3400–5320, y=957–1147) reads 213 711 218 710, while
[106R.02](https://lbiiif.riksarkivet.se/arkis!A0073297_00106/full/max/0/default.jpg)
(x=3550–5550, y=785–1023) strikes *d'Avril* and gives *de May*.
The next date has 731 against an inked-over 22. Keep these conflicts
visible. The day has stronger support than the full date. The second
month group on 90R02 remains 703 or 709, and these numbers do not
establish the year of 90R.

### 12 December 2026 · Where the two additions on 91L belong

The small writing on [K 259 image 91](https://lbiiif.riksarkivet.se/arkis!A0073297_00091/full/max/0/default.jpg)
has a brace beneath it in each case. Its point leads down into the
line below. Run `python insertions91.py` here to compare the positions
with [D](../../kvant_90R-93L/r31_2026-12-09/transcription_90R_93L_D.tsv)
and the [r31 word assignments](../../kvant_90R-93L/r31_2026-12-09/reading_90R_93L.tsv).
Coordinates below refer to full-size images.

| Addition in D | Point of brace | Groups | r31 output |
|---|---|---|---|
| R02b_INS | 91L03 after g19, between 107 and 415 | 474 449 409 | on les |
| R12b_INS | 91L13 after g17, between 262 and 17 | 264 620 660 170 540 351 | et tout ce que je |

**First addition, x=2650–3340, y=930–1260.** The middle group looks
like 449, with a pale second 4 matching the first. The merged 91L03G
has 459. In row 175 the addition interrupts *laquelle*. Joining
399 545 at the end of line 2 to 401 at the start of line 3 gives
*laquelle* exactly. The addition instead falls at the end of line 3.
A fine stroke runs through 415. I tentatively read this as a
replacement of *l'on* by *on les*. Keeping both gives *on les l'on
crut*. Replacing 415 gives *on les crut*, with Kvant's conjectural
206 = *cru*. The preceding 26 107 still gives *la* and is unresolved.

D then gives *ou fit semblant* twice, the second time ending in
*semblanou*. Keep both runs in a diplomatic transcription. Reading
the second as an accidental repetition gives the tentative sentence
*On les crut ou fit semblant de les croire* (“They believed those
assurances or pretended to believe them”). The first run relies on
D's 472 at g10, disputed in the earlier image comparison.

**Second addition, x=2440–3300, y=2715–2960.** A struck group after
351 is excluded in both copies. Row 255 attaches the six surviving
groups to *de* between *Maréchal* and *la Diète*. Row 266 supplies
*tout ce que je* later without those groups. Moving them once to the
brace and taking 17 as in the earlier image check gives
`ideesettoutcequejedi` across 344 218 262 / 264 620 660 170 540 351 /
17 219. This accounts for *idées, et tout ce que je di-*.
D's 117 would add *ai*. The rest of *disois* still needs editorial help.

### A check on combattre in the next line

[Vander Galien's entry for 145](../../cvg_87-89/counts/key_attestations.tsv)
proposes *combattre*. To test it without using the sense of 91L14,
remove r31 readings of the trailing groups in three other words.
The script checks the cipher and clear text files. I checked the
following cipher windows on the scans.

| Cipher and window | Groups | Clear | Residual |
|---|---|---|---|
| [112L08](https://lbiiif.riksarkivet.se/arkis!A0073297_00112/full/max/0/default.jpg) x=1400–2920 y=2360–2520 | 182 430 170 | 116.05 | [com]mence |
| [115.07](https://lbiiif.riksarkivet.se/arkis!A0073297_00115/full/max/0/default.jpg) x=2020–3540 y=2170–2330 | 182 431 | 117.04 | [com]ment |
| [88R11](https://lbiiif.riksarkivet.se/arkis!A0073297_00088/full/max/0/default.jpg) x=4680–6200 y=2770–2930 | 145 448 218 609 | [86R.18](https://lbiiif.riksarkivet.se/arkis!A0073297_00086/full/max/0/default.jpg) | [ba]ndet |

With these local values the merged 182 145 609 628 gives *com-ba-t-tre*
exactly. D's 142 145 607 628 leaves *[142]battre*. On image 91
(x=390–1910, y=2940–3125) the middle figure of g5 is ambiguous
between 4 and 8. My earlier visual preference was 142?. The verbal
fit favors 182. These residuals depend on syllable boundaries, and
the Swedish example assumes the shared code. Kvant gives 145 = *au*,
and the middle digit of 107R13 g14 is obscured by
ink. I leave *pour les combattre* probable and retain both transcriptions.
No key or score change.

### 12 December 2026 · 91R16–17, que le ministère se règle

I propose *ministère* for the gap in [rows 445–446](../../kvant_90R-93L/r31_2026-12-09/reading_90R_93L.tsv)
where the edition suggests *public*. Both earlier passes and the
merged transcription have 439 at 91R16 g17. I agree with them.
On [image 91](https://lbiiif.riksarkivet.se/arkis!A0073297_00091/full/max/0/default.jpg)
(x=5460–6185, y=3423–3507), the middle figure opens to the left
like the 3 ending 583 beside it. The last has a curved head and a
long descending stroke like the 9 of 396 earlier on the line.
The words *ministère* and *public* give different accounts of whose
conduct depends on the Empress's reception of the writer.

Run `python ministry91.py` here. It checks the group sequence across
the line break and derives the local value from June before applying
it to the merged numbers.

| Reading of 540 402 … 583 555 302 402 | Literal output |
|---|---|
| D, 407 under r31 | queleloseregle |
| Merged, 439 under r31 | quelenisteseregle |
| Merged, 439 from June | queleministereseregle |

The [27 November evidence for 105L05](../letter104/clear_values_2711.tsv)
already proposes 439 = *ministère* elsewhere in this system. I checked
the following windows on the scans. Coordinates are x range / y range.

- [108R.03](https://lbiiif.riksarkivet.se/arkis!A0073297_00108/full/max/0/default.jpg)
  3400–4840 / 1465–1635 reads 221 439 | 586 552. In
  [109R.01–02](https://lbiiif.riksarkivet.se/arkis!A0073297_00109/full/max/0/default.jpg)
  the phrase runs across the line as *du Mi= / nistere sur*. Removing
  221 = *du* and 586 552 = *sur* leaves the whole word for 439.
- [101R.13](https://lbiiif.riksarkivet.se/arkis!A0073297_00101/full/max/0/default.jpg)
  4960–6400 / 2965–3135 has 401 439 217 for
  [102R.12](https://lbiiif.riksarkivet.se/arkis!A0073297_00102/full/max/0/default.jpg)
  *le Ministere Danois*. In the same March letter,
  [105L05](https://lbiiif.riksarkivet.se/arkis!A0073297_00105/full/max/0/default.jpg)
  2380–3330 / 1225–1410 has 439 213 7 350 215 for
  [103R.06](https://lbiiif.riksarkivet.se/arkis!A0073297_00103/full/max/0/default.jpg)
  *Ministere d'ici dans*. The preceding article looks like *la* in
  the copy, while 401 gives *le*. These are two passages in one letter.
- [96 L10](https://lbiiif.riksarkivet.se/arkis!A0073297_00096/full/max/0/default.jpg)
  170–1610 / 2405–2575 remains a counterexample. The transcription
  gives 213 439 242 555 553 452 for *d'operer ne*, requiring C02's
  *op*. The middle figure of g3 is heavily inked. Reading 489 here
  would give *op* under r31, but I cannot establish the 8 visually.

Keep *ministère* probable. The replay changes only the local expansion
at 91R16. It preserves the sources, keys and counts.
