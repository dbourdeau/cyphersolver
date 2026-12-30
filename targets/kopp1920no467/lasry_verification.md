# Verification of George Lasry's readings of 467 and 313 (30 December 2026)

George Lasry's ww1ciphers readings of Kopp's radiogram 467 (catalogue 6695, ww1ciphers m/15316) and of Kopp's
dispatch 313 (catalogue 6818, m/15315) were checked word by word against our own key output. His text and credit
lines are in [ww1ciphers_lasry.md](ww1ciphers_lasry.md). The rows are in [lasry_verification.tsv](lasry_verification.tsv).
The script that rebuilds everything is [lasry_verification/verify_lasry.py](lasry_verification/verify_lasry.py).

## What was checked, and with what

- **Transcription.** His groups for 467 (1,003 positions) are identical to our reviewed ink, [wires/467-ink.txt](wires/467-ink.txt).
  His groups for 313 (1,002 positions) are identical to our first tape, [evidence-313/ink/first/6818.txt](evidence-313/ink/first/6818.txt).
  The revised tape differs at two masks. So there are no transcription disagreements.
- **Key.** His read-out order for both messages, `7 17 24 3 4 12 11 22 14 20 23 8 13 16 21 2 9 19 18 1 5 0 6 15 10`,
  is the inverse of our [wires/467-key.json](wires/467-key.json): it is the same key. His frame differs from ours. He
  uses 1,000 cells (25 × 40) for 467 and 993 for 313, where we use 999 and 990 cells. Where the frames disagree, his
  letters are not ours, and only our output counts.
- **Our key output.** The script turns each projection back into its wire tape with our order. Every cell where the
  tape differs from the ink by a letter (31 cells in 467, 2 in 313: earlier ink "?" filled in, V written as W, N/M) is
  set back to the ink letter. The tape is then decrypted again. Our framing (masks and deletions) is kept.
- **Unit: words**, as on the other SALAMBO targets (e.g. chicherin1920no7424): a word counts only when every letter
  of it is in our key output. Repaired or supplied letters make the word a hole. Words are matched after
  transliteration (в = V/W, ю = W/IU, ь = Q, ц = C/TS, щ = SC, я = IA). The comma word ZAPIATAIA and the X markers
  are not counted. A word of three letters or fewer counts only when it touches an exact neighbour or sits in a tight
  span.
- **Size of the holes.** Each stretch of our key output that no exact word covers counts as holes. For 467 it is
  one hole per 6.2 letters. For 313 it is one per 6.31 letters, the letter-per-word rate of our full provisional
  reading (990 letters, 157 words).

## Counts

| Message | Ours before | His claim | His words key-verified | Held as plausible | Rejected | Words read exactly, ours and his together |
| --- | --- | --- | ---: | ---: | ---: | --- |
| 467 (6695) | decoded, not read, not counted; 53 words of our provisional reading are exact | 199 of 199 groups; 97 words in his text | 45 (5 not in our reading) | 52 | 0 | 58 of an estimated 163 (0.356) |
| 313 (6818) | decoded, not read, not counted; 79 words of our provisional reading are exact | 201 of 201 groups; 109 words in his text | 63 (1 not in our reading) | 46 | 0 | 80 of an estimated 164 (0.488) |

- **Plausible** means a letter repair of a garbled group, a letter he supplied in brackets, or a part-word he
  marks as unread. These are the same garbles our provisional readings repair. For example, 313 `ZAKLWCSENNY?M`
  is read as заключенным, and 467 `PILSUDSKI?` as Пилсудски[й].
- **No value of his is contradicted** by our output. One 467 opening, "[…]омерацией" against our "номера", is a
  framing difference and is held as plausible. So is 313 "тем" (`GE?`).
- His only new exact words are these. In 467: правительства, первым, факторы, имея, и. In 313: партии.

The merged measurement files are [lasry_verification/6695_reading_verified.md](lasry_verification/6695_reading_verified.md)
and [lasry_verification/6818_reading_verified.md](lasry_verification/6818_reading_verified.md). Words marked ° in them
come from his reading.

## What changed

- outcome.texts: 6695 and 6818 now carry cipher_words, holes and read_share from this measurement. Both stay
  **decoded, not read**. With nearly every other word a hole, the exact words do not read as sentences throughout,
  so no reading_review was recorded. The connected interpretations, ours and his, depend on letter repairs.
- outcome.class stays "read in part" (from 11115). This profile has no outcome.fraction_read, so none was recomputed.
- George Lasry's credit records the verified counts, and a verification step was appended to solution.
- His reading is an independent second reading with the same order on a different frame of the same transcription.
  It agrees with our projection wherever both are exact. That supports the order. It does not settle the 990-cell
  layout of 313.
