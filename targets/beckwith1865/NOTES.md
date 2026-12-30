# beckwith1865: Hampton Roads Peace Conference raw route-transposed Union Cipher Book No. 2 telegram of 3 February 1865 (NARA RG 94, P2282 roll 0121)

Status: already solved (edited clear text printed in *Official Records*, Ser. I, Vol. XLVI, Part 2, 1894, p. 361, located after reading; 68 of 70 cipher words, 97.1%, read verbatim without slip normalization; 70 of 70, 100%, placed in the ciphertext-recovered `Bashful` 7x9 route grid with all 13 Union Cipher Book No. 2 code-word occurrences, all 7 pencil-underlined column check words, and four substantive manuscript variants resolved; two verbatim clerk slips `exton` for `Sexton` and `fry` for `fy` counted as holes). Route indicator `Bashful` is excluded from the cipher-word count, matching `mcclellan1862` and `sheldon1865`.

## The document

National Archives (US), Record Group 94, Publication P2282 (*Correspondence of Military Commands Utilized in "The War of the Rebellion", 1861-1865*), NAID 1236976, roll 0121, filed under `Beckwith, S H`, Fold3 images `657765545` (verso stamped `WAR RECORDS COPIED 1861-1865`) and `657765546` (*United States Military Telegraph* blank: `By Telegraph from City Pt`, `Dated Feby 3 1864.`, `To A. H. Caldwell.`, signed `S H Beckwith`). Beckwith left the pre-printed year `1864.` unamended on 3 February 1865, the day of the Hampton Roads Peace Conference aboard the *River Queen*. No clear copy is filed beside the cipher sheet on roll 0121. Scans were retrieved via Fold3 and are linked in `sources.tsv` (not included here).

Unlike the Union Cipher Book No. 2 telegrams in the Huntington Library Eckert ledgers (`targets/eckertdana1864/`, `targets/eckertsent1864/`, and the earlier Stager-book corpus in `targets/eckert1862/`), where the receiving clerks entered messages with the route transposition already undone, `657765546` preserves the raw wire-transmitted ciphertext complete with its route indicator (`Bashful`) and all seven column check words underlined in pencil by the 1865 receiving operator.

## The key and method

The telegram combines **Union Cipher Book No. 2** arbitrary vocabulary (Huntington Library, Thomas T. Eckert Papers, `mssEC 47`, transcribed in `targets/eckertdana1864/work/key_book2_mssEC47.tsv`) with a **7-column x 9-line Book No. 2 route transposition** signaled by `Bashful`. Because `targets/eckertdana1864/work/key_book2_mssEC47.tsv` transcribed only the arbitrary words of `mssEC 47` (where `bashful` appeared solely as an unexplained pencilled note in telegram D15), the `Bashful` route is recovered here directly from the ciphertext.

Every tenth word after `Bashful` (positions 10, 20, 30, 40, 50, 60, and 70: `forty`, `busy`, `Texas`, `operator`, `Hoop`, `Hind`, `washburne`) is underlined in pencil on the manuscript as the column check/blind word added at the foot of each transmitted column. On the final column, Beckwith chose `washburne` right after `R1 C4` (`Mr`), creating the wire-text pun `Mr washburne`. The single closing grid cell `R9 C7` holds the filler word `around`.

Exact Held-Karp dynamic programming over all `7! x 2^7 = 645,120` candidate 7-column routes (`python3 derive_key.py --check`) using an external cross-cell word-bigram LM built from `lang/corpora/en-gutenberg.txt` recovers the exact `Bashful` route **`down 1, down 6, up 7, down 2, up 5, down 3, up 4`** at **rank #1 of 645,120** both on raw ciphertext alone (no codebook applied) and with Book No. 2 (`mssEC 47`).

Worked route example: the first ten words after `Bashful` (`Jennie Party sent wedlock they the village through May forty`) fill Col 1 top-to-bottom (`R1=Jennie` .. `R9=May`) with underlined check word `forty`; the fourth chunk (`austin will to toby come prospecting polk of Be operator`) fills Col 2 top-to-bottom (`R1=austin` .. `R9=Be`) with underlined check word `operator`; the sixth chunk (`Tulip return you past yacht officer turtle the Maid Hind`) fills Col 3 top-to-bottom (`R1=Tulip` .. `R9=Maid`) with underlined check word `Hind`; the seventh chunk (`to fact where on please through by here Mr washburne`) fills Col 4 bottom-to-top (`R9=to` .. `R1=Mr`) with underlined check word `washburne`. Reading across Row 1 (`Jennie austin Tulip Mr Steve hens and`) and substituting Book No. 2 (`Jennie` = 3 P.M., `austin` = 3, `Tulip` = Period) plus phonetic `Steve hens` = Stephens yields `3 P.M., 3. Mr. Stephens and ...`.

