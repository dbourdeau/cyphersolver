# A Venetian secretary to the Venetian ambassador in England, 1625, in a three-figure syllabic code (TNA SP 106/10 ff. 193-195, DECODE R722; worksheets R656, R661, R662, R663, R667, R684, R701 p. 3, R702 p. 1, R703, R720)

Status: attempted, not solved — the code is not broken; 426 groups (112 numbers, 139 types with their marks) transcribed, the endorsement and the
clear passages read, four values fixed from clear-text junctions; annealing does not converge.

**Split on 14 Oct 2026** from `sp106box10` under the one-key rule (George Lasry, 14 Oct 2026). Until then the whole
SP 106/10 codebreaker's file was one entry; this letter and the worksheets on it are in a second three-figure code,
built like the "Venetian Cifer" of R664/R660 but with a different table. The other ciphers of the file have their own
entries and pages (a different cipher in each): [`sp106box10`](../sp106box10/NOTES.md) (system B, the "Venetian Cifer"),
[`sp106r725`](../sp106r725/NOTES.md) (system A, key R725), [`sp106r704`](../sp106r704/NOTES.md) (system C) and
[`sp106r931`](../sp106r931/NOTES.md) (1645, not part of the file). The work below was done in the sp106box10 sessions
of 21 Sept 2026 (catalogue items 66 and 58) and is carried over from its NOTES; `r722_groups.txt`,
`r722_transcription.txt` and `solve722.py` moved here from `sp106box10/cat58/` on 14 Oct 2026. Images: main checkout
`targets/sp106box10/img/` and `r722/` (git-ignored; shared, not moved), R656 and R662 in `sp106c58/decode/`.

Catalogue item 66 (R703), removed as "explained" on 21 Sept 2026, is restored for this entry, narrowed to the letter's
code (attempted, open).

## R722, the intercept

R722 (TNA_SP106/10_UND_(0193-0195), 3 pp.) has 48 numbered lines (DECODE: "48 in sum total, roughly 500 codegroups"),
written half in clear Italian, half in groups 200-599, with the codebreaker's trial syllables between the lines. The
endorsement (p. 1, f. 195v) reads:

> **"Cypher of a Venetian Secretary to the Embassador of that nation in …"**, and on the fold "1625".

The clear passages give the letter's matter: *Parmi che …*, *Io mi credo che questi siano …*, *Ho visto chiaramente
che V. E. …*, *Il S[igno]re … di dire a V. E. che … gran pratica*, *proposito che ella procurasse*, *di satisfattione
con honor di …*, **il Spinola sotto Breda**, **di Bruselles si è inteso …**, *di Roma*, and lines 45-46 *"… soliti
concetti del Pontifice il quale disse a Bethune di voler esser risarcito di 150 m[ila] …"*: Philippe de Béthune,
French ambassador in Rome, and the Pope's demand to be compensated (the Valtelline forts, 1625). Spinola's siege of
Breda ran from August 1624 to 5 June 1625, so the letter is of the first half of 1625: a Venetian secretary
(plausibly in the Low Countries or at Rome) writing to the Venetian ambassador in England.

Transcription: `r722_groups.txt`, all 48 lines, **420 groups, 117 types** (counted 14 Oct 2026 from the file, clear
words excluded), plus the clear Italian; `r722_transcription.txt`, the first pass.

DECODE and the old sp106box10 notes put R722 with the letter-plus-figure records (system C) following DECODE's
pointer "704; 720; 721"; nobody had looked at it until 21 Sept 2026. Its page 2 line 1 ends `540 212 una di questi
matine`, the fragment R703 quotes as `l.1 540 212 una che`; line 3 carries `280 367 464 432` (R720 `l.2`), line 6
`340 367 misciandosi` (R703 `l.6 340 367 misciendosi`), line 8 `245 510 Almeno` (R684 `l.7 … 510 al meno`), line 15
`297 506 395 … e che quello` (R703 `l.14`); the codebreaker's line count runs one behind the page's numbers in places.

## The worksheets on this letter

