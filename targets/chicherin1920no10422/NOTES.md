# Georgy Chicherin to Viktor Kopp, SALAMBO dispatch 10422, 8 December 1920 (Armenia)

**Read in part.** On the Sovietisation of Armenia: Moscow regards it with reserve before an accomplished fact; part of the Dashnaks with Dro at their head went over to Soviet power; a revolutionary committee; the Armenian peasants themselves; detachments of communists. Read in part. The strict count is 15 literal words of 77 lexical slots (19.5%), with 16 restorations and 46 unresolved words counted as holes; with restorations, 40% of the slots carry a reading. [Russian](reading-ru.md) · [English](translation.md) · [Word ledger](evidence/reading.tsv)

## Witness and transcription

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 5, f. 700, PDF p. 140 lower, and part 6, f. 701, PDF p. 1 (Toruń blue 4076). [Scan](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=140). The first header gives Moscow relay 129 W112, Kopp at Berlin, Lützowufer 1, radio number 439 and boxed SALAMBO; the spoken 12463 matches the close. The second leaf, marked *ciąg dalszy*, closes 8 December 1920, no. 10422, Tchitcherin. 447 positions in 90 groups, seven masked, transcribed from both scans on 12 Dec 2026. The transcription is the frozen stream of the 12 Dec 2026 ink pass (`ciphertext.txt`, groups in `evidence/groups.tsv`); on 20 Dec 2026 doubtful letters were settled on the scan by a rule fixed before re-reading (two readers, one blind to every reading; a letter changes only where both read the same different letter), which changed 11 groups (`evidence/ink-settling.tsv`). The 12 Dec stream is kept by hash in `key.json` (`previous_ciphertext_sha256`). The indicator's last three digits give the cell count (463), as for every read SALAMBO wire whose layout is known; the first two digits name the key family.

## Key and replay

The order is the width-24 SALAMBO order of family 12, recovered from Chicherin's dispatch 360 (catalogue 6908, indicator 12620) in our merged target `chicherin1920no360` and already applied there to Kopp 711 (12364). Held fixed, with only the reception losses fitted, it gives 4076 a score of 0.291 per cell; the same fit under 40 random width-24 orders reaches at most -0.141 (0 of 40 at or above). A free ciphertext-only width screen (12-34 columns, 8 x 3 million annealing moves per width) also selected width 24 (0.244; next width 0.109). A joint refit of the order on the 360 wire and this tape left the order unchanged.
`key.json` gives the order (`wire_block_for_each_plain_column_zero_based`), the cell count and the 6 fitted edits that map the received stream onto it. Run `python3 targets/chicherin1920no10422/replay.py`: it rebuilds the wire, inverts the order, checks `decryption.txt` and the ledger, and prints the count. The solver, model builder and screen rows are in `recovery/` (screen.tsv lists every width, real and shuffled).

## Reading

A first reader segmented the projection into the word ledger `evidence/reading.tsv` (L literal, R restored with each changed letter listed, U unresolved, M the separator X, S a transmitted stop). The letters W for ю, H for х, C for ц, Q for ь and J for ж follow the read SALAMBO wires. A second reader, blind to the first, read the same projection (`evidence/second-reading.tsv`): it counts 23 literal of 80 words (28.7%), and of the first reader's 31 read words, 20 have the same span and the same reading in the second.

## Remaining gaps

- Letters the restored words still change after the 20 Dec ink settling: 25. 15 read on the scan as transcribed (errors in the Polish reception or copy) - blocker: needs-physical-access (a second reception or the Soviet file copy); 5 ambiguous or unreadable to the two readers - blocker: illegible on this scan; 0 where both readers agree on a letter the reading does not use (in hand A chiefly the clerk's q, which both readers saw as g) - blocker: illegible (letter form of this clerk); 5 in fitted losses with no letter on the sheet - blocker: needs-physical-access. Cell list: `evidence/ink-settling.tsv` and the work folder output/salambo_break2_2026-12-20/blockers_chicherin1920no10422.tsv.
- Placement of the fitted losses - blocker: needs-physical-access. The edits are fitted, not seen; a second reception of the wire would fix them.
- Restored and unresolved words - blocker: illegible. Most holes are Morse reception errors in the Polish copy; the key cannot repair them.
- Proper names left unread - blocker: needs-physical-access (a Soviet file copy or printed edition of this wire).
- Misaligned stretches in the first third and the middle - blocker: needs-physical-access. A second copy of 10422 has not been found in the examined pages.

## Escalation

- [x] siblings: indicator families compared with every read SALAMBO order (see recovery/screen.tsv and the family test above).
- [x] clear-pages: header and service text checked in the ink pass; no clear body.
- [x] known-keys: all held SALAMBO orders of the same width compared; family 12 order applies.
- [x] print: Dokumenty vneshnei politiki SSSR vol. III searched for the serial, date and names; no printed text found.
- [x] key-rebuild: `replay.py` reproduces every cell.
- [x] retry: doubtful letters re-read on the scan by two readers under a rule fixed in advance (20 Dec 2026); remaining doubts are listed by cause in the remaining gaps.

## Credit

Andrew Beling (ajbeling), with AI agents: transcription (12 Dec 2026), key recovery, reading and translation (20 Dec 2026). Daniel Bourdeau and Cyphersolver catalogued the Warsaw SALAMBO traffic. The Polish radio intelligence clerks of Division II made the intercept copies. The two-digit key-family reading of the indicator follows the families shown by our earlier transfers (41, 46, 36) and by Feng-Yi Wang (agp1p7) in pull requests #2767-#2781. Model checks: Claude Opus 5.5 (fit, first reading and a separate blind second reading); the 12 Dec transcription by GPT-6.2 Sol.
