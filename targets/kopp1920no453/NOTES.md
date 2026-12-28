# Viktor Kopp to Georgy Chicherin, SALAMBO radiogram 453, 6 November 1920

Status: decoded, not read. 3 of 31 words as received (0.097); counting each transmitted stop as a word (SALAMBO convention), 3 of 31 (0.097).

**Decoded, not read.** Fragments only: Moscow; of the Bolsheviks, for the German section; seventh; radio; must come back for work; prisoners. The literal words do not build sentences, so the decryption is shown as decoded, not read (CONTRIBUTING, "From a key to a reading"). 3 words are literal, 13 are restored (each changed letter listed) and 15 are unresolved; restorations and unresolved words count as holes. With restorations, 52% of the word slots carry a reading. [Russian](reading-ru.md) · [English](translation.md) · [Word ledger](evidence/reading.tsv)

The order is Feng-Yi Wang's (agp1p7) order of Kopp 643, on main in `targets/kopp1920no643` (from pull request #2928, added by the maintainers in commit 2b78ce341e9, 24 Dec 2026). The order there is the one used here, unchanged.

## Witness and transcription

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 6, f. 808, PDF p. 108, lower message. [Scan](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=108). The typed form (Nauen to Moscow, received 10 November 1920) carries two Berlin wires; the lower one is `berlin nr. 45. 7. 11. volkskommissar des aeusseren tchitcherin moskau. funkspruch nr. 453 vom 6. november 1920. salambo schest nul odin vosiem schest` (60186) and closes `186.- kopp. ar.`. The upper wire on the same form, Kopp 454 (indicator 23999), is a separate catalogue entry (6697) and is not read. The indicator's last three digits give the cell count (186), as for every read SALAMBO wire whose layout is known; the first two digits name the key family. The body was transcribed from the scan on 12 Dec 2026 (178 positions in 36 groups after settling; `ciphertext.txt`, groups with page, line and place in `evidence/groups.tsv`). On 22 Dec 2026, before any fit, every line was transcribed again by two blind readers who were told nothing of the content, the key or our transcription, under a rule stamped beforehand: a letter changes only where both blind readers read the same different letter. That changed 2 groups (`evidence/ink-settling.tsv`). The 12 Dec stream is kept by hash in `key.json` (`previous_ciphertext_sha256`).

## Key and replay

The order is the width-16 order of family 60, recovered by Feng-Yi Wang (agp1p7) from Kopp's radiogram 643 of 3 December 1920 (indicator 60476) (`targets/kopp1920no643`, from pull request #2928); the order is used here as it stands there. It is held fixed; only the places of letters lost or added in reception are fitted, by annealing and then exhaustive descent, never by the reading. The fit scores 0.279 per cell; the same search under 200 random width-16 orders reaches a mean of -0.096 and at most -0.011 (0 of 200 at or above; z 13.3; `recovery/controls.json`). Four seeds of the fit reach the same placement. `key.json` gives the order (`wire_block_for_each_plain_column_zero_based`), the cell count and the 6 fitted edits. Run `python3 targets/kopp1920no453/replay.py`: it rebuilds the wire, inverts the order, checks `decryption.txt` and the ledger, and prints the count. The solver and model builder are in `recovery/`. The repository's generic replay (`replay.json`, docs/_replay.py) counts on another basis: it folds u/v and i/j and counts each unresolved span as one word.

## Reading

A first reader segmented the projection into the word ledger `evidence/reading.tsv` (L literal, R restored with each changed letter listed, U unresolved, M the separator X, S a transmitted stop). The letters W for ю, H for х, C for ц, Q for ь and J for ж follow the read SALAMBO wires. A second reader, given only the projection, read it blind (`evidence/second-reading.tsv`): it counts 3 literal of 27 words, 11 restored and 13 unresolved; of the first reader's 16 read words, 14 have the same span and the same reading in the second.

## Transcription doubts

- Every letter that a restored word still changes is in `evidence/remaining-letters.tsv`, with page, line, group, letter, its class and the two blind calls; every letter the blind settling changed is in `evidence/ink-settling.tsv`.

## Remaining gaps

- Letters the restored words still change: 15 (`evidence/remaining-letters.tsv`): 8 reception errors (both blind readers, or one where the other gives a third letter, read the letter as transcribed), 3 fitted losses with no letter on the sheet, 0 ambiguous on the scan (the blind calls disagree and one gives the wanted letter), 3 image-limited and 1 length repairs - blocker: needs-physical-access (a second reception of the wire, another Polish intercept copy in I.301.8, a British decrypt, or the outgoing copy in the Soviet foreign ministry archive) for the reception errors and losses; illegible on this scan for the rest.
- Key limit - blocker: needs-physical-access. The reading depends on loss placements that are fitted, not seen; only a second reception of the wire can confirm them.
- Second receptions - blocker: needs-physical-access. Our transcriptions of parts 5, 6 and 7 of I.301.8.660 were searched for the same serial and indicator; no second copy of this wire was found.
- Restored and unresolved words - blocker: illegible. Most holes are Morse reception errors in the Polish copy; the key cannot repair them.

## Escalation

- [x] siblings: the indicator family compared with every read SALAMBO order (22 Dec 2026: 97 held orders on 31 unread wires, each against random orders of its width).
- [x] clear-pages: header and service text checked on the scan by two blind readers; no clear body.
- [x] known-keys: all held SALAMBO orders compared; kopp1920no643 applies.
- [x] print: Dokumenty vneshnei politiki SSSR vols. II and III searched for the serial, date and names; no printed text found.
- [x] key-rebuild: `replay.py` reproduces every cell.
- [x] retry: doubtful letters re-read on the scan by two blind readers under a rule fixed in advance (22 Dec 2026).

## Credit

Andrew Beling (ajbeling), with AI agents: transcription (12 Dec 2026), letter settling, fit, reading and translation (22 Dec 2026). Feng-Yi Wang (agp1p7) recovered the key order (`targets/kopp1920no643`, pull request #2928). Daniel Bourdeau and Cyphersolver catalogued the Warsaw SALAMBO traffic. The Polish radio intelligence clerks of Division II made the intercept copies. The two-digit key-family reading of the indicator follows our earlier transfers and Feng-Yi Wang (agp1p7) in pull requests #2767-#2781. tttzqw's Stomoniakov work supplied the solver precedent and transliteration model. Dokumenty vneshnei politiki SSSR vol. III (Moscow, 1959) supplied the language model.