| record | ff. | what it is |
|---|---|---|
| R703 | 184-185 | p. 2 a positional index headed *linea*: every group 200-399 with the lines where it stands (`201. 5.13.19.21.26.31.33`, `280. 2.6.9.20 ф 24.25`), notes ("201 is a finall sillable after an entire word") and counts. p. 1 (half upside down) glossed fragments under "Finall sillables" and "Entire wordes assured by reiteration" (`l.1 540 212 una che`, `l.7 245 510 Almeno`, `l.14 297 506 395 e che quello`, `l.46 540 464`) and grids of trial syllables and words (*Rovere, Rogare, Rolare, Romano*) |
| R661 | 141-143 | an English political draft in clear (Spain's treasure from the Indies, Portugal), reused: fragments by line with trial words ("il Re", "lo haveva", "bisogno") |
| R667 | 164-166 | count grid of every group 200-577 in ruled boxes with counts and a few values (244 ra, 245 re, 246 ri, 247 ro; 541 dal, 542 del, 543 dil); dictionary trawl for *gra-/gua-* |
| R684 | 170-171 | lines of the intercept (l. 2-27) with trial syllables; groups by frequency (244 fifteen times); `l.7 504 207 495 … 510 al meno`, `l.25 495 391 540 395 207` |
| R701 p. 3 | 177 | **his partial key** (below) |
| R702 p. 1 | 181 | Italian-English dictionary trawl (Bala-, Cola-, Fala-, Mala-) against numbered lines: `li.25 495 391 540 395 207` "a ta n do", `li.32 495 464 491 540 244 436` "al re s ta ua no", `li.38 525 495 541` "si a te" |
| R720 | 188-189 | fragments (`l.2 280 367 464 432 434`, `l.6 542 290 | 280 367 464 432`, `l.16 350 541 513 507`, `l.22 che 525 245 541 449`), trial words |
| R656 | 67 | back of an English Exchequer draft (a sheriff's answer; Nosse, Rowley, Sherborne, Franke) reused for fragments by line: `l.12 313 541 377 238 254` (R722 line 12 verbatim), `l.21 350 495 395 207`, `l.38 495 541 280 495 201` … |
| R662 | 8 | torn strip of his English memorandum on how the code is built: "series of sillables beginning …", "the vowels a.e.i. for every consonant", "commonly m. 540", "the most frequent … di" |
| R663 | 20 | Italian syllable drills and an Italian-English word list, with a few groups of this code |

DECODE lists R656, R662 and R722 as catalogue 58's "4 ciphertexts" (with R931), R703 as catalogue 66 and the rest
as catalogue 62. DECODE's "mid 17th century" and "mostly solved" on R662 are wrong; its note on R656 ("unlikely that
the cleartext is the solution") is right.

## The codebreaker's partial key (R701 p. 3)

A syllabary with the vowel carried in the last digit:

    209 va 210 ve 211 vi 212 vo 213 vu · 231 sa 232 se 233 si 234 so 235 su · 244 ra 245 re
    333 cha 334 che 335 chi 336 cho · 322-326 pr- (pra … pru?) · 313 cu(?) 314 cn(?)
    366 la 367 le 368 li 369 lo 370 lu · 375 da 376 de 377 di 378 do · 510 sta(?) 511 ste 512 sti(?)

It is not the table of R658 (there 244 pi, 245 po, 433-437 la-lu): a second table built the same way. The same syllable
can stand in two series (do = 207 and 378). On the worksheets alone it valued four of R703's 28 groups, and the
codebreaker's glosses conflict with it in places (R702 li.32 glosses 244 *ta*, the key *ra*; 540 *una* and *n*).

## The attack (21 Sept 2026)

Fixed values (C = confirmed by clear context):
- crib, line 24: *che* **525 245 541 449** *lo haveva assecurato* = *che il Re glie-lo haveva*: 525 il, 245 re, 541 gli,
  449 e (C);
- line 8: **245 510** *Almeno* = *resta. Almeno*: 510 sta (C), matching R701 p. 3's 510-514 sta-stu;
- 334 che (C: R701 p. 3 333-336 cha-cho, and the codebreaker glosses 334 "che" throughout).

R701 p. 3's table is right where it can be checked: 209-213 va-vu, 231-235 sa-su, 244 ra, 245 re, 322-326 pra-pru,
333-336 cha-cho, 366-370 la-lu, 375-378 da-do (377 di, 9 occurrences), 510-514 sta-stu.

`solve722.py` anneals the remaining groups against `it-cinquecento` (5-gram, per-character baseline, at most two groups
per syllable, bonus for R701-style runs of five). Four configurations were run (free; length-normalised; R701 values
fixed; R701 fixed + strong run bonus + no word groups), 12-20 restarts of 400k steps each. **Failed**: every restart
ends in different Italian-sounding word salad, and no two agree beyond the fixed values. With about 70 free groups
over 420 tokens the text does not determine the code. The codebreaker did not break it either.

## Second pass from full-resolution DECODE images (31 Dec 2026, Kosuke Hatai)

All eleven DECODE records of this entry (20 full-resolution images, viewed locally via DECODE login; no images committed) — `R722` (3 pp.), `R667` (3 pp.), `R684` (2 pp.), `R701` (pp. 2–3), `R703` (2 pp.), `R720` (2 pp.), `R661` (2 pp.), `R656` (1 p.), `R662` (1 p.), `R663` (1 p.), and `R702` (p. 1) — were re-examined line by line. The cipher remains **not solved** (`not read`), but five concrete findings advance the entry and establish why single-letter statistical solving stalls.

### 1. Diacritic-preserving re-transcription (`hatai/r722_diacritics.txt`)
Re-reading all 48 lines of `R722` directly against `IMG_R722_I4122_P1`–`I4124_P3` and cross-checking against the codebreaker's line index (`R703 p. 2`) and worksheet excerpts (`R656`, `R661`, `R684`, `R720`) yields **426 cipher groups** (excluding the clear numeral `150m` on L46, which `r722_groups.txt` had counted as bare `150`), comprising **112 distinct base three-figure numbers** and **139 distinct `(code, diacritic)` types** (378 bare tokens across 99 types, plus 48 diacritic tokens across 40 types). Key fixes relative to `r722_groups.txt`:
- **7 dropped groups restored**: L01 trailing `510` (joins L02 `283` = *sta-to*), L08 interlinear `347` (`430 347 377`), L11 interlinear `347` (`494 347 395`, confirmed by `R656`, `R661`, `R720`), L22 trailing `322`, L29 `504` (`444 504 207`, confirmed by `R661`, `R684`), L39 trailing `494 289` (confirmed by `R661`).
- **10 misread groups corrected**: L20 `297→247`, L21 `549→540` and `213→219`, L22 `373→375`, L29 `447→442` (confirmed by `R656`, `R661`, `R684`), L34 `515→518_`, L39 `294→244` (explicitly quoted as `247 367 244` in `R662`), L41 `304→504`, L43 `233→238` (confirmed by `R703 p. 2`), L48 `404→464` (confirmed by `R703 p. 1`).
- **Clear passages filled/corrected**: L28–29 *ma s'avanzarebbono* (replacing *ma ... / Tuttavia?*), L37 *offitii per non creder che possiamo al publico generale et al Senato*, L38–39 *Due cose devo dirle una etc.*, L44 *Veda i prejudicij habbiamo di Roma*, L46 *di 150m scudi*; L16 leading `<gia>` removed (codebreaker gloss over `495`, not clear text).

### 2. Three diacritic series (`+`, `‾`, `'/^x`) — probably not nulls
`R722` carries three systematic marks above groups, also catalogued on `R667 p. 2` and `R703 p. 2`: cross `+` (22 tokens), overbar `‾` (20 tokens), and superscript letters/prime `'/^e/^o` (6 tokens, including L26 `432^o` noted in `R661 p. 2`). Eight numbers (`400+`, `320+/320_`, `256+/256'`, `281_`, `456_`, `461_`, `324+`, `392+`) never occur bare in `R722` or `R667`, indicating separate tables/nomenclator series. Deleting `+` tokens as hypothetical nulls slightly lowers the bigram repeat Z-score (`+5.85` vs `+6.06` bare-split, with bridge repeats matching random expectation `+2.0`), and the companion letter `φ` repeats consecutive overbarred runs (`φ l.16`: `288 444 210_ 215_ 213_`; `φ l.20`: `288 444 210_ 215_ 204_ 203_`), suggesting that `+` and `‾` are probably not nulls (the Z-score difference is small and not a formal test).

### 3. Complete `200–599` count grid (`R667 + R684 p. 2`) and 22 fragments of companion letter `φ`
- `R684 p. 2` (`I4025`) is the missing final page (`278–599`) of `R667`'s four-column grid (`200–577`). Combined (`hatai/r667_r684_counts.tsv`), they give **138 active codes / 631 bare occurrences** across `R722` and a second, unimaged letter in the same cipher (`φ`, indexed alongside `R722` on `R703 p. 2` for lines `1..26+`).
- **22 verbatim fragments of `φ` (103 bare tokens)** were extracted from `R684 p. 1`, `R720 p. 2`, `R661 p. 2`, and `R656 p. 1` (`hatai/phi_fragments.txt`). Combining `R722` bare segments with `φ` (481 bare tokens, 113 types, 405 pairs) raises the bigram repeat Z-score from `+6.06` to **`+8.72`** (exceeding `R664`'s `+8.30`), with 4 shared bigrams across the two letters (`245 244`, `293 536`, `297 275`, `367 293`).

### 3a. More of the second letter on R657 (issue #6018, Mikael Hammarlind, 1 Jan 2027)
DECODE R657 (images P3, P5, P7), until now filed with [`sp106r725`](../sp106r725/NOTES.md) only, has lines of this code numbered 45 to 70. Five
sequences that he gives were compared with `hatai/phi_fragments.txt` (base numbers, marks left out) and agree:

| R657 | phi | groups | R657 line minus phi line |
|---|---|---|---|
| P5 l. 45 | l. 1 | 367 293 247 393 297 | 44 |
| P5 l. 45 | l. 2 | 320 493 427 495 377 | 43 |
| P5 l. 53 | l. 9 | 297 293 217 | 44 |
| P7 l. 65 | l. 21 | 369 232 347 378 232 | 44 |
| P7 l. 68 | l. 24 | 526 293 536 540 | 44 |

R703 p. 2 counts the lines of R722 to 44 and then phi from 1, so the codebreaker may have numbered both texts through on R657. That
is an inference. By his count the R657 fragments hold 144 different three-group sequences, 123 of them neither in phi nor in R722;
not checked here, because the fragments are not posted. With them phi would be much longer than the 103 groups above, and the solver
of section 5 should be run again. R657 is not among the eleven records re-examined on 31 December.

### 4. Partial key extensions and refutations (`hatai/partial_key.tsv`)
- **Confirmed by clear junction in `φ`**: `φ l.15` (`R684 p. 1`) reads `459 445 211 210 244 <il>` = *... vi-ve-ra il* (*viverà il*), confirming `209–213 = va–vu` and `244 = ra`.
- **Newly extracted from `R667 pp. 1, 3`**: `444–447 = ta, te, ti, to` and `544–547 = tra, tre, tri, tro` (aligned at `+200/+300` with `244–248 = ra–ru`; `444–447 = ta–to` beats the earlier `R701 p. 3` guess `444 = ti, 445 = to` by `+23.0` PT points), `249–250 = ma, me`, `515–519 = stra–stru`, `520–524 = sc-/scia-`, `525 = il`, `526 = in`, `404 = e`, `313 = con`, `314 = non`, and `283 = to` (L01–02 `510 283` = *sta-to*, rank 1/66 in `serr_n4`). Leave-one-block-out validation on 26-letter Serristori 1554 4-grams confirms `510–514 = sta–stu` (rank 1/24), `231–235 = sa–su` (rank 2/24), `244–248 = ra–ru` (rank 4/24), `375–379 = da–du` (rank 5/24), and `366–370 = la–lu` (rank 9/24).
- **High-consensus PT/CSP candidates (unconfirmed)**: `254 = que` (9/12 PT chains; `φ l.5 & l.11`: `254 513 = que-sto`; `R722 L33`: *che ella procurasse* `254_`), `293 = co` and `536 = n` (Italian lexicon CSP + best PT chain: `R722 L40` `293 536 378 444 = condota`, `φ l.1` `367 293 247 = le coro-`, `φ l.3/24` `526 293 536 = in con-`), `207 = a` (8/12 chains), `459 = pe/pa` (8/12 chains).
- **Refuted codebreaker guesses**: `541–543 = dal, del, dil` (contradicted by adjacent `541 542` in L27, `350 541 513(sto) 207` in L17–18, L24 `che il Re 541 449 lo haveva`, and rank 56/66 in `serr_n4`; the codebreaker himself crossed it out for *quel* on L24); `302–320 = A..Z` / `414–417 = S..Z` (slots `302–312` have zero occurrences in the 631-token grid).

### 5. Audited Parallel Tempering, fair controls, and structural comparison with `R658`
- A C++17 Parallel Tempering solver (`hatai/solver_v7.cpp`, 12 chains × 8 replicas × 60k steps, Serristori 1554 4-gram + 55k-word Viterbi segmentation + 631-token grid frequency prior) passed an independent audit (`hatai/AUDIT_REPORT.md`, exact Metropolis-Hastings balance verified, incremental-vs-full max error `0.0022`).
- **Fair control**: On the joint `R722 + φ` corpus (24.1% fixed), real text scores `-1736.8` vs `-1760.9` on an identical-prior, anchor-pinned shuffle (`+24.1` pts genuine signal, up from `-19.4` pts on `R722` alone). Nevertheless, even at 36.4% fixed (35/113 types), the remaining 78 free types do not converge across chains (top free codes `495[25]`, `297[19]`, `395[15]`, `540[13]`, `350[13]`, `238[12]` stay at 2–5/12 agreement) — matching our benchmark on solved sibling `R664` (`sp106box10`), where 21% fixed recovers only 22.5% of free tokens.
- **Why no table-layout shortcut resolves the remaining ~75 codes**: Unlike `R658` (where all consonants sit in strict alphabetical order on `+9`-spaced 5-row bands and single letters occupy `x56–x59`), `R722`'s 95 unclaimed types in the 631-token grid contain almost no remaining 5-consecutive `Ca–Cu` blocks (`d=1..4` occupancy elevation `1.25–1.39×` drops to `1.05×` at `d=5`, accounted for by the already-identified blocks). Instead, `x90–x99` alone holds **125/631 tokens (20%) across just 14 cells** (`290–297`, `391–395`, `491–495`, zero `5xx`), and the remaining unclaimed codes are mostly isolated singletons or non-sequential entries (step-`+2` block tests yielded no consonant peak).
- **Historical search (`print`)**: *Calendar of State Papers, Venice*, vol. 18 (March 1625, British History Online) confirms Zuane Pesaro as Venetian ambassador in England, Spinola's siege of Breda reported via Brussels, and Béthune's March 1625 Roman negotiations involving 150,000-ducat/scudi sums, but no English summary matching `R722`'s full Italian text was found.

## Transcription doubts
- `127` (L29, group 8) - read: `127`; checked: image (`IMG_R722_I4124_P3`), worksheet (`R703 p. 2` lists `127. 27.`); confirmed as written on the manuscript despite falling outside `200–599`.
- `265` (L19, group 3) - read: `265`; checked: image, worksheet (`R703 p. 2` lists `265. 17.`); final digit slightly looped like `8` on `R722`, settled as `265` by `R703 p. 2`.
- `442` (L29, group 2) - read: `442`; checked: image, worksheets (`R656`, `R661`, `R684` all copy `541 442 215 444`); earlier pass read `447`.
- `518_` (L34, group 6) - read: `518_`; checked: image (`IMG_R722_I4124_P3`); final digit clearly closed `8` with overbar (earlier pass read `515`).
- `432^o` (L26, group 2) - read: `432^o`; checked: image, worksheet (`R661 p. 2` explicitly writes superscript `o` over `432`, though faint on `R722`).
- `244` (L39, group 3) - read: `244`; checked: image, worksheets (`R662` quotes `l.34 / 247. 367. 244`, `R661 p. 2` writes `247 367 244 494 289`); earlier pass read `294`.
- `150` (L46) - read: clear Italian `<di 150m scudi>`; checked: image (`IMG_R722_I4122_P1` shows `150` with superscript `m` and scudi triangle symbol); not a cipher group.

## Remaining gaps
- R722, the remaining ~75–80 free code groups (426 total tokens including 48 diacritic tokens across 40 types; 35/113 bare types fixed/high-consensus on `R722 + φ`) - blocker: no-key-material; no full key survives on DECODE or in print, `R722` lacks `R658`'s alphabetical band regularity among its unclaimed codes, and 481 bare tokens across 76 short segments remain below the statistical convergence threshold
- Full text of the companion letter `φ` (27+ lines, ~150+ remaining tokens beyond the 22 extracted worksheet fragments) and archival clear copies - blocker: needs-physical-access; unimaged TNA SP 106/10 leaves and Venetian correspondence of early 1625 (ASVe / TNA SP 99) are not online

## Escalation
- [x] siblings: R656, R661, R662, R663, R667, R684, R701, R702, R703, R720 all re-examined at full resolution; `R684 p. 2` identified as the `278–599` continuation of `R667`'s grid, and 22 verbatim fragments of companion letter `φ` extracted
- [x] clear-pages: all 48 lines of R722 re-transcribed with diacritics (`hatai/r722_diacritics.txt`: 17 group-level corrections [7 restored, 10 misread], 6 clear-text passage corrections, and 48 diacritic annotations); `φ l.15` clear boundary confirms `209–213 = va–vu`
- [x] known-keys: `R701 p. 3` and `R667 pp. 1, 3` combined and audited (`hatai/partial_key.tsv`); `R658` (system B) compared and shown to differ in alphabetical regularity
- [x] print: CSP Venice vol. 18 (1623–25, March 1625) searched on British History Online for Zuane Pesaro, Spinola at Breda, Brussels, and Béthune's 150,000-scudi/ducat negotiations; context confirmed, no matching full letter summary found
- [x] key-rebuild: audited C++17 Parallel Tempering solver (`hatai/solver_v7.cpp`) run on diacritic-separated `R722 + φ` (481 bare tokens) with 631-token grid priors and fair anchor-pinned shuffled controls (`+24.1` pts over shuffle, no global convergence)
- [n/a] retry: blocked by corpus length / missing rest of `φ` unless unimaged SP 106/10 leaves or ASVe clear texts become available

## Files
- `r722_groups.txt`, `r722_transcription.txt`, `solve722.py`: original 21 Sept 2026 pass (preserved untouched).
- `hatai/r722_diacritics.txt`: 31 Dec 2026 manuscript-verified diacritic-preserving transcription (426 groups, 112 base / 139 `(code, diacritic)` types).
- `hatai/phi_fragments.txt`: 22 verbatim fragments (103 bare tokens) of companion letter `φ` from `R684`, `R720`, `R661`, `R656`.
- `hatai/r667_r684_counts.tsv`: complete `200–599` frequency grid (138 types, 631 tokens) from `R667 pp. 1, 3` + `R684 p. 2`.
- `hatai/partial_key.tsv`: graded (`C`/`H`/`P`/`X`) partial key table with worksheet citations and refutations.
- `hatai/solver_v7.cpp`, `hatai/prep_v7_joint.py`, `hatai/AUDIT_REPORT.md`: audited Parallel Tempering solver, joint corpus builder, and independent audit report.
