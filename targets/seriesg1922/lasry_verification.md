# Verification of George Lasry's readings, seriesg1922 (30 December 2026)

Checked: his readings of 6959, 6960, 6962 and 6963 (ww1ciphers m/2448, 2449, 2450, 2451; ww1ciphers_lasry.md),
word by word, against our transcription (frozen/<doc>.txt) deciphered with Craig Vander Galien's Series G square
(frozen/key.json, applied by replay.py). His reading was aligned letter by letter (global alignment, his bracketed
gaps free) with our full deciphered stream. A word of his is **key-verified** when every letter is our deciphered
letter at that place, contiguous within one counted stream, with no divider (э) or unreadable group inside, not
overlapping one of our exact words; one- and two-letter words also need a read neighbour joined to them. Words he
marks [?] are plausible only. His digits were never used: where his transcription differs from ours, our letters
decide, and the word is not counted. Words in the rows left out of our count (6960 p. 81 rows 1-7, 6962 p. 106 rows
1-2) are not counted, as before.

Rows: lasry_verification.tsv (one per word he reads that our count did not: position in our stream, groups, our
letters, his word, verdict, basis). Counted words: telegrams/<doc>/lasry_words.tsv. Merged readings:
telegrams/<doc>/reading_lasry.md, English in translation_lasry.md.

| Telegram | Ours before (words read) | His claim | Of his words: already ours / verified / plausible / not counted | Ours after |
|---|---|---|---|---|
| 6959 | 119 of 252 (0.472) | 363 of 374 groups, 2 gaps | 116 / 34 / 0 / 64 | 153 of 243 (0.630) |
| 6960 | 38 of 117 (0.325) | 217 of 231 groups, 2 gaps | 36 / 7 / 2 / 116 | 45 of 117 (0.385) |
| 6962 | 165 of 391 (0.422) | 591 of 653 groups, 7 gaps | 162 / 61 / 8 / 92 | 226 of 412 (0.549) |
| 6963 | 15 of 54 (0.278) | 69 of 73 groups, 6 gaps | 14 / 5 / 1 / 14 | 20 of 54 (0.370) |

Cipher words and holes are measured by replay.py (holes depend on the runs of unread letters, so totals move).
Target: 337 of 814 (0.414) -> 444 of 826 (0.538). Not counted (286): 218 where our letters differ from his (mostly
his digits differ from our transcription; a re-collation against the scans could recover many), 36 in the excluded
rows, 18 bracketed restorations, 14 with a divider or extra letters inside or crossing an excluded row. No new code
values arise: the square gives every pair, so no consistency or clear-text verdicts apply.