Standard Union Military Telegraph operator conventions appear alongside the 13 Book No. 2 code-word occurrences: grammatical inflection (`prospecting` from `Prospect` = Command-ed-ing, p. 20), phonetic splits and homophones (`Steve hens` = Stephens, `wilby` = will be, `toby` = to be, `past` = passed, `Note I fry` = notify, `Maid` = made), and vertical column shorthand (`ditto` at `R4 C5` repeating `the` at `R3 C5`). Two verbatim ink slips are preserved in `transcription/657765546.txt` and counted as holes: `exton` (missing initial `S` of Book No. 2 `Sexton` = Front, p. 21) and `fry` (extra `r` in phonetic `Note I fy`).

`python3 decode.py --check` rebuilds `decryption/657765546.txt` and verifies all counts. Key replay (`docs/_replay.py beckwith1865 --check`) covers all 70 cipher units grouped into 67 word units (`Steve hens` = 2 units, `Note I fry` = 3 units; the 7 pencil-underlined check words, closing filler `around`, and 4 punctuation codewords `Tulip`, `yacht`, `turtle` x2 are emitted as empty-value nulls): **59/67 (88.1%) exact, 8 marked, 0 unmarked**. The 8 marked entries divide into **6 intentional operator phonetic puns/shorthand** (`Steve hens` -> `[Stephens]`, `wilby` -> `[will be]`, `toby` -> `[to be]`, `past` -> `[passed]`, `ditto` -> `[the]`, `Maid` -> `[made]`) and **2 true clerk slips** (`exton` -> `[front]` for Book No. 2 `Sexton`, and `Note I fry` -> `[notify]` for `Note I fy`). `python3 control.py` tests the recovered `Bashful` route against 1,000 random 7x9 routes and 200 random routes at every other valid grid shape dividing 70 (`5x13`, `10x6`, `14x4`) using `lang/corpora/en-gutenberg.txt` word bigrams (`z = 4.86`, 0/1000 beats on raw ciphertext; `z = 5.21`, 0/1000 beats with Book No. 2) and companion `lang/lm.py` (`en-modern` order 5 with spaces, `z = 2.46` with Book No. 2).

## What it says

Sent at 3 p.m. on 3 February 1865 from Lt. Gen. U. S. Grant's headquarters at City Point (by cipher operator Samuel H. Beckwith) to Maj. Gen. George G. Meade's cipher operator A. H. Caldwell, the telegram arranges the safe passage of Confederate Vice President Alexander H. Stephens and the Confederate peace commissioners (R. M. T. Hunter and John A. Campbell) returning from the Hampton Roads Peace Conference aboard the *River Queen*: they will return to City Point that evening and leave on the 10 a.m. train the next morning (4 February) to pass back through the lines as they came, and Meade is asked to notify the commanding officer on the front `(Rebel Commander)` where they will cross so preparations can be made to receive them.

Collation against the printed text in *Official Records*, Ser. I, Vol. XLVI, Part 2 (1894), p. 361 reveals four manuscript differences:

