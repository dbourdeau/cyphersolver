# Notes: words written as abjad numbers. Wellcome MS Arabic 449, f. 1a (`qusuny1700`, Catalogue No. 2892), and BnF Arabe 2728, 2718 and 2702

Finished (maintainer review, 8 Dec 2026, round 24): read in part, 20 of 25 cipher words (0.80), read after matching with key from external sources (the standard abjad). The blot and the faint signs are illegible; نت, رزيقم and كوزوت are decoded letters whose words stay unidentified after the Decknamen and lexicon search of PR #1513 (open-codes). Written up as `docs/qusuny1700.html`.

Contributed by impossiblebearclaw (PR #1495, 8 Dec 2026): transcription, decode, translation and validation.

**Extended 24 Dec 2026** with three Paris manuscripts in the same key (decision of the repository owner: one key, one entry). Two parts, counted apart:
1. Wellcome MS Arabic 449, f. 1a: solution and transcription by impossiblebearclaw. 20 of 25 cipher words. Unchanged (`translation.md` still glosses the unidentified *rziqm* as "alchemical amalgam" and runs the blot together with *kuzut*; the page and `reading.md` give both as unread). `SHA256SUMS.txt` lists the current files of this part (NOTES, profile and replay refreshed 24 Dec 2026).
2. BnF Arabe 2728, 2718 and 2702: read here with the known key. 152 of 193 cipher words. Section "Paris volumes" below; files in `paris/`.
Together 172 of 218 cipher words (0.789).

State of BnF Arabe 2728: read since 29 December 2026 (73 of 76 cipher words, 96.1%). No reader of Arabic has checked it. The folder stays read in part.

## Manuscript & Provenance
- **Repository:** London, Wellcome Collection, `MS Arabic 449` (`WMS Arabic 449`), f. 1a (IIIF manifest `b20297191`, image `0002`, left-hand page).
- **Treatise:** Badr al-Din al-Qusuni (fl. 16th c.), *Kitab al-Durrah al-muntakhabah fi ma sahha min al-adwiyah al-mujarrabah* (17th-century manuscript; Haddad/Biesterfeldt no. 84).
- **Full-Codex Sweep:** All `63` canvases (`0001` to `0063`) were inspected. No alphabet key table (*miftah*) and no sibling encrypted folios exist elsewhere in the volume; marginalia on `f. 48b` (`0050`) are a standard 4x4 numerical magic square (*wafq*) for smallpox.

## Cipher System (Unified Zero-Parameter Eastern *Abjad*)
Both the upper 10-line alchemical block (`U_L01` to `U_L10`, `97/98` tokens) and the lower embedded plaster ingredients (`L_ING1` `4/7`, `L_ING2` `6/6`) use standard **Eastern *Abjad* (*hisab al-jummal*)** with zero free parameters:
1. **Units (`1` to `9`):** Bare Eastern Arabic-Indic digits (`1=alif` through `9=ta'`), with a crossed oval (`theta`) as an allograph for `ha (5)`.
2. **Tens (`10` to `90`) and Hundreds (`100` to `900`):** Written in three equivalent allographic forms:
   - LTR decimal zeros (`0`) to the right of the digit inside the RTL line (`09 = 90 = sad`, `001 = 100 = qaf`),
   - One or two supralinear dots above the digit (`1 dot = x10`, `2 dots = x100`: `4. = 40 = mim`, `2.. = 200 = ra`, `4.. = 400 = ta`), OR
   - One or two ligatured bottom loops (`_o = x10`, `_oo = x100`: `9_o = 90 = sad`, `3_o = 30 = lam`, `theta_o = 50 = nun`, `1_o = 10 = ya`, `4_o = 40 = mim`, `2_oo = 200 = ra`).

## Decipherment & Validation
- **Upper Block (`97/98` tokens):** An alchemical silver-mercury amalgamation recipe (`صيفت [?رزيقم] وهو ان تاخذ [?] [?كوزوت] درم ونشادر درهم وسليماني درهم وقمر درهم وحد عبد درهم وتلقم العبد بالقمر وتسحقهم جميعا`).
- **Lower Embedded Ingredients (`10/13` tokens):** Inside the clear urinary-retention plaster recipe (`صيفت لزقه الي حبس البول`), `L_ING2` decodes deterministically (`6/6`) to **`حصلبان`** (*hasalban*, rosemary, 3 dirhams); `L_ING1` decodes (`4/7`) to `?مر?ي?ه` (10 dirhams).
- **Statistical Proof (`M_total = 36` historical/loop hypotheses tested):** Against `9,999` random symbol-permutation controls on all `107` decoded tokens, `0/9,999` beat the real reading on `ar-mamluk` order-4 LM (`-3.141` vs `-4.795`, `z = 4.17`, `p_bonf = 0.0036`) and `0/9,999` beat it on external Arabic lexicon coverage (`0.850` vs `0.398`, `z = 4.78`, `p_bonf = 0.0036`). Standalone `docs/_validate.py` (`# model: ar-mamluk`, order 4) returns `underdetermined` for a free 33-parameter annealer (`--control` also returns `underdetermined`).

## Paris volumes (24 Dec 2026)

**Images BnF / Gallica. All copying and reading by a model (Claude); no reader of Arabic has checked it. No blind copy was made.**

### The key
- Arabic digits for the abjad values: no dot = units, one dot = tens, two dots = hundreds, three = 1000 (`paris/key_dots.tsv`).
- **BnF Arabe 2595**, view 51 (copied 1041 H / 1632), states the rule in words, in the tenth treatise of the Book of Sharasim, on ways of hiding writing. It gives the memory words ayqagh, bakar, jalash, damat, hanath, wasakh, za'adh, hafad, tasaz. No text in the key there; source only.
- **BnF Arabe 2702**, view 92 left, prints the same nine words with 1111, 222, 333 ... 999 under them and calls it "the Indian pen". No dots, so a digit alone stands for three or four letters.
- Print check in full: `paris/print_check.md`. In print since 1806: Hammer, *Ancient Alphabets*, Arabic pp. 6 (groups, no dots) and 7 (dots), the *Shawq al-mustaham* ascribed to Ibn Wahshiyya. Again in Mrayati, Meer Alam and at-Tayyan, *'Ilm al-ta'miya*, vol. 2, pp. 174-175. Page images of both seen.
- What 2595 says: people have hidden writing with other scripts; some took the nine Indian figures and wrote the letters of abjad with them; one dot over a figure for the tens, two for the hundreds, three on the first for ghayn; then the memory words. The nine figures stand at the foot of the right-hand page, the memory words on the left.
- So the method is read with known key. Nothing about the system is new.

### The books
| | date | what is coded | words | read |
|---|---|---|---|---|
| Arabe 2728 (btv1b110019013) | 17th c. (BnF) | 71 entries on views 69-156: chapter titles, some words inside recipes | 76 | 72 |
| Arabe 2718 (btv1b108844041) | 1052 H / 1642-43 | prayers on views 93, 94, 202 | 94 | 65 |
| Arabe 2702 (btv1b10884385d) | 16th c. (Vajda) | 14 chapter titles (11 read) and three passages (views 23-132) | 23 | 14 |

- Counted by `paris/count_words.py`. Strict: a word with any digit wrong, missing or extra, or with a dot count that gives another letter, is a hole, also where the verse is known. A missing dot is not a fault. For 2718 the marks are made by `paris/words_2718.py` (list: `words_2718.tsv`): 18 words with a digit fault, 8 with only a wrong dot, one of uncertain wording, two unread stretches.
- 2702: the amicable numbers on view 73 left (284 over r-f-d, 220 over r-k), to be written on two almonds, are given both in letters and digits and are not counted.
- 2702 view 60: the unread title 2 2 6 4 2 2 carries dots placed as on letters, not as in the key: 2 and 2 with one dot below (as b), 6 with two above (as t), 4 with one above (as gh), 2 with two below (as y), 2 with none (as r). By the dots alone it would be "chapter of draining" (bab taghwir), which stands in clear on view 108; but 6, 4 and the third 2 do not have the values of t, gh and y. Not counted as read.
- 2718: a love table on view 202 (Quran 2:165, digits and letters mixed) was read by eye only and is not counted.
- Vajda's typed notice (btv1b84701114 view 766) says 2728 seems to be in the hand of 2718. All three carry Vansleb's stamp.

### What supports the readings
- 2728 view 123: the coded title is maftul, "twisted"; the next line says in clear "make it maftul", then light it in a lamp.
- 2728 view 70: "Sura of" + coded "the Elephant"; words of that sura stand in the diagram below. View 109: "on Saturday, in the hour of" + coded "Saturn".
- 2728 view 155: coded "abjad", followed in clear by "as far as qarshat, separate letters".
- 2702 view 47: "5" + coded "dirhams"; then "write on the first, second, third, 4, fifth". View 53: coded "undoing"; the next titles say in clear "another undoing".
- 2728 view 155: h-s-a-l-b-a-n beside dry storax can be rosemary or frankincense (hasa luban); the London note takes the same word as rosemary.
- 2718: three passages are Quran verses (8:17, 112:3-4, 2:243).

### Controls (none is a blind test: words were copied with the key known)
- 2728 (`paris/control_2728.py`): 42 different words of three or more digits; 29 are in an Arabic word list of 89,922 forms. 5,000 shuffled digit keys: 3.8 on average, 17 at best. Dots shifted by one: 3. (Earlier working figure 20 of 28 was wrong: a filter dropped words.)
- 2718 (`paris/check_2718.py`): 340 of 359 signs have the digit of the reading; the same letters shuffled 168 at best, other Arabic of the same length 145 at best (300 each). The 12 unread signs of view 93 are left out of the 359, as is the unread group 5 1 1 5 (view 151) from the 2728 test.
- 2702 (`paris/check_2702.py`): 12 title strings against 111 title words: 11 covered, 62 of 67 digits. 4,000 shuffled keys: 19 digits and 3 titles at best. The unread strings of views 36, 60 and 129 were not in the test; the unread title of view 73 was, and is the one failure. The word list was made after the reading.

### Not text
- 2718, digit rows inside charms (views 122-141) and the string on view 52: tested for hidden Arabic with two Quran passages of the same book as positive controls (`paris/rows_2718_test.log`). The controls score 4.3 and 3.9 standard deviations above their shuffled versions and match the Quran. Two rows (views 122b, 11 digits, and 126, 35 digits) also beat all 20 of their shuffled versions (2.8 and 2.7), but give no sentence and match no Quran verse better than shuffled digits do; view 129 (21 digits) beats 19 of 20; the others are nearer chance. Probably charm writing, not proved.
- 2728: 1 3 5 7 9 on view 70 is called "letters in Indian" and is not a word. 212 and 252 stand for "so-and-so" (212 also for "chapter" and "door").

### Print check
- BnF online records and Vajda's notices for the three volumes: no mention of coded words. Web searches in English, French and Arabic: no study found. Coulon's thesis (2013): the French part does not cite the three shelfmarks; the text layer of the Arabic part is garbled and was not searched.
- DECODE: the project's list of 30 Oct 2026 (10,106 records) has no record with Arabic text and none with these shelfmarks or ark numbers.
- Not seen: Coulon's 2021 chapter on the Book of Sharasim (it concerns 2595, 2634 and 2635); Blochet 1913, pp. 126-127 (on ff. 114-149 of 2718, not the digit prayers).

### Related examples, not part of this entry
List with states in `paris/related.md`. Same letter values, found in the BnF sweep of 23-24 Dec 2026 (`research/sweep_2026-12-23_bnf_arabe_deep/`, not yet in the repository):
- Arabe 2625 (1783-85): "solar" twice and "fixing the slave", recipe titles. Arabe 2634/2635: coded words in the Book of Sharasim, under study by Coulon.
- Arabe 2609, 2765, 2608, 2714, 7096, 911, 5909: notes, ingredients, charms, a name. Arabe 6245 and others: Rizwan Ali's signature, 1903-14.
- Arabe 3126: colophon in dotted digits. **Solved on the page by a reader in 1171 H (1757-58).** Not a new solution.
- Arabe 2596 uses loops, like Penn LJS 441 (`ljs441`); if written up it would go there (its notes do not mention it yet).

## Second copy of the London block (26 Dec 2026, issue #4192)
Brice Dudout had the ten-line block copied again by an AI agent that had not seen this folder: 91 of 99 aligned places agree. The PR review compared the seven disputed places with the same Wellcome image (same SHA-256). No person looked at it.
- **Changed here.** `U_L03`, last sign: `6.` (s), not `6` (w); a dot stands at its right arm. `U_L05` begins with the `4`; the alif in front of it is not on the leaf. So the block has 97 tokens (96 with a value) and the page 110 (106 with a value). The word in lines 3-4 is k-s-z-w-t as copied, not k-w-z-w-t.
- **Open.** `U_L04`, first sign: a small tick, a 7 or a dot. With a dot, lines 3-4 give `كس` and `ست درم`, "six dirhams". `U_L08`: there are three marks before the 1, the middle one pale. With three dots the word is `وتلغم`, not `وتلقم`; the sense is the same. `U_L07`: one sign 8, or 7 and 8 joined. `U_L02`: the dot under the 7 may belong to the small 6 below it. `U_L03`: the small 6 has one certain dot, not two; `تاخذ` stands on the word.
- The count stays 20 of 25 words. The statistical tests of 8 December, `validation.tsv` and the search for `كوزوت` used the earlier copy.

## Remaining gaps
- `U_L03` pos 10 (`1` smudged ink blot `?`) and `L_ING1` glyphs `g1, g4, g6` (`3` low-contrast looped top strokes in `?مر?ي?ه`) (`blocker: illegible`): `4` of `110` full-page tokens cannot be read reliably from the native `6640 x 4586 px` scan.
- `U_L01` (`نت`), `U_L02` (`رزيقم`), and `U_L03` to `U_L04` (`كوزوت`) - blocker: open-codes; the key is certain, but some signs of lines 2 to 4 are not (issue #4192), and the words are not identified (cover name, dialect spelling or a sign misread are all open; a post-#1505 25x check ruled out plain LTR `450` and confirmed `5. 4..` = `نت`, plausible scribal siglum such as *nuqilat* `نقلت`, and OpenITI/Arabic/Persian/Ottoman lexical checks returned `0` confirmed matches, keeping all three open at `20/25 = 0.80`). Left: a specialist reader of Arabic alchemical cover names and the printed lexica not online; the online lexica, OpenITI and the sign check are done. Reclassed from no-key-material in the round-23 review; closed as open-codes in the round-24 review.
- Arabe 2728: two groups 5 1 1 5 (view 151; they stand where names are expected, "N ... from N"), and the word for "egg" (view 69) - blocker: open-codes; one place each, one digit too many in "egg"
- Arabe 2718: twelve signs around a blot (view 93 right, `4. 5 6 4 1 1. 2. ? 6 3.. 1 2`) - blocker: illegible; the first seven are perhaps "with your favours" (bi-na'maik) with two digits wrong, the blot and the four after it give no word
- Arabe 2702: coded titles of views 60, 73 right and 129, and a phrase on view 36 - blocker: open-codes; no dots (view 60: dots that do not follow the key), one occurrence each. View 73 (3 3 1 4 3) would spell "for lice" or "for killing", but the charm below is for protection and for freeing a "bound" man; nothing in the text supports either

- Not searched in the lexica: `كسزوت`, `كس` before 'six dirhams', and `وتلغم` - blocker: open-codes; for a reader of Arabic alchemical texts

## Escalation
- [x] siblings: swept all `63` canvases of Wellcome IIIF `b20297191` (`13` native full-res scans + `50` contact-sheet openings); zero sibling cipher folios and zero *miftah* found. Paris volumes: all three books paged through; Arabe 2595, 2625, 2634, 2635 and the other digit volumes of the sweep compared.
- [x] clear-pages: inspected all clear text on `f. 1a` (treatise title, botanical gloss, two clear recipes) and same-hand marginalia on `ff. 2b, 21b, 22a, 48b`; none is a decipherment. Paris volumes: the same titles and words in clear in the same books used as support (listed above); no decipherment on the pages.
- [x] known-keys: pre-registered and tested `M_total = 36` historical Arabic *abjad*, *aiqab*, *aqlam*, and loop-numeral systems; standard Eastern *Abjad* broke both blocks with zero free parameters. Paris volumes: the key of 2702 view 92 and 2595 view 51 applied unchanged.
- [x] print: checked Fihrist TEI (`WMS_Arabic_449.xml`, `WMS_Arabic_450.xml`), Wellcome API (`bdd7p9r7`), Wikimedia `L0033664`, DECODE, Cryptiana, and Serikoff (Brill 2005): print not opened (not open access); the contributor's citation of its Appendix 3 no. 50 is not in the Fihrist record and was not checked. No published decipherment found. Paris volumes: see "Print check" above.
- [x] key-rebuild: n/a (standard Eastern *Abjad* has zero free parameters; all `33` active allographs are fixed deterministically). Paris volumes: n/a, the key is complete.
- [x] retry: re-inspected all upper blemishes and all `13` lower looped glyphs on 10x and 20x native crops, recovering interlinear `6..^ = خ` on `U_L03`, eliminating the phantom `7` on `U_L07` (`وحد`), and decoding `L_ING2 = حصلبان` (`6/6`) and `L_ING1` (`4/7`); post-#1505 25x check of `U_L01` (`U_L01_450_vs_nt_25x.jpg`) ruled out plain LTR `450`, and OpenITI / *Decknamen* / loanword sweep returned `0` confirmed hits for `رزيقم`, `كوزوت`, and all 28 `[*]كوزوت` prefixes. Paris volumes: the open titles of 2702 and groups of 2728 tried again with every letter each digit allows against the word list (`paris/retry_open.py`, `.log`): nothing the text supports; the rows of 2718 and the string of view 52 tested.

## Transcription doubts
- `U_L01` (`5. 4..`): two supralinear ticks above-left of `4` and one elevated upper-right shoulder dot on `5` (matching `U_L06` `5. = ن` and `U_L02` `4.. = ت`, unlike baseline `0` in lower `١٠`); read: `نت` (plain LTR `450` ruled out); checked: image, decode, transcription (`U_L01_450_vs_nt_25x.jpg`).
- `U_L03` pos 8 (`6..^`): tiny interlinear superscript `6` above `1`; read: `خ` (`تاخذ`); checked: image, decode, transcription (`U_L03_taakhudh_10x.jpg`).
- `U_L03` pos 10 (`?`): heavy ink blot; read: `?` (unread); checked: image, decode, transcription (10x/20x crops and dual-pass `Pass A` vs `Pass B`).
- `U_L03` pos 11 (`2.`): `1` ink dot above `2` (mark to the left is a paper pinhole); read: `ك`; checked: image, decode, transcription (`U_L03_pos10_12_20x.jpg`).
- `U_L04` pos 4 to 9 (`4 002 04`): solid baseline dot `0` before `4`; read: `درم` (vernacular `درهم`); checked: image, decode, transcription (`U_L04_dirham_10x.jpg`).
- `U_L04` end / `U_L05` start (`1` | `1`): the alif of نشادر is written at the end of line 4 and again at the start of line 5 (decode نشا|ادر); read: نشادر, the repetition at the line break not counted as a word or a hole; checked: image (round-24 region crop: line 4 ends ٥. ٣.. ١, ن ش ا, with the alif clear, but the alif opening line 5 is not clear enough on the crop to confirm, so the mark stays), decode, transcription (both passes give the two alifs)
- `U_L07` pos 6 (`8`): single N-shaped `8` matching `L_ING2` pos 1; read: `ح` (`وحد`); checked: image, decode, transcription (`U_L07_vs_L_ING2_ha_20x.jpg`).
- `L_ING1` glyphs `g1, g4, g6` (`?`): low-contrast/faint top strokes above bottom loops; read: `?` (unread); checked: image, decode, transcription (`L_ING1_7glyphs_20x.jpg`).
- Arabe 2728 view 69 (`2 1 1. 8.. 5`); read: "egg", one digit too many; checked: image, decode; the same words stand in clear on views 102-103. Counted as a hole.
- Arabe 2728 view 150 (`8. 2.. 5.`); read: "oven"; checked: image, decode; two dots under the 2 on the enlarged native scan, set at a slant, the lower one beside the foot of the digit. A second reader (AI agent, 29 Dec 2026) who saw the row without key or word also counted two ("sure"). Counted as read since then: 73 of 76. A mark high above the 2 belongs to the line above or is stray (undecided); it does not change the count below. Work by Brice Dudout with Claude agents.
- Arabe 2718 (19 of 359 signs) - read: the known formula or verse; checked: image, decode, the Quran text where it is a verse; the digit written differs, is missing or is extra. `paris/words_2718.tsv` lists the faults; the 18 words, and 8 more with a wrong dot, are marked in the reading.
- Arabe 2718 view 93 left, "anything" (shay) - read: likely; checked: image, decode; all digits fit, the wording is not certain. Counted as a hole.
- Arabe 2702 view 23, third 3 of line 6 and of line 9 - read: jim, for "intercourse"; checked: image, decode; the digit carries the dot of jim.
- Arabe 2702 view 129, second sign - read: ? (unread); checked: image, decode; unclear on the image, and no value of it makes a word with its neighbours.

## Maintainer review (8 Dec 2026, round 23)
- Checked f. 1a on the Wellcome IIIF image: the upper block is a column of Eastern Arabic-Indic numerals in which tens and hundreds carry one or two zeros (Arabic zero is a dot), so the dots are the zeros of the abjad value; the decode reads as an Arabic recipe (درهم repeated, وتلقم العبد بالقمر وتسحقهم جميعا). The second lower run حصلبان is the attested ḥaṣā lubān (rosemary).
- Method: the standard abjad table is a public key not tied to this page and was applied unchanged, so the method is *read after matching with key from external sources*, not key recovered from ciphertext-only; the `key recovered` contribution was dropped. The 33-parameter `_validate.py` run is moot for a fixed table (no parameter was fitted).
- Extent: the read bar counts words, 20 of 25 cipher words (0.80, read in part); the token figure (107 of 111, 0.964) is a sign count and does not decide the class.
- Not finished: the blot and the three faint signs in the first lower run are blocked (illegible), but نت, رزيقم and كوزوت are decoded letters whose words are unidentified; that is workable, so the target stays in progress. If a specialist or lexicon search finds no identification, they can be closed as unidentified words and the target written up as read in part.
- Prior art: Serikoff's printed catalogue (Brill 2005) is still not opened; the Fihrist/WAMCP record says only "recipes and a cryptogram".

## Post-#1505 Philological & Paleographic Follow-Up (Stage 09)
- **25x check of `U_L01` (`5. 4..` = `نت` vs `450`):** Side-by-side 25x inspection (`U_L01_450_vs_nt_25x.jpg`) rules out plain LTR `450`. `U_L01` shows two supralinear ticks above-left of `٤` (matching `4.. = ت` on `U_L02`) and one elevated dot at the upper-right shoulder of `٥` (matching `5. = ن` on `U_L06 pos 1`), unlike the baseline zero `٠` in the clear lower numeral `١٠`. Chronologically, `WMS Arabic 449` and `450` are post-1986 Wellcome shelfmarks (the Fihrist record dates `WMS Arabic 449` to the 17th c.; the contributor's Serikoff Appendix 3 no. 50 citation is not checked). `5. 4..` = `نت` is a plausible two-letter scribal siglum such as *nuqilat* (`نقلت`) and stays open.
- **Flyleaf context:** Directly below `U_L10`, the same hand wrote a clear 4-line *tinat al-hikmah* luting-clay recipe (`صيفت طينه وهو تبال حديد... وشعر وتراب... يعجنون بزلال البيض`), confirming the practical alchemical context of the upper recipe. At top right, a separate marginal gloss records a French botanical name for valerian (`حشيشة الهر اسمها بالفرنساوي بلورينه`).
- ***Decknamen* & loanword sweep:** Tested `رزيقم` and `كوزوت` plus all 28 `[*]كوزوت` single-letter prefixes across OpenITI Mamluk/classical texts (~4.6 MB) and Arabic/Persian/Ottoman lexical checks (Siggel, Dozy, Kas, Steingass, Redhouse / Ottoman *goz otu*) with `0` confirmed matches, keeping all three words open (`20/25 = 0.80`).

## Maintainer review (8 Dec 2026, PR #1513, round 24)
- **U_L01 checked on the image.** A region crop of the Wellcome IIIF scan shows the two dots above-left of ٤ and the dot at the upper right of ٥, so the line is the cipher pair 5. 4.. = نت and not a plainly written ٤٥٠. Whether نت stands for the abjad number 450 (a coincidence with the modern shelfmark WMS Arabic 450, which cannot be in the ink) or abbreviates a word stays open.
- **Serikoff.** The Fihrist TEI record gives the 17th-century date and Haddad/Biesterfeldt no. 84 but no Serikoff entry; the "Appendix 3 no. 50" citation is the contributor's and the print was not seen. The prior-art question rests on the Fihrist/WAMCP description ("recipes and a cryptogram").
- **Lexical sweep.** OpenITI and the lexica were searched by the contributor and not re-run here; nothing was found for رزيقم, كوزوت or [*]كوزوت. No solution step had been recorded for this work; added.
- **Outcome:** with the round-23 next steps done (Decknamen and lexica, line 1, Serikoff as far as available), the three words are closed as unidentified (open-codes), the blot and the faint signs stay illegible, and the target is finished as read in part: 20 of 25 cipher words (0.80), read after matching with key from external sources. Written up as `docs/qusuny1700.html`; the claims review of the new page is owed.
