# Chicherin’s SALAMBO dispatch 7423

Status: in progress. Read in part: 33 of 68 words (48.5%) stand whole in the key output; 35 are corrected.

The Warsaw intercept preserves **471 written positions in 95 groups**, with eight ambiguous letters masked. A provisional 25-column order on a fitted 480-position layout yields an editorial reading in which Chicherin asks Kopp to convey instructions to Lapinsky about a probable trip to Danzig and about Polish support for military opponents. The profile records the text as `read in part` (33 of 68 words exact = 48.5%; 34 spans need repair, 1 unresolved). [Literal projection](decryption.txt) · [Frozen reading](evidence/frozen-reading.md)

## Witness and transcription doubts

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 6, ff. 709–710, PDF pp. 9–10. The opening names Kopp in Berlin and Moscow radio no. **297**. The circled sheets 1 and 2 both carry blue office mark **2300**. The preamble spells indicator **79480**, which the signed close repeats alongside **2 November 1920**, dispatch **7423**, and Chicherin’s name. The form records receipt on **3 November**. The body runs from `DMAVR` through `ROAKK`, with `VXAVI` opening the second sheet. [Opening leaf](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=9) · [Continuation and close](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=10) · [Wrapper](evidence/wrapper.md) · [Source record](sources.tsv)

Page 9 contains 372 positions across 75 groups and 11 rows. Page 10 contains 99 positions across 20 groups and 3 rows. Keep `EV` and `ALSA` at their written lengths of two and four. A trailing stroke follows `EV`, and an underline sits under `ALSA`. The revised transcription masks the uncertain strokes at 59 and 65, changes E to C at 339 after enlargement, and retains the disputed E/C layers at 395–396 as masks. At raw boundary 396/397 the paper shows `UNN?? HAHOY` with an ordinary intergroup space. The five-slot band at this boundary is a fitted hypothesis. [Physical rows](evidence/rows.tsv) · [Group ledger](evidence/groups.tsv) · [Ink notes](evidence/ink-notes.tsv) · [First pass](evidence/first-pass/6888.txt)

## Recovery and reading bounds

The early width screen on the first ink pass scored 0.260611637 at width 25 and yielded no continuous reading. Further partial layouts also fell short. With the revised ink and the preferred short-group convention `6888try1`, the fit puts three masks after the first letter of `EV`, one after the first letter of `ALSA`, and five after normalized wire position 400. The observed fit scores 1.218121723 per position against a strongest shuffled refit of −0.001154376 in 39 selected-width trials. The recovered order and the fitted layout use the same telegram. Offsets 398, 399 and 400 give an identical top projection once the two adjacent ink masks are in the input. [Original screen](recovery/next6886.tsv) · [Key](key.json) · [Search and replay](RECOVERY.md)

The first language pass saw the projection alone. Its 79 frozen spans include 33 exact (173 positions), 34 needing repair (285 positions), 1 unresolved (6 positions), and 11 markers (16 positions). The adapter carries 68 non-marker spans and keeps 35 as holes. The stock comparator displays 31 of these as unread and four beginning with a mask as having no value. There are zero unmarked differences. The bilingual edition proposes readings alongside these counts. The opening `PRODOL?D?IE` probably reads “Continuation.” The preceding installment is unidentified. The probable Danzig token begins in a position from the fitted five-slot band. `EVDORH`, both forms of Petliura’s name and the final punctuator retain their flags. [Position trace](evidence/trace.tsv) · [Frozen reading](evidence/frozen-reading.md) · [Prior sources and neighboring wires](PRIOR_ART.md)

## Remaining gaps

- The exact missing-slot arrangement remains open. The five-position band and the short-group padding are model conventions. Both written short groups and the genuine ink masks remain in the transcription.
- The predecessor, Lapinsky’s full name, the destination and several damaged words would benefit from a matching clear witness. Dispatch 7422 on the preceding sheets gives no secure textual join. Dispatch 7424 lacks a usable reading for comparison.
- The 35 corrected words have not been compared with the scan again - blocker: workable; part 6, PDF pp. 9–10.

## Escalation

- [x] siblings — dispatches 7422 and 7424 of the same day are on the neighbouring sheets. 7422 gives no secure join and 7424 has no usable reading. The installment that 7423 probably continues is unidentified.
- [x] clear-pages — read the headings, wrappers, indicators, closes and service numbers on the leaves; they set the modelled length (see the witness section above).
- [x] known-keys — on 13 December 2026 the 53 column orders known in this traffic (SALAMBO, ROSSIA, VIOLET, Stomoniakov, Voikov, Lejava and the other Warsaw fits) were applied unchanged to the literal tape. None read it (best −0.659 per cell). This order, applied to the other 109 Warsaw tapes, read none of them (best −0.127).
- [x] print — searched the Soviet diplomatic, Soviet–Polish and Soviet–German volumes and Nowak's study; no same-text edition (PRIOR_ART.md).
- [x] key-rebuild — ciphertext-only fit, width 25: 1.218 per position against −0.001 for the best of 39 shuffled refits (RECOVERY.md).
- [x] retry — two independent image transcriptions, enlarged rereads of the disputed groups, and the fixed order replayed on both transcriptions (see Transcription doubts).
- [ ] independent witness — a second reception, the Soviet outgoing copy (Archive of Foreign Policy of the Russian Federation) or a GC&CS decrypt (The National Archives, HW 12) would test the layout and the key. Not yet available.

## Credits

Polish radio intercept staff made the surviving copy. Daniel Bourdeau’s catalogue identified the witness and its signed close. Andrew Beling directed the research and contributed the transcription, provisional order and editorial reading with AI agents. Craig Vander Galien and collaborators’ SALAMBO work and tttzqw with Gemini 4 Carbon’s Stomoniakov study supplied precedents for scoring, transliteration and analysis. The latter study contributed to the shared corpus recipe. [Catalogue 6888](https://cyphersolver.com/solve/6888.html) · [Kopp telegrams](https://cyphersolver.com/kopp1920.html) · [Stomoniakov](https://cyphersolver.com/stomoniakov1921.html)

GPT-6.2 Sol (high) produced the manuscript transcription and projection-first reading in separate passes, compared neighboring wires and checked the reproducibility package. GPT-6.3 Astra (high) coordinated the research, ran the original column searches and checked the recorded refits.

## Verification & 5,000-Trial Control Upgrade (2026-12-25)

- **Official replay (`docs/_replay.py --check`)**: **`0` unmarked (`0.0%`)**, `result: reproduces`. The tool prints `33/64` words: it leaves out four words that begin with a masked letter. They are holes, so the count is **33 of 68 (48.5%)**.
- **Non-circular 5,000-trial control (`control.py`)**: General Russian Latin-transliteration bigram control over 5,000 random 25-column permutations yields `obs = 0.54404` vs `null = 0.30283 ± 0.02163`, **`z = +11.15`**, **`0/5,000` ties** (`verdict: pass`).
- **Cross-dispatch key transfer**: This 25-column SALAMBO Family 79 order also gives Russian on another telegram, `salambo1920no462` (catalogue 6896, PR #3833).
