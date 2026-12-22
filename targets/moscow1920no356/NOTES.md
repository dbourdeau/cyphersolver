# Moscow to Viktor Kopp, SALAMBO radiogram no. 356, 19 November 1920 (Lozovsky, Lentsman and Lezhava paragraphs)

Status: read in part. 35 of 61 words as received (0.574); the rest needs a second reception of the wire.

**Read in part.** Three paragraphs: Lozovsky asks for the manuscript of his book on the trade unions and the October revolution to be fetched from a Petrograd publisher and sent to him, not printed in Germany; Lentsman asks Eiduk to wire how a summons stands (no. 187); Lezhava tells Kopp to remove two engineers from all work at once. 35 of 61 words are literal (57.4%); the wire has no transmitted stops, so the SALAMBO count with stops as words is the same. 20 restorations and 6 unresolved words count as holes; with restorations, 90% of the slots carry a reading. [Russian](reading-ru.md) · [English](translation.md) · [Word ledger](evidence/reading.tsv)

## Witness and transcription

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 5, f. 683, PDF p. 123. [Scan](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=123). The radio header gives relay 323 W96, 20.11 0035, Berlin, Kopp, *Nummer 356*; the footer gives 19 November. Boxed SALAMBO precedes the spoken *dva dva tri vosem piat* (22385), repeated after the last group. 375 positions in 75 five-letter groups, three masked, transcribed from the scan on 12 Dec 2026. The transcription is the frozen stream of the 12 Dec 2026 ink pass (`ciphertext.txt`, groups in `evidence/groups.tsv`); on 20 Dec 2026 doubtful letters were settled on the scan by a rule fixed before re-reading (two readers, one blind to every reading; a letter changes only where both read the same different letter), which changed 6 groups (`evidence/ink-settling.tsv`). The 12 Dec stream is kept by hash in `key.json` (`previous_ciphertext_sha256`). A second review on 20 Dec 2026 re-read every letter that still blocked a word, every unreadable letter and 15 control groups on the scan at full resolution (the PDF's embedded 300 dpi image), against exemplar sheets of the same clerk's groups on which all earlier readings agree; a letter changed only where two blind calls agreed, under a rule stamped before reading. It changed 1 letter in this wire (`evidence/letter-review.tsv`) and none in the control groups. The builder's own calls were written after the blind readers' files existed, so their blindness rests on the builder's own record and cannot be confirmed from the files; every change also had a blind second call. One g became q where a blind letter reader and a blind form reader agreed on a straight descender. The indicator's last three digits give the cell count (385), as for every read SALAMBO wire whose layout is known; the first two digits name the key family.

## Key and replay

Ciphertext-only. A width screen over 12-34 columns (8 annealing runs of 3 million moves per width, then exhaustive placement of the losses) selected width 27 at 0.264 per cell; the next width scored 0.135 and the median 0.040. The same screen on two letter-shuffled copies of the tape (46 runs over all widths) reached at most 0.135. A longer refit from the screen order raised the fit to 0.355.
`key.json` gives the order (`wire_block_for_each_plain_column_zero_based`), the cell count and the 2 fitted edits that map the received stream onto it. Run `python3 targets/moscow1920no356/replay.py`: it rebuilds the wire, inverts the order, checks `decryption.txt` and the ledger, and prints the count. The solver, model builder and screen rows are in `recovery/` (screen.tsv lists every width, real and shuffled). The repository's generic replay (`replay.json`, docs/_replay.py) counts on another basis: it counts each unresolved span as one word (5 spans for 6 hole words).

## Reading

A first reader segmented the projection into the word ledger `evidence/reading.tsv` (L literal, R restored with each changed letter listed, U unresolved, M the separator X, S a transmitted stop). The letters W for ю, H for х, C for ц, Q for ь and J for ж follow the read SALAMBO wires. A second reader, blind to the first, read the same projection (`evidence/second-reading.tsv`): it counts 35 literal of 61 words (57.4%), and of the first reader's 55 read words, 51 have the same span and the same reading in the second.

## Transcription doubts

- The 24 letters that the restored words still change - read: as listed one by one in `evidence/remaining-letters.tsv`; checked: image, decode, transcription; each row has its class and the two blind calls (a fitted loss has no letter on the sheet to check). Every letter the reviews changed is in `evidence/ink-settling.tsv` and `evidence/letter-review.tsv`.

## Remaining gaps

- Letters the restored words still change: 24 (`evidence/remaining-letters.tsv`, with page, line, group and letter). 24 are reception errors: 14 read on the scan as transcribed by both blind readers and 10 fitted losses with no letter on the sheet - blocker: needs-physical-access (a second reception of the wire, another Polish intercept copy in I.301.8, a British decrypt, or the outgoing copy in the Soviet foreign ministry archive).
- Key limit - blocker: needs-physical-access. Scored without the fitted losses (the received stream padded to the cell count), the order scores at the level of random orders (independent check: -2.46 per four-gram against a mean of -2.68 and a best of -2.37 over 2,000 random orders). The reading therefore depends on loss placements that are fitted, not seen; only a second reception of the wire can confirm them.
- Second receptions - blocker: needs-physical-access. Our transcriptions and service-number index of parts 5, 6 and 7 of I.301.8.660 and part 1 of I.301.8.653 were searched for the same service numbers and for shared runs of letters; no second copy of this wire was found.
- Restored and unresolved words - blocker: illegible. Most holes are Morse reception errors in the Polish copy; the key cannot repair them.
- Proper names left unread - blocker: needs-physical-access (a Soviet file copy or printed edition of this wire).

## Escalation

- [x] siblings: indicator families compared with every read SALAMBO order (see recovery/screen.tsv and the family test above).
- [x] clear-pages: header and service text checked in the ink pass; no clear body.
- [x] known-keys: all held SALAMBO orders of the same width compared; none applies (the order is new).
- [x] print: Dokumenty vneshnei politiki SSSR vol. III searched for the serial, date and names; no printed text found.
- [x] key-rebuild: `replay.py` reproduces every cell.
- [x] retry: doubtful letters re-read on the scan twice under rules fixed in advance (20 Dec 2026), the second time at full resolution against exemplar sheets with two blind calls; what remains is listed by cause in the remaining gaps.

## Credit

Andrew Beling (ajbeling), with AI agents: transcription (12 Dec 2026), key recovery, reading and translation (20 Dec 2026). Daniel Bourdeau and Cyphersolver catalogued the Warsaw SALAMBO traffic. The Polish radio intelligence clerks of Division II made the intercept copies. The two-digit key-family reading of the indicator follows the families shown by our earlier transfers (41, 46, 36) and by Feng-Yi Wang (agp1p7) in pull requests #2767-#2781. Model checks: Claude Opus 5.5 (fit, first reading and a separate blind second reading); the 12 Dec transcription by GPT-6.2 Sol. Craig Vander Galien and collaborators read other Kopp wires (pull request #1890), and tttzqw's Stomoniakov work supplied the solver precedent and transliteration model. Dokumenty vneshnei politiki SSSR vol. III (Moscow, 1959) supplied the language model and was searched for this text. Letter review (20 Dec 2026): Claude Opus 5.5 as builder and three separate blind Claude Opus 5.5 readers (two letter readers and one descender-form reader).
