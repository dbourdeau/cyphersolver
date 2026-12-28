# Viktor Kopp to Georgy Chicherin, SALAMBO radiogram 707, 11 December 1920

Status: decoded, not read. 2 of 67 words as received (0.030); counting each transmitted stop as a word (SALAMBO convention), 4 of 69 (0.058).

**Decoded, not read.** Fragments only: work; the country; direct; must receive; a name ending -ovsky. The literal words do not build sentences, so the decryption is shown as decoded, not read (CONTRIBUTING, "From a key to a reading"). 2 words are literal, 4 are restored (each changed letter listed) and 61 are unresolved; restorations and unresolved words count as holes. With restorations, 9% of the word slots carry a reading. [Russian](reading-ru.md) · [English](translation.md) · [Word ledger](evidence/reading.tsv)

## Witness and transcription

Central Military Archive of the Military Historical Bureau, Warsaw, Polish High Command Division II, I.301.8.660 part 6, f. 752, PDF p. 52, lower message. [Scan](https://web.archive.org/web/20200704131729id_/https://wbh.wp.mil.pl/c/pages/atts/2020/6/I_301_8_660_6.pdf#page=52). The form (Poznań to Moscow station, received 14 December 1920) carries first a clear German message of the Austrian prisoner-of-war commission, then `berlin nr 173 97 13/12 ... moskwa nr. 707 vom 11 dezember 1920` with boxed SALAMBO and the spoken `tri piat chetyre nil dva`; the body closes `35402. kopp. ar.`. Both blind readers read 35402 in both places, spoken and written. The indicator's last three digits give the cell count (402), as for every read SALAMBO wire whose layout is known; the first two digits name the key family. The body was transcribed from the scan on 12 Dec 2026 (363 positions in 73 groups after settling; `ciphertext.txt`, groups with page, line and place in `evidence/groups.tsv`). On 22 Dec 2026, before any fit, every line was transcribed again by two blind readers who were told nothing of the content, the key or our transcription, under a rule stamped beforehand: a letter changes only where both blind readers read the same different letter. That changed 13 groups (`evidence/ink-settling.tsv`). The 12 Dec stream is kept by hash in `key.json` (`previous_ciphertext_sha256`).

## Key and replay

The order is the width-26 order of family 35, recovered from Chicherin's SALAMBO dispatch 7950 in our merged target `chicherin1920no7950`. It is held fixed; only the places of letters lost or added in reception are fitted, by annealing and then exhaustive descent, never by the reading. The fit scores 0.141 per cell; the same search under 200 random width-26 orders reaches a mean of -0.042 and at most -0.008 (0 of 200 at or above; z 13.6; `recovery/controls.json`). Four seeds of the fit reach the same placement. `key.json` gives the order (`wire_block_for_each_plain_column_zero_based`), the cell count and the 11 fitted edits. Run `python3 targets/kopp1920no707/replay.py`: it rebuilds the wire, inverts the order, checks `decryption.txt` and the ledger, and prints the count. The solver and model builder are in `recovery/`. The repository's generic replay (`replay.json`, docs/_replay.py) counts on another basis: it folds u/v and i/j and counts each unresolved span as one word.

## Reading

A first reader segmented the projection into the word ledger `evidence/reading.tsv` (L literal, R restored with each changed letter listed, U unresolved, M the separator X, S a transmitted stop). The letters W for ю, H for х, C for ц, Q for ь and J for ж follow the read SALAMBO wires. A second reader, given only the projection, read it blind (`evidence/second-reading.tsv`): it counts 0 literal of 18 words, 3 restored and 15 unresolved; of the first reader's 6 read words, 2 have the same span and the same reading in the second.

## Transcription doubts

- Every letter that a restored word still changes is in `evidence/remaining-letters.tsv`, with page, line, group, letter, its class and the two blind calls; every letter the blind settling changed is in `evidence/ink-settling.tsv`.

## Remaining gaps

- Letters the restored words still change: 5 (`evidence/remaining-letters.tsv`): 2 reception errors (both blind readers, or one where the other gives a third letter, read the letter as transcribed), 1 fitted losses with no letter on the sheet, 0 ambiguous on the scan (the blind calls disagree and one gives the wanted letter), 0 image-limited and 2 length repairs - blocker: needs-physical-access (a second reception of the wire, another Polish intercept copy in I.301.8, a British decrypt, or the outgoing copy in the Soviet foreign ministry archive) for the reception errors and losses; illegible on this scan for the rest.
- Key limit - blocker: needs-physical-access. The reading depends on loss placements that are fitted, not seen; only a second reception of the wire can confirm them.
- Second receptions - blocker: needs-physical-access. Our transcriptions of parts 5, 6 and 7 of I.301.8.660 were searched for the same serial and indicator; no second copy of this wire was found.
- Restored and unresolved words - blocker: illegible. Most holes are Morse reception errors in the Polish copy; the key cannot repair them.

## Escalation

- [x] siblings: the indicator family compared with every read SALAMBO order (22 Dec 2026: 97 held orders on 31 unread wires, each against random orders of its width).
- [x] clear-pages: header and service text checked on the scan by two blind readers; no clear body.
- [x] known-keys: all held SALAMBO orders compared; chicherin1920no7950 applies.
- [x] print: Dokumenty vneshnei politiki SSSR vols. II and III searched for the serial, date and names; no printed text found.
- [x] key-rebuild: `replay.py` reproduces every cell.
- [x] retry: doubtful letters re-read on the scan by two blind readers under a rule fixed in advance (22 Dec 2026).

## Credit

Andrew Beling (ajbeling), with AI agents: transcription (12 Dec 2026), letter settling, fit, reading and translation (22 Dec 2026). Daniel Bourdeau and Cyphersolver catalogued the Warsaw SALAMBO traffic. The Polish radio intelligence clerks of Division II made the intercept copies. The two-digit key-family reading of the indicator follows our earlier transfers and Feng-Yi Wang (agp1p7) in pull requests #2767-#2781. tttzqw's Stomoniakov work supplied the solver precedent and transliteration model. Dokumenty vneshnei politiki SSSR vol. III (Moscow, 1959) supplied the language model.
