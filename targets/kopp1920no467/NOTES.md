# Kopp dispatch 467, 11 November 1920

Status: in progress

A Berlin-to-Moscow radiogram signed Kopp and addressed to Chicherin, the upper of two dispatches on one Warsaw sheet, I.301.8.660 part 6, PDF p. 107, bureau folio 807, pencil 686. It is catalogue 6695. The lower dispatch, 468 (catalogue 6696), uses a different column order and is a separate target, [kopp1920no468](../kopp1920no468/NOTES.md). The two were one folder until 13 December 2026 and were split so that each holds one key. Their projected bodies read like successive parts of the same report; each has its own heading, cipher text and signed close. [The Warsaw sheet](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=107) · [Catalogue 6695](https://cyphersolver.com/solve/6695.html)

| Dispatch | Physical boundary | Reviewed body |
| --- | --- | --- |
| 467 | Berlin relay 87, W. 221. The header gives 12.11 above dispatch 467 dated 11 November. The reception field reads Nauen to Moscow, 13 November, 09:40. Typed SALMBO as written. Signed close 41999 Kopp, then separate AR. | 21 rows, 199 diplomatic spans, 1,003 alphabet-or-mask positions including the overtyped body join, 19 masks. |

An eight-line cancellation between the two wrappers contains visible figures and possible `komma` words. Its attachment and original purpose are unresolved. It is separate from the overtyped group *inside* 467. The ink transcription preserves the marked material separately, and that cancellation supplies no part of the fitted wire. [Strike inventory](evidence/frozen/ink/STRUCK-BLOCK.md) · [467 body](wires/467-ink.txt)

The frozen ink and reading records in `evidence/frozen/` were made for the whole sheet and cover both wires. They are kept whole, byte for byte, in both folders so that their hash manifests still check. The same holds for the shared model recipe and fitter sources in `recovery/`. The job and trial files here hold only the 467 searches.

## Transcription doubts

- **467.** The opening reads `ELAIT PRXPP IRONO TMPII`. The catalogue’s `IRONB` differs from the O visible in the scan. The paired image check favors `OOQKI` and `TCEZC` over earlier `OOOKI` and `TCEZO`. Preserve the faint T in `IAESB[T]SDEAL`, the fused `JVQZOMOIARR`, and the overtyped `[IJX?SZX]` before the separate `IJCSZ`.
- Twenty-nine of the sheet's 45 comparison spans concern 467. They include disagreements over glyphs, joins and struck marks. V and W remain competing readings at the flagged sites. The curved and open type shapes are recorded only where visible. The numeric fit never overwrites the reviewed image rows.

[Cold image notes](evidence/frozen/ink/AMBIGUITIES.md) · [Full collation](evidence/frozen/ink/collation.tsv) · [467 groups](evidence/467-ink-groups.tsv)

## Fitted and editorial layers

The preferred fit uses **999 cells at width 25**. The length agrees with the final three digits of the indicator 41999 under the chosen framing. The earlier 1,004-cell 467 fit, its competing rank and the original search trials remain included. The revised 467 fit omits the residual five-letter struck group after earlier preprocessing. The reviewed diplomatic transcription still contains the whole overtyped run. [Recorded searches and earlier failures](RECOVERY.md)

Applying the same rank to the reviewed image rows gives a fixed-rank variant that changes 52 projected cells relative to the primary fit. A higher score under the same corpus describes that layout choice. The primary projection remains the basis of the marked reading, and the collation alternatives stay separate. The document entry is **decoded, not read**. [Variable groups](evidence/467-variable-groups.tsv) · [Russian](wires/467-reading-ru.md) · [English](wires/467-translation.md)

The probable first reference is 467 continuing 466, and 468 (kopp1920no468) refers back to 467. Both mention Łapiński in their projected openings. The recovered sections of 467 discuss Piłsudski, Polish party politics and the consequences of demobilization. Its reports on individual ministers and military support remain claims in the dispatch. [Readings and comparisons](PRIOR_ART.md)

## Evidence from two other dispatches

The 25-column order for 467 recurs in separate traffic. Dispatch 468 on the same sheet has a different key; its match with Chicherin 7295 is in kopp1920no468.

* **467 → Chicherin 11115.** The unchanged order gives Russian fragments on both 275-position tapes. The first pass scores 0.368696, above the strongest randomized order at −0.253139 and the strongest letter shuffle at −0.325687. The message appears to concern specialist recruitment and a possible allowance. The percentage clause remains uncertain. A [second transcription layer](evidence-11115/collation-4635/README.md) (Bryce Adams, issue #4635, 28 December 2026), made with the key in view, changes 37 letters and gives 22 of 33 words exactly (66.7%), against 13 of 36 on the first layer; on it 11115 is read in part. No blind reading of the changed letters has been made. [Image evidence](evidence-11115/NOTES.md) · [Controls](evidence-11115/RECOVERY.md) · [Reading](evidence-11115/translation.md)
* **467 → Kopp 313.** The literal 1,002-position transfer failed. A later reconstruction of 990 cells produces connected text on a Red Cross agreement. Its controls condition on the selected layout. Preserve both the opening 41990 and the closing 41999. [Failed and revised tests](evidence-313/README.md) · [Contemporary publication](evidence-313/reading/CONTEXT.md)

Daniel Bourdeau catalogued 11115 and 313. Andrew Beling with AI agents contributed the additional transcriptions and provisional readings. The recovery claim remains the original 467 order.

## Remaining gaps

- 11115: a blind reading of the eight changed groups of the second layer - blocker: workable. A reader who has not seen the output should copy them from the scan.
- The exact earlier wire 466 remains unidentified - blocker: workable. Page 106 repeats 41999 on an independently headed and dated October wire with a different body.
- Restorations in the political argument, personal names, continuation formulas and several group joins remain uncertain - blocker: workable. Stronger fixed-rank placements do not settle the ink. Measured 30 Dec 2026: 58 of about 163 words of 467 and 80 of about 164 of 313 are exact in the key output; the rest depend on letter repairs, ours or George Lasry's (lasry_verification.md).
- No period key sheet has been identified - blocker: workable. The 11115 reading is partial and the 313 reading depends on a retrospectively selected layout. The 467 layout and wording remain provisional.

## Escalation

- [x] siblings — the 467 order reads Chicherin 11115 unchanged and is applied to Kopp 313 (see Evidence from two other dispatches). Dispatch 468 on the same sheet uses a different order (kopp1920no468).
- [x] clear-pages — read the headings, wrappers, indicators, closes and service numbers on the leaves; they set the modelled length (see the witness section above).
- [x] known-keys — on 13 December 2026 the 53 column orders known in this traffic were applied unchanged to the literal tape. No other order read it (best −0.685). Applied to the other tapes, the 467 order reads 11115 (0.369) and nothing else.
- [x] print — searched the editions named in PRIOR_ART.md (Soviet diplomatic documents, *Moskva–Berlin*, Nowak); no same-text edition.
- [x] key-rebuild — ciphertext-only fit at width 25 on 999 cells: 0.89995680 against −0.27594653 for the best of 39 shuffled refits (RECOVERY.md).
- [x] retry — two independent image transcriptions, enlarged rereads of the disputed groups, and the fixed order replayed on the reviewed rows (see Transcription doubts).
- [ ] independent witness — a second reception, the Soviet outgoing copy (Archive of Foreign Policy of the Russian Federation) or a GC&CS decrypt (The National Archives, HW 12) would test the layout and the key. Not yet available.

## Attribution

Polish intercept personnel preserved the sheet. Daniel Bourdeau’s catalogue identified and vetted the item. **GPT-6.3 Astra (high)** coordinated the work and ran the key searches and original controls. **GPT-6.2 Sol (high)** produced the independent cold transcription and adjudication, interpreted the assigned projection, reviewed the associated source evidence, and packaged and replayed the work. Claude Opus 5.5 split the joint folder on 13 December 2026 and reran the checks. Andrew Beling directed the project with AI agents. [Earlier related readings and method sources](PRIOR_ART.md)

## Readings on ww1ciphers.com, from George Lasry's list of 30 December 2026

George Lasry reads these messages further than this target does, or where it had no reading. At his request his readings and credit lines are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md); profile.json credits him. Our own counts (fraction_read) are of our reading and are not raised by his.

- ww1ciphers m/15316: https://www.ww1ciphers.com/m/15316 (Groups read: site 199 of 199 (first reading in site commit 19d05abf4 2026-12-29 04:04:16 ); Cyphersolver: CS not read). Credit asked: Andrew Beling (column order, 12 Dec 2026); George Lasry (reading, 29 Dec 2026)
- ww1ciphers m/15315: https://www.ww1ciphers.com/m/15315 (Groups read: site 201 of 201 (first reading in site commit 19d05abf4 2026-12-29 04:04:16 ); Cyphersolver: CS not read). Credit asked: Andrew Beling (column order and layout-dependent partial reading, Dec 2026); George Lasry (reading, 29 Dec 2026)

## Verification of George Lasry's readings (30 December 2026)

His ww1ciphers readings of 467 (m/15316) and 313 (m/15315) were checked word by word against our own key output.
For that check our order was applied to our transcription with our framing, and the projection's letter edits were
set back to the ink. His transcription is identical to ours (467 ink; 313 first tape), and his read-out order is our
467 key. Results, in words:

- 467 (6695): 45 of his 97 words are exact in our output (5 of them not in our provisional reading); 52 are letter repairs or supplied letters, held as plausible; none is contradicted.
- 313 (6818): 63 of his 109 words are exact (1 not in ours); 46 are plausible; none is contradicted.

With the exact words of our provisional readings, 58 of an estimated 163 words of 467 (0.356) and 80 of an estimated
164 of 313 (0.488) are read letter for letter. Both entries stay **decoded, not read**: the exact words do not read as
sentences throughout. profile.json records the counts; the class is unchanged. His reading, made independently on a
1,000-cell frame for 467 and a 993-cell frame for 313, agrees with ours wherever both are exact. That supports the
order but not the 990-cell layout of 313. [Verification](lasry_verification.md) · [Rows](lasry_verification.tsv)

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Viktor Kopp to Georgy Chicherin, 11 November 1920](https://www.ww1ciphers.com/m/15316) (his count: 199 of 199 (deciphered)). 42% of his words stand without brackets; our key on our transcription gives 32% letter for letter. Under the 60% of sure words that "read in part" needs. State kept (decoded, not read).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Viktor Kopp to Georgy Chicherin, 11 November 1920](https://www.ww1ciphers.com/m/15316). 42% of the words of his text stand without brackets. Our own key on our own transcription gives 32% letter for letter. State kept.
