# Georgy Chicherin to Viktor Kopp, SALAMBO dispatch 10422, 8 December 1920 (Armenia)

Status: attempted, open. Decoded with the family-12 order of dispatch 360; 16 of 77 words (0.208), not a reading.

**Decoded, not read.** On the Sovietisation of Armenia: Moscow regards it with reserve before an accomplished fact; part of the Dashnaks with Dro at their head went over to Soviet power; a revolutionary committee; the Armenian peasants themselves; detachments of communists. 16 of 77 words are literal (20.8%); the wire has no transmitted stops, so the SALAMBO count with stops as words is the same. 15 restorations and 46 unresolved words count as holes; with restorations, 40% of the slots carry a reading. [Russian](reading-ru.md) · [English](translation.md) · [Word ledger](evidence/reading.tsv)

The literal words do not yet build sentences: most sentences have holes, so the decryption is shown as decoded, not read (CONTRIBUTING, "From a key to a reading"). The Russian and English pages give the fragments with every restoration marked.

## Witness and transcription

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 5, f. 700, PDF p. 140 lower, and part 6, f. 701, PDF p. 1 (Toruń blue 4076). [Scan](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=140). The first header gives Moscow relay 129 W112, Kopp at Berlin, Lützowufer 1, radio number 439 and boxed SALAMBO; the spoken 12463 matches the close. The second leaf, marked *ciąg dalszy*, closes 8 December 1920, no. 10422, Tchitcherin. 447 positions in 90 groups, seven masked, transcribed from both scans on 12 Dec 2026. The transcription is the frozen stream of the 12 Dec 2026 ink pass (`ciphertext.txt`, groups in `evidence/groups.tsv`); on 20 Dec 2026 doubtful letters were settled on the scan by a rule fixed before re-reading (two readers, one blind to every reading; a letter changes only where both read the same different letter), which changed 11 groups (`evidence/ink-settling.tsv`). The 12 Dec stream is kept by hash in `key.json` (`previous_ciphertext_sha256`). A second review on 20 Dec 2026 re-read every letter that still blocked a word, every unreadable letter and 15 control groups on the scan at full resolution (the PDF's embedded 300 dpi image), against exemplar sheets of the same clerk's groups on which all earlier readings agree; a letter changed only where two blind calls agreed, under a rule stamped before reading. It changed 8 letters in this wire (`evidence/letter-review.tsv`) and none in the control groups. The builder's own calls were written after the blind readers' files existed, so their blindness rests on his record and cannot be confirmed from the files; every change also had a blind second call. This clerk writes g with a looped descender and q with a straight stem crossed by a thin hairline; the earlier passes had read both as g. A blind form reader classified each g/q descender, and a cell became q only where that form and a blind letter reader agreed. The indicator's last three digits give the cell count (463), as for every read SALAMBO wire whose layout is known; the first two digits name the key family.

## Key and replay

The order is the width-24 SALAMBO order of family 12, recovered from Chicherin's dispatch 360 (catalogue 6908, indicator 12620) in our merged target `chicherin1920no360` and already applied there to Kopp 711 (12364). Held fixed, with only the reception losses fitted, it gives 4076 a score of 0.291 per cell; the same fit under 40 random width-24 orders reaches at most -0.141 (0 of 40 at or above). A free ciphertext-only width screen (12-34 columns, 8 x 3 million annealing moves per width) also selected width 24 (0.244; next width 0.109). A joint refit of the order on the 360 wire and this tape left the order unchanged.
`key.json` gives the order (`wire_block_for_each_plain_column_zero_based`), the cell count and the 6 fitted edits that map the received stream onto it. Run `python3 targets/chicherin1920no10422/replay.py`: it rebuilds the wire, inverts the order, checks `decryption.txt` and the ledger, and prints the count. The solver, model builder and screen rows are in `recovery/` (screen.tsv lists every width, real and shuffled). The repository's generic replay (`replay.json`, docs/_replay.py) counts on another basis: it folds u/v and i/j (one restored word then matches) and counts each unresolved span as one word.

## Reading

A first reader segmented the projection into the word ledger `evidence/reading.tsv` (L literal, R restored with each changed letter listed, U unresolved, M the separator X, S a transmitted stop). The letters W for ю, H for х, C for ц, Q for ь and J for ж follow the read SALAMBO wires. A second reader, blind to the first, read the same projection (`evidence/second-reading.tsv`): it counts 23 literal of 80 words (28.7%), and of the first reader's 31 read words, 20 have the same span and the same reading in the second.

## Transcription doubts

- Every letter that still blocks a word is in `evidence/remaining-letters.tsv` with its class and the two blind calls; every letter the reviews changed is in `evidence/ink-settling.tsv` and `evidence/letter-review.tsv`.

## Remaining gaps

- Letters the restored words still change: 24 (`evidence/remaining-letters.tsv`, with page, line, group and letter). 20 are reception errors: 15 read on the scan as transcribed by both blind readers and 5 fitted losses with no letter on the sheet - blocker: needs-physical-access (a second reception of the wire, another Polish intercept copy in I.301.8, a British decrypt, or the outgoing copy in the Soviet foreign ministry archive). 3 are image-limited (stroke torn, faint, overwritten, or the group cannot be counted) - blocker: illegible on this scan. 1 is ambiguous on the scan (the two blind calls disagree); each sits in a word with other blocked letters, so settling it alone would not complete a word - blocker: illegible on this scan.
- Key limit - blocker: needs-physical-access. Scored without the fitted losses (the received stream padded to the cell count), the order scores at the level of random orders (independent check: -2.29 per four-gram against a mean of -2.57 and a best of -2.30 over 2,000 random orders). The reading therefore depends on loss placements that are fitted, not seen; only a second reception of the wire can confirm them.
- Second receptions - blocker: needs-physical-access. Our transcriptions and service-number index of parts 5, 6 and 7 of I.301.8.660 and part 1 of I.301.8.653 were searched for the same service numbers and for shared runs of letters; no second copy of this wire was found.
- Restored and unresolved words - blocker: illegible. Most holes are Morse reception errors in the Polish copy; the key cannot repair them.
- Proper names left unread - blocker: needs-physical-access (a Soviet file copy or printed edition of this wire).
- Misaligned stretches in the first third and the middle - blocker: needs-physical-access. No second copy of 10422 was found in the parts searched.

## Escalation

- [x] siblings: indicator families compared with every read SALAMBO order (see recovery/screen.tsv and the family test above).
- [x] clear-pages: header and service text checked in the ink pass; no clear body.
- [x] known-keys: all held SALAMBO orders of the same width compared; family 12 order applies.
- [x] print: Dokumenty vneshnei politiki SSSR vol. III searched for the serial, date and names; no printed text found.
- [x] key-rebuild: `replay.py` reproduces every cell.
- [x] retry: doubtful letters re-read on the scan twice under rules fixed in advance (20 Dec 2026), the second time at full resolution against exemplar sheets with two blind calls; what remains is listed by cause in the remaining gaps.

## Credit

Andrew Beling (ajbeling), with AI agents: transcription (12 Dec 2026), key recovery, reading and translation (20 Dec 2026). Daniel Bourdeau and Cyphersolver catalogued the Warsaw SALAMBO traffic. The Polish radio intelligence clerks of Division II made the intercept copies. The two-digit key-family reading of the indicator follows the families shown by our earlier transfers (41, 46, 36) and by Feng-Yi Wang (agp1p7) in pull requests #2767-#2781. Model checks: Claude Opus 5.5 (fit, first reading and a separate blind second reading); the 12 Dec transcription by GPT-6.2 Sol. Craig Vander Galien and collaborators read other Kopp wires (pull request #1890), and tttzqw's Stomoniakov work supplied the solver precedent and transliteration model. Dokumenty vneshnei politiki SSSR vol. III (Moscow, 1959) supplied the language model and was searched for this text. Letter review (20 Dec 2026): Claude Opus 5.5 as builder and three separate blind Claude Opus 5.5 readers (two letter readers and one descender-form reader).

## Readings on ww1ciphers.com, from George Lasry's requests of 2 January 2027

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2027-01-02/measure27.py`.

- [Chicherin, Moscow, to Kopp, Berlin, 8 December 1920](https://www.ww1ciphers.com/m/2741). 43% of the words of his text stand without brackets. Our own key on our own transcription gives 27% letter for letter. State kept.
