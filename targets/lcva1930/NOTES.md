# Lithuanian legation cipher telegrams, 1930

Status: read in part (state left to the maintainers). With the contemporary legation reading sheets (`evidence/period.md`, scans 2–3), 37 of 43 word slots count as read (0.860): Nos. 6 (4/4), 8 (4/4) and 14 (5/5) are 100%, No. 98 reaches 10/11 (0.909, 1 hole), and No. 99 reaches 14/19 (0.737, 5 holes); see "Recount of 30 December 2026". By the dated archive keys alone (`evidence/word-spans.tsv`): 32 of 43 (0.744).

Catalogue 4953 identifies Lithuanian Central State Archives, fonds 671, inventory 1, file 88. It contains 38 cipher copies and four sheets of period readings or attempts. This target documents five Berlin–Moscow copies signed Sidzikauskas and addressed to Baltrušaitis. The unnamed legation decipherers have priority for the readable text. Andrew Beling, with AI agents, links the exact digitized witnesses to the existing catalogue entry and contributes the transcriptions and reproducible comparison. [Archive file](https://eais.archyvai.lt/repo-ext/view/265205891) · [Scan inventory](sources.tsv) · [Write-up](WRITEUP.md).

The printed circular of 29 August 1928 replays Nos. 6, 8 and 14. The clerk labels No. 6 `tikru šifru`, and the replay uses inverse lookup. The marked reverse mode for Nos. 8 and 14 uses direct lookup. The clerk’s later sheet cites the grid dated 30 October 1930, and direct lookup reproduces the partial readings of Nos. 98 and 99, both sent on 9 October. The table used at dispatch remains undetermined. Group g starts at row g in the ten-row cycle. The row advances at every letter and the group count continues over physical line breaks. [Dated tables](keys.tsv) · [Period decipherments](evidence/period.md) · [Replay](replay.py).

The five readings retain 32 exact word forms in 43 minimum word slots. Nos. 6, 8, 14, 98 and 99 have 3/4, 3/4, 4/5, 9/11 and 13/19 respectively. Any supplied letter makes its word a hole. The separate numeric field in No. 8 is excluded. The literal spellings, editorial words, and English translations are filed separately. The headings, addresses and dates are outside the cipher bodies. [Counted spans](evidence/word-spans.tsv).

## Recount of 30 December 2026

Daniel Bourdeau decided in PR #4889 that a cipher word spoilt by the clerk counts as read when it stands in a clear copy or interlinear correction of the same message made at the time, with the strict key-alone count kept beside it. Here the legation reading sheets (`evidence/period.md`, LCVA f. 671 ap. 1 b. 88, scans 2 and 3) give or interlinearly correct five single-word holes across the five telegrams ([clear_words_2026-12-30.tsv](clear_words_2026-12-30.tsv)):
- No. 6: `sirit` -> *šįryt* (scan 2 f. 1: `Grįžau šįryt laiškas seka`).
- No. 8: `zcjeriu` -> *kurjeriu* (scan 2 f. 1 *Papildomai* supplement: `201 - laiškas -urjeriu stirner erledigt -`, with `k` written above the gap).
- No. 14: `kitj` -> *kitą* (scan 2 f. 1: `Be reikalo sutikai kitj laišku -`, with `a` written above `j`).
- No. 98: `kalbejav` -> *kalbėjai* (scan 3 f. 2: `Ar kalBėjav su turkais del popiero fabriko`, with `i` written above final `v`).
- No. 99: `toomet` -> *tuomet* (scan 3 f. 2: `vykstu Kaunan tik tuomet galūtinai nusistatysiu`).

Six slots stay open because the legation reading sheets themselves leave them garbled: No. 98 `vgvuki` (1 slot) and No. 99 `pspchozoauka` (2 slots), `stvf` (1 slot), and `tvrcikelkgaproaingo` (2 slots).

| Telegram | Cipher slots | By the key alone | With period reading sheets (`evidence/period.md`) |
|---|---:|---:|---:|
| No. 6 (29 Jan 1930) | 4 | 3 (0.750, 1 hole) | **4 (1.000, 0 holes)** |
| No. 8 (30/31 Jan 1930) | 4 | 3 (0.750, 1 hole) | **4 (1.000, 0 holes)** |
| No. 14 (31 Jan–6 Feb 1930) | 5 | 4 (0.800, 1 hole) | **5 (1.000, 0 holes)** |
| No. 98 (9 Oct 1930) | 11 | 9 (0.818, 2 holes) | **10 (0.909, 1 hole)** |
| No. 99 (9 Oct 1930) | 19 | 13 (0.684, 6 holes) | **14 (0.737, 5 holes)** |
| **Total (five telegrams)** | **43** | **32 (0.744, 11 holes)** | **37 (0.860, 6 holes)** |

No image was opened for this recount; every mended word is verified against `evidence/word-spans.tsv` and `evidence/period.md` by `python3 targets/lcva1930/recount.py --check`. `replay.py` and `docs/_replay.py lcva1930 --check` stay unchanged and pass. `state` (`read in part`) and `reading_review` are left to the maintainers. No person has checked this recount.

The five-row and continuous-schedule attempts did not provide connected readings on their calibration inputs. One October worker recorded local hashes of its initial replays before consulting the clerk’s sheet. The earlier project inventory and the parallel key comparison had already seen the period readings. The initial No. 98 replay used Y at row 2, column E, as on the 1928 sheet. The shipped October grid uses U there, as on the dated grid and stream A, and includes the initial Y output as a comparison. Later position checks yielded no secure new word. Scan 29 records failed period attempts for 1931 Nos. 44, 64 and 67. The shipped replay makes six fixed-schedule comparisons per copy using the three grids in both directions and yields no connected reading. The B grid is dated October 1931, after all three messages. The smudged No. 67 group remains provisional. These tests are outside the five-text count. [Negative comparisons and calibration](evidence/comparisons.txt) · [1931 ciphertexts](evidence/1931-cipher.tsv).

## Transcription doubts

- 1928 upper row 3 and 1930 row 1, columns B and W - read: j in both cells. The duplicate is visible on the sheets and in typed stream A. An inverted lookup gives ? for nonunique or missing outputs. checked: image, decode.
- 1930 row 2, column E - read: u. The split and complete grids show u, agreeing with typed stream A. The differently ordered 1928 table has y in the corresponding row. checked: image, decode.
- 1928 upper row 4 / 1930 row 7, column C - read: l. The enlarged printed circular and complete grid support the l. checked: image, decode.
- No. 8, indicator - read: 301 on the copy and 201 in the supplement. Both figures are retained in their respective witness files. checked: image, decode.
- No. 98, final singleton - read: l, possibly digit 1. Separately ciphered l gives i, agreeing with the clerk’s typescript. The joined and excluded alternatives are filed. checked: image, decode.
- 1931 No. 67, group 2 - read: nbfdxzczqk provisionally. A smudge affects xzc. checked: image, decode.

## Remaining gaps

- No. 8, telegram indicator (301 on the cipher copy vs. 201 in the supplement) - blocker: too-short. The separate indicators disagree, with no evidence for the cause (outside the counted cipher words).
- No. 98, the garbled ending after *kada* (`vgvuki`, 1 slot) - blocker: too-short. Both witnesses retain a garbled ending, with no secure verb or extent.
- No. 99, the unresolved runs after *Dovas* (`pspchozoauka`, 2 slots) and *galėtum* (`tvrcikelkgaproaingo`, 2 slots) and `stvf` (1 slot) - blocker: too-short. Both the key replay and the period sheet leave these stretches garbled; bounded position checks yielded no secure additional word.

Not gaps under the PR #4889 clear-copy/interlinear rule (recorded in `clear_words_2026-12-30.tsv`): No. 6 *šįryt*, No. 8 *kurjeriu*, No. 14 *kitą*, No. 98 *kalbėjai*, and No. 99 *tuomet*, each supplied or interlinearly corrected on the contemporary legation reading sheets (`evidence/period.md`, scans 2–3). By the dated keys alone they remain holes (32 of 43).

## Escalation

- [x] siblings: The file’s neighboring keys, decipherments and copy references were indexed.
- [x] clear-pages: The period lists and corrections were compared with the cipher copies.
- [x] known-keys: Applied the 1928 and 1930 archive sheets and compared the separate 1931 arrangement.
- [n/a] print: This comparison concerns the filed cipher copies and the contemporary words visible beside them. Publication priority beyond those witnesses remains open.
- [n/a] key-rebuild: The dated tables survive. Their duplicated output cells are retained as documentary evidence.
- [x] retry: Tested the October phase, missing-position and final-type alternatives. No secure extra words emerged.
