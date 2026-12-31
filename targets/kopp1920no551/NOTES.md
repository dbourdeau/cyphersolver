# Viktor Kopp to Georgy Chicherin, SALAMBO dispatch 551

**Read in part.** The 22-column order brings six connected clauses into view. The strict count is 33 literal words of 58 lexical slots (56.9%), with all 20 editorial restorations and five unresolved slots counted as holes. Counting the five transmitted stops gives 38 of 63 (60.3%). The four isolated `X` signs remain in the ledger as unassigned marks. [Russian edition](reading-ru.md) · [English translation](translation.md) · [Positional ledger](frozen/positions.tsv)

## Witness and transcription

Central Military Archive of the Military Historical Bureau, Warsaw, records of Division II of the Supreme Command of the Polish Army, I.301.8.660 part 7, folio 863, PDF p. 23. The original heading names dispatch 551 of 23 November 1920, addressed to Chicherin in Moscow. Berlin relay W98 is dated 24 November. The Polish receipt form gives 25 November. The close reads `89376 kopp. ar. ar.` The opening numeral formula is apparently `79376`, with the first word faint. Both endings suggest 376 positions. The shared ending is a search constraint. [Archive p. 23](https://wbh-wyszukiwarka.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=23) · [Archived scan](https://web.archive.org/web/20200703130939id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_7.pdf#page=23) · [Witness and digest](sources.tsv)

The 368 body positions before the terminal stroke include four masks for obscured ink. The proposed reading treats the stroke as `L`, giving 369 observed positions. Two typographic blanks supply positions after the first 124 and 164 observed cells, giving 371. Under the fitted layout five additional unknowns form a contiguous gap after 305 anchored positions. The fit uses 376 positions and has 11 masks. A separate transcript excludes the terminal stroke and gives 368 observed and 370 anchored positions. The archive image supplies no empty field at the fitted location. [Grouped transcript](frozen/ink.txt) · [Image loci](frozen/image-loci.tsv) · [376-position fitted input](frozen/recovery/streams/6897local.txt)

## Search and replay

Earlier transfer tests tried the published 27-, 31- and 23-column SALAMBO orders on four physical conventions. All twelve tests missed the stated 0.001 gate and yielded no connected reading. The most favorable was the 27-column order on the 370-cell version, at p=0.047. [Earlier transfer scores](frozen/prior-key-transfers.tsv) · [Published comparison orders](https://cyphersolver.com/kopp1920.html)

The ciphertext-only screen tried widths 10–35 on nine layouts using a Russian four-gram score with masked-cell marginals. The strongest screen result was 22 columns at cut 300 (score 1.16088 per cell). **Holding that cut-300 order fixed**, we placed five masks at each of the 372 possible cuts in the 371-cell stream, including both ends. Cut 305 was the unique maximum at raw score 456.568614, against 436.490969 at cut 300. This result depends on the fitted order, the hypothesized length and five-cell span, the two typographic blanks, and the terminal `L` convention. The cut is zero-based and means after 305 anchored positions. [Screen jobs](frozen/screen.jobs) · [Screen results](frozen/screen.tsv) · [Full conditional cut scores](frozen/gap-scores.tsv) · [Original cut log](frozen/refine-551.log)

The extended width-22 run on cut 305 recovered the same order with mean score 1.21428. The best of 19 shuffled refits at the same width, masking layout and iteration budget was 0.0585286. These comparisons condition on the width and reconstruction selected in exploration. They give no familywise significance or independent validation of the loss location. Both original plaintext and every control are preserved. [Fitted permutation](key.json) · [Extended fit and control outputs](frozen/final-fits.tsv) · [Lower-budget comparisons](frozen/intermediate.tsv)

Run `python -B targets/kopp1920no551/replay.py` to reconstruct the stream from the grouped transcript, replay and invert the order, check the prior frozen fit and every position, and recompute the word categories. Run `python -B docs/_replay.py kopp1920no551 --check` from the repository root for the marked textual alignment. Its generic folding rules count 57 words (33 exact, 20 marked, 4 unread), one fewer than the 58 lexical slots (5 unresolved) used on this page and in the profile; the 33 literal words are the same in both counts, and the profile and this page use the 58-slot count (56.9%) throughout. For the cut scan and the extended search and controls, use [the portable recipe](RECOVERY.md).

## Transcription doubts

- Row 5, group 4, third letter - read: Q in OOQKT, earlier G - checked: image, decode, transcription. The single bowl and right descender match AOQOT one line below. The g in OPRAG has a lower loop. The two readings agree on the other 367 positions before the terminal stroke, including the four masks. The second reader knew the earlier model and froze the new transcript before seeing the first transcription. [Preferred transcript](ink-rechecked.txt) and [corresponding decryption](decryption-rechecked.txt). The change at fitted cell 218 gives Q at plaintext position 265, inside the unresolved word at 256–270. Both inputs fit the same order. The original scores and discovery replay preserve G.
- Rows 2 and 3, positions 2.1.4 and 3.5.2 - read: ? in both - checked: image, decode, transcription. The x/y and i-like overstrikes project to 31 and 25 in the possible surname ending in BEIKO. Neither sign supports a name.
- Positions 3.9.1 and 6.7.4 - read: ? in both - checked: image, decode, transcription. The overstrikes do not establish the N in the proposed adverb or the proposed preposition at 215.
- Positions 3.5.5 and 4.4.1 - read: two empty typewriter pitches - checked: image, decode, transcription. Both readings confirm the blank after S?ML and before RWAM. No ink establishes the contextually supplied L and R.
- After ANCTZ - read: l or 1 - checked: image, decode, transcription. The stroke matches both the letter in BCAAL and the date numeral. The fitted L at plaintext 373 gives LMEW. The I of IMEW is editorial.
- Missing group - read: five unlocated cells - checked: image, decode, transcription. No physical evidence fixes this cut. The masks project to positions 13, 35, 316, 338 and 360. RAB?TAIA allows работа[я] or a further repair to работала. The five STOP markers and four X signs remain distinct.

[Position map for the first fit](frozen/projection.tsv) · [Image checks](frozen/IMAGE_CHECK.tsv) · [Initial interpretation](frozen/BLIND.md) · [Refit with Q](refit-q.md)

## Remaining gaps

- Five-cell location and terminal convention - blocker: needs-physical-access. A further reception could establish loss placement and whether the final stroke belongs to the body.
- Surname, initial verb and cipher-job wording - blocker: illegible. Overstruck signs leave the name and some wording open. The Q variant leaves the inflection of the job title unresolved.
- Independent clear or repeat witness - blocker: needs-physical-access. Published diplomatic collections and archival descriptions yielded no same-serial clear reading. A Soviet file copy or a period decipherment could settle the unresolved readings. [Prior-art checks](PRIOR_ART.md)

## Escalation

- [x] siblings. Checked the adjacent leaves and related SALAMBO witnesses. PDF page 22 has other numbered wires including 561 and 558. Page 24 starts different traffic including 534 and 532. Neither is another copy of 551.
- [x] clear-pages. The heading, service data and signature identify the message. No clear body appears there or on the adjacent leaves.
- [x] known-keys. Twelve earlier order and input combinations failed to produce a reading.
- [x] print. The search through dated diplomatic materials is recorded in PRIOR_ART.md.
- [x] key-rebuild. Refit the order from the observed groups on the selected layout with both G and Q.
- [x] retry. Rechecked all eight source rows, the four overstrikes, both blank pitches, the end stroke and the 58-slot reading against both projections. Only the still-open job title changes.

## Credit

Andrew Beling, with AI agents, directed the transcription and partial decipherment. Sol high produced the fit and the source work. A separate Sol high reader froze the Russian segmentation and then checked its projection and selected image positions. Daniel Bourdeau and Cyphersolver identified and catalogued this dispatch. The reception form names Swoboda and Wolfówna in service roles. Those names on the form supply no evidence of a period decipherment. Marek Grajek documented the collection, and Michael Peterson described the historical system. Craig Vander Galien and collaborators read separate Kopp witnesses, which contributed comparison orders and example texts. The Stomoniakov work by tttzqw with Gemini 4 Carbon supplied the solver precedent, frozen Russian Wikipedia material and transliteration model. [Prior art and source credits](PRIOR_ART.md)

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [Kopp, Berlin, to Chicherin, Moscow, 23 November 1920](https://www.ww1ciphers.com/m/2764) (his count: deciphered). 61% of his words stand without brackets; our key on our transcription gives 61% letter for letter. State kept (read in part).
