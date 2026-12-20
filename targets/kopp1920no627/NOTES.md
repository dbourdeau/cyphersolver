# Viktor Kopp to Georgy Chicherin, SALAMBO dispatch 627, 2 December 1920

**Read in part.** Continuation of a report from Łapiński on Polish politics during the Riga peace talks: the calm course of the negotiations is stressed as a bluff; the parties fight to take the conclusion of peace into their own hands; Sapieha sent his note without the Riga delegation's knowledge and stands nearer the National Democrats and Skulski than Piłsudski; the *Rzeczpospolita* attacks Piłsudski's adventurist policy and presses for a quick peace. The strict count is 49 literal words of 142 lexical slots (34.5%), with 65 restorations and 28 unresolved words counted as holes; with restorations, 80% of the slots carry a reading. [Russian](reading-ru.md) · [English](translation.md) · [Word ledger](evidence/reading.tsv)

## Witness and transcription

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 5, ff. 692-694, PDF pp. 132-134 (Toruń blue 3077). [Scan](https://web.archive.org/web/20200703135346id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_5.pdf#page=132). The first form records receipt on 3 December 1920 and gives Berlin service no. 36, w 217, 2/12, Chicherin, Moscow; the formal line gives *funkspruch nr 627*. Boxed SALAMBO and the spoken *piat nul deviat deviat deviat* precede the first group; the close reads `50999 kopp ar`. The 988 written positions (199 groups, 27 masks; ten four-letter groups, one six- and one seven-letter group) were transcribed from the scan on 12 Dec 2026. The transcription is the frozen stream of the 12 Dec 2026 ink pass (`ciphertext.txt`, groups in `evidence/groups.tsv`); it was not changed for this reading. The indicator's last three digits give the cell count (999), as for every read SALAMBO wire whose layout is known; the first two digits name the key family.

## Key and replay

Ciphertext-only. A width screen over 12-34 columns (8 annealing runs of 3 million moves per width, then exhaustive placement of the losses) selected width 26 at 0.234 per cell; the next width scored -0.050 and the median -0.090. The same screen on two letter-shuffled copies of the tape (46 runs over all widths) reached at most -0.048. A longer refit from the screen order raised the fit to 0.320.
`key.json` gives the order (`wire_block_for_each_plain_column_zero_based`), the cell count and the 13 fitted edits that map the received stream onto it. Run `python3 targets/kopp1920no627/replay.py`: it rebuilds the wire, inverts the order, checks `decryption.txt` and the ledger, and prints the count. The solver, model builder and screen rows are in `recovery/` (screen.tsv lists every width, real and shuffled).

## Reading

A first reader segmented the projection into the word ledger `evidence/reading.tsv` (L literal, R restored with each changed letter listed, U unresolved, M the separator X, S a transmitted stop). The letters W for ю, H for х, C for ц, Q for ь and J for ж follow the read SALAMBO wires. A second reader, blind to the first, read the same projection (`evidence/second-reading.tsv`): it counts 61 literal of 150 words (40.7%), and of the first reader's 114 read words, 92 have the same span and the same reading in the second.

## Remaining gaps

- Placement of the fitted losses - blocker: needs-physical-access. The edits are fitted, not seen; a second reception of the wire would fix them.
- Restored and unresolved words - blocker: illegible. Most holes are Morse reception errors in the Polish copy; the key cannot repair them.
- Proper names left unread - blocker: needs-physical-access (a Soviet file copy or printed edition of this wire).

## Escalation

- [x] siblings: indicator families compared with every read SALAMBO order (see recovery/screen.tsv and the family test above).
- [x] clear-pages: header and service text checked in the ink pass; no clear body.
- [x] known-keys: all held SALAMBO orders of the same width compared; none applies (the order is new).
- [x] print: Dokumenty vneshnei politiki SSSR vol. III searched for the serial, date and names; no printed text found.
- [x] key-rebuild: `replay.py` reproduces every cell.
- [ ] retry: no new image check of doubtful letters was made for this reading.

## Credit

Andrew Beling (ajbeling), with AI agents: transcription (12 Dec 2026), key recovery, reading and translation (20 Dec 2026). Daniel Bourdeau and Cyphersolver catalogued the Warsaw SALAMBO traffic. The Polish radio intelligence clerks of Division II made the intercept copies. The two-digit key-family reading of the indicator follows the families shown by our earlier transfers (41, 46, 36) and by Feng-Yi Wang (agp1p7) in pull requests #2767-#2781. Model checks: Claude Opus 5.5 (fit, first reading and a separate blind second reading); the 12 Dec transcription by GPT-6.2 Sol.
