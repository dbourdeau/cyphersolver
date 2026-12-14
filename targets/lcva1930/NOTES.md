# Lithuanian legation cipher telegrams, 1930

Status: read in part.

Catalogue 4953 identifies Lithuanian Central State Archives, fonds 671, inventory 1, file 88. It contains 38 cipher copies and four sheets of period readings or attempts. This target documents five Berlin–Moscow copies signed Sidzikauskas and addressed to Baltrušaitis. The unnamed legation decipherers have priority for the readable text. Andrew Beling, with AI agents, links the exact digitized witnesses to the existing catalogue entry and contributes the transcriptions and reproducible comparison. [Archive file](https://eais.archyvai.lt/repo-ext/view/265205891) · [Scan inventory](sources.tsv) · [Write-up](WRITEUP.md).

The printed circular of 29 August 1928 replays Nos. 6, 8 and 14. The clerk labels No. 6 `tikru šifru`, and the replay uses inverse lookup. The marked reverse mode for Nos. 8 and 14 uses direct lookup. The clerk’s later sheet cites the grid dated 30 October 1930, and direct lookup reproduces the partial readings of Nos. 98 and 99, both sent on 9 October. The table used at dispatch remains undetermined. Group g starts at row g in the ten-row cycle. The row advances at every letter and the group count continues over physical line breaks. [Dated tables](keys.tsv) · [Period decipherments](evidence/period.md) · [Replay](replay.py).

The five readings retain 32 exact word forms in 43 minimum word slots. Nos. 6, 8, 14, 98 and 99 have 3/4, 3/4, 4/5, 9/11 and 13/19 respectively. Any supplied letter makes its word a hole. The separate numeric field in No. 8 is excluded. The literal spellings, editorial words, and English translations are filed separately. The headings, addresses and dates are outside the cipher bodies. [Counted spans](evidence/word-spans.tsv).

The five-row and continuous-schedule attempts did not provide connected readings on their calibration inputs. One October worker recorded local hashes of its initial replays before consulting the clerk’s sheet. The earlier project inventory and the parallel key comparison had already seen the period readings. The initial No. 98 replay used Y at row 2, column E, as on the 1928 sheet. The shipped October grid uses U there, as on the dated grid and stream A, and includes the initial Y output as a comparison. Later position checks yielded no secure new word. Scan 29 records failed period attempts for 1931 Nos. 44, 64 and 67. The shipped replay makes six fixed-schedule comparisons per copy using the three grids in both directions and yields no connected reading. The B grid is dated October 1931, after all three messages. The smudged No. 67 group remains provisional. These tests are outside the five-text count. [Negative comparisons and calibration](evidence/comparisons.txt) · [1931 ciphertexts](evidence/1931-cipher.tsv).

## Transcription doubts

- 1928 upper row 3 and 1930 row 1, columns B and W - read: j in both cells. The duplicate is visible on the sheets and in typed stream A. An inverted lookup gives ? for nonunique or missing outputs. checked: image, decode.
- 1930 row 2, column E - read: u. The split and complete grids show u, agreeing with typed stream A. The differently ordered 1928 table has y in the corresponding row. checked: image, decode.
- 1928 upper row 4 / 1930 row 7, column C - read: l. The enlarged printed circular and complete grid support the l. checked: image, decode.
- No. 8, indicator - read: 301 on the copy and 201 in the supplement. Both figures are retained in their respective witness files. checked: image, decode.
- No. 98, final singleton - read: l, possibly digit 1. Separately ciphered l gives i, agreeing with the clerk’s typescript. The joined and excluded alternatives are filed. checked: image, decode.
- 1931 No. 67, group 2 - read: nbfdxzczqk provisionally. A smudge affects xzc. checked: image, decode.

## Remaining gaps

- No. 6, šįryt - blocker: too-short. One literal letter differs from the period witness. This single occurrence cannot establish why.
- No. 8, kurjeriu and the telegram indicator - blocker: too-short. The restored word comes from the period supplement. The separate indicators 301 and 201 disagree, with no evidence for the cause.
- No. 14, kitj - blocker: too-short. The clerk supplies A above J. The short message provides no independent confirmation of the intended inflection.
- No. 98, kalbėjav and the ending after kada - blocker: too-short. The clerk supplies final I in kalbėjai. Both witnesses retain a garbled ending, with no secure verb or extent.
- No. 99, the runs after Dovas and galėtum, toomet and stvf - blocker: too-short. The short individual stretches supply no secure additional word after the bounded position checks. Tuomet is the clerk’s reading.

## Escalation

- [x] siblings: The file’s neighboring keys, decipherments and copy references were indexed.
- [x] clear-pages: The period lists and corrections were compared with the cipher copies.
- [x] known-keys: Applied the 1928 and 1930 archive sheets and compared the separate 1931 arrangement.
- [n/a] print: This comparison concerns the filed cipher copies and the contemporary words visible beside them. Publication priority beyond those witnesses remains open.
- [n/a] key-rebuild: The dated tables survive. Their duplicated output cells are retained as documentary evidence.
- [x] retry: Tested the October phase, missing-position and final-type alternatives. No secure extra words emerged.
