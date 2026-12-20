# Viktor Kopp to Georgy Chicherin, SALAMBO dispatch 627, 2 December 1920

**Read in part.** Continuation of a report from Łapiński on Polish politics during the Riga peace talks: the calm course of the negotiations is stressed as a bluff; the parties fight to take the conclusion of peace into their own hands; Sapieha sent his note without the Riga delegation's knowledge and stands nearer the National Democrats and Skulski than Piłsudski; the *Rzeczpospolita* attacks Piłsudski's adventurist policy and presses for a quick peace. The strict count is 64 literal words of 142 lexical slots (45.1%), with 50 restorations and 28 unresolved words counted as holes; with restorations, 80% of the slots carry a reading. [Russian](reading-ru.md) · [English](translation.md) · [Word ledger](evidence/reading.tsv)

## Witness and transcription

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 5, ff. 692-694, PDF pp. 132-134 (Toruń blue 3077). [Scan](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=132). The first form records receipt on 3 December 1920 and gives Berlin service no. 36, w 217, 2/12, Chicherin, Moscow; the formal line gives *funkspruch nr 627*. Boxed SALAMBO and the spoken *piat nul deviat deviat deviat* precede the first group; the close reads `50999 kopp ar`. The 988 written positions (199 groups, 27 masks; ten four-letter groups, one six- and one seven-letter group) were transcribed from the scan on 12 Dec 2026. The transcription is the frozen stream of the 12 Dec 2026 ink pass (`ciphertext.txt`, groups in `evidence/groups.tsv`); on 20 Dec 2026 doubtful letters were settled on the scan by a rule fixed before re-reading (two readers, one blind to every reading; a letter changes only where both read the same different letter), which changed 47 groups (`evidence/ink-settling.tsv`). The 12 Dec stream is kept by hash in `key.json` (`previous_ciphertext_sha256`). A second review on 20 Dec 2026 re-read every letter that still blocked a word, every unreadable letter and 15 control groups on the scan at full resolution (the PDF's embedded 300 dpi image), against exemplar sheets of the same clerk's groups on which all earlier readings agree; a letter changed only where two blind calls agreed, under a rule stamped before reading. It changed 20 letters in this wire (`evidence/letter-review.tsv`) and none in the control groups. This clerk writes g with a looped descender and q with a straight stem crossed by a thin hairline; the earlier passes had read both as g. A blind form reader classified each g/q descender, and a cell became q only where that form and a blind letter reader agreed. The indicator's last three digits give the cell count (999), as for every read SALAMBO wire whose layout is known; the first two digits name the key family.

## Key and replay

Ciphertext-only. A width screen over 12-34 columns (8 annealing runs of 3 million moves per width, then exhaustive placement of the losses) selected width 26 at 0.234 per cell; the next width scored -0.050 and the median -0.090. The same screen on two letter-shuffled copies of the tape (46 runs over all widths) reached at most -0.048. A longer refit from the screen order raised the fit to 0.320.
`key.json` gives the order (`wire_block_for_each_plain_column_zero_based`), the cell count and the 13 fitted edits that map the received stream onto it. Run `python3 targets/kopp1920no627/replay.py`: it rebuilds the wire, inverts the order, checks `decryption.txt` and the ledger, and prints the count. The solver, model builder and screen rows are in `recovery/` (screen.tsv lists every width, real and shuffled).

## Reading

A first reader segmented the projection into the word ledger `evidence/reading.tsv` (L literal, R restored with each changed letter listed, U unresolved, M the separator X, S a transmitted stop). The letters W for ю, H for х, C for ц, Q for ь and J for ж follow the read SALAMBO wires. A second reader, blind to the first, read the same projection (`evidence/second-reading.tsv`): it counts 61 literal of 150 words (40.7%), and of the first reader's 114 read words, 92 have the same span and the same reading in the second.

## Transcription doubts

- Every letter that still blocks a word is in `evidence/remaining-letters.tsv` with its class and the two blind calls; every letter the reviews changed is in `evidence/ink-settling.tsv` and `evidence/letter-review.tsv`.
- s or o (part 5 p. 132, line 6, group 6, letter 3; SOVERSHENNO) - read: o in the stream, s by one blind reader; checked: image (two blind calls disagree), decode; the letter sits under the t-bar of the letter before, which hides whether its top is closed.
- n or m (part 5 p. 132, line 3, group 2, letter 4; SOVERSHENNO) - read: m in the stream, n by one blind reader; checked: image (two blind calls disagree), decode; the count of minims between v and a decides (four: nn; five: nm).
- s or o (part 5 p. 132, line 4, group 1, letter 1; PILSUDSKOMU) - read: s in the stream, o by one blind reader; checked: image (two blind calls disagree), decode; the margin rule crosses the letter.
- q or v (part 5 p. 132, line 8, group 3, letter 2; VVIDU) - read: q in the stream; two readers read v, and the form reader found no descender at this letter; checked: image, decode; left as q because the review rule voided the builder's call on every cell the stream reads g or q.

## Remaining gaps

- Letters the restored words still change: 86 (`evidence/remaining-letters.tsv`, with page, line, group and letter). 55 are reception errors: 45 read on the scan as transcribed by both blind readers and 10 fitted losses with no letter on the sheet - blocker: needs-physical-access (a second reception of the wire, another Polish intercept copy in I.301.8, a British decrypt, or the outgoing copy in the Soviet foreign ministry archive). 15 are image-limited (stroke torn, faint, overwritten, or the group cannot be counted) - blocker: illegible on this scan. 16 are ambiguous on the scan (the two blind calls disagree and one gives the wanted letter); 3 of them would complete a word and are listed under Transcription doubts; the rest sit in words with other blocked letters - blocker: illegible on this scan.
- Placement of the fitted losses - blocker: needs-physical-access. The edits are fitted, not seen; a second reception of the wire would fix them.
- Second receptions - blocker: needs-physical-access. Parts 5, 6 and 7 of I.301.8.660 and part 1 of I.301.8.653 were searched for the same service numbers and for shared runs of letters; no second copy of this wire was found.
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