- The cipher sheet encloses **`(Rebel Commander)`** in Book No. 2 `turtle` parentheses (`turtle village polk turtle`), whereas *Official Records* prints `of the enemy`.
- The cipher sheet writes **`Mr. Stephens`** (`Mr Steve hens`), whereas *Official Records* drops the title (`Stephens`).
- The cipher sheet writes **`as they come`**, whereas *Official Records* prints `as they came`.
- The cipher sheet carries no **`U. S. GRANT`** signature (only Beckwith's operator signature `S H Beckwith` in the clear footer).

## Transcription doubts

Two separate visual transcriptions were made from grayscale crops of `657765546`; the second reader worked blind without Book No. 2, route, or printed text and recorded all alternative letter shapes allowed by the ink (`work/readers.tsv`). Both readers logged all seven pencil underlines in the exact check-word positions (10, 20, 30, 40, 50, 60, 70) and both confirmed the verbatim ink slips `exton` and `fry`. Reconciled against enlarged crops:

- L2 W1 (`Party`) - read: `Party`; blind reader listed `Pouty / Party / Porty`, and enlarged crop shows open `a` + `r` matching `Mr. Stephens and party`; checked: image, decode, transcription
- L2 W2 (`sent`) - read: `sent`; blind reader listed `soon / seen / sent / sour / sore / seat`, and enlarged crop shows a faint `t`-crossbar above right matching `will be sent to you`; checked: image, decode, transcription
- L4 W2 (`hens`) - read: `hens`; blind reader listed `him / here / hew / hen / her`, and enlarged crop shows a curved final `s` matching `lines` directly below (`Steve hens` = Stephens); checked: image, decode, transcription
- L5 W3 (`exton`) - read: `exton`; both readers confirm missing initial `S` in ink, preserved verbatim as a clerk slip for Book No. 2 `Sexton` = Front; checked: image, decode, transcription
- L6 W4 (`around`) - read: `around`; blind reader listed `crowd / arowd / around / croud`, closing null filler at `R9 C7`; checked: image, decode, transcription
- L7 W4 (`fry`) - read: `fry`; both readers confirm clear `f-r-y` in ink, preserved verbatim as a clerk slip for `fy` in phonetic `Note I fy` = notify; checked: image, decode, transcription
- L8 W3 (`wilby`) - read: `wilby`; blind reader listed `willy / willey`, and enlarged crop shows the closed `b` belly before `y` matching `toby` on L9 W4 (`will be`); checked: image, decode, transcription
- L13 W2 (`Steve`) - read: `Steve`; blind reader listed `Stone / Stove / Store`, and enlarged crop matches `t` in `to` and `v` in `receive` (`Steve hens` = Stephens); checked: image, decode, transcription
- L13 W4 (`Tulip`) - read: `Tulip`; blind reader listed `Julip / Tulip / Lulip / Dulip / Sulip` (noting the same capital flourish as `Jennie`), and only `Tulip` is in Book No. 2 (`Period`, p. 23); checked: image, decode, transcription
- L14 W2 (`past`) - read: `past`; blind reader listed `fast / past / part / fact`, and enlarged crop shows Beckwith's straight-descender `p` (`passed through the lines`); checked: image, decode, transcription
- L15 W3 (`Hind`) - read: `Hind`; pencil-underlined check word 6, blind reader listed `Blind / Hind / Blend / Kind`, and initial `H` matches `Hoop` on L13 W3 directly above; checked: image, decode, transcription
- L16 W4 (`through`) - read: `through`; partially under translucent repair tape, blind reader listed `thorough / through / therough`, wide `h-r` connector matching `through` on L3 W3; checked: image, decode, transcription

## Remaining gaps

- **Two verbatim ink slips (`exton` for `Sexton` and `fry` for `fy`) and translucent repair tape on the right margin of lines 15-17** (blocker: needs-physical-access). All taped words (`fact`, `through`, `washburne`) remain readable on the scan; inspection of the original NARA RG 94 paper sheet or A. H. Caldwell's deciphered copy for Meade would confirm the hand directly and show how `(Rebel Commander)` became `of the enemy` in the printed edition.

## Prior art

An edited clear version of the dispatch was printed in *The War of the Rebellion: A Compilation of the Official Records of the Union and Confederate Armies*, Series I, Vol. XLVI, Part 2 (Washington, 1894), p. 361 (found after the cipher was decoded). Neither the raw Book No. 2 cipher sheet on P2282 roll 0121 nor the `Bashful` 7x9 route table was previously published or transcribed in `targets/eckertdana1864/`. Not checked: Huntington Library `mssEC 47` front route leaves (untranscribed in `eckertdana1864`) or A. H. Caldwell's Army of the Potomac received telegraph books in NARA RG 393.

## Provenance and licence

Contributed by Andrew Beling, with AI agents, 29 December 2026, CC BY 4.0. Book No. 2 arbitrary values come from Huntington Library, Thomas T. Eckert Papers, `mssEC 47`, via `targets/eckertdana1864/work/key_book2_mssEC47.tsv`. No person has collated the transcription against the Fold3 scans yet.
