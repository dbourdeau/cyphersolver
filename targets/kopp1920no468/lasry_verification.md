# Verification of George Lasry's reading of 468 (30 December 2026)

George Lasry's ww1ciphers reading of Kopp's radiogram 468 (catalogue 6696, ww1ciphers m/15317) was checked word by
word against our own key output. His text and credit lines are in [ww1ciphers_lasry.md](ww1ciphers_lasry.md). The
rows are in [lasry_verification.tsv](lasry_verification.tsv). The script that rebuilds everything is
[lasry_verification/verify_lasry.py](lasry_verification/verify_lasry.py), the same script as in kopp1920no467.

## What was checked, and with what

- **Transcription.** His 730 positions are identical to our reviewed ink, [wires/468-ink.txt](wires/468-ink.txt).
- **Key.** His read-out order is `6 14 19 22 7 16 23 24 1 3 17 9 26 8 12 20 5 13 18 0 11 10 2 25 4 15 21`. It is
  the inverse of our [wires/468-key.json](wires/468-key.json) with every column number raised by 5 (mod 27).
  Applied literally to our tape, it gives our text with five letters moved at every row end. So it is the same key in
  another numbering, and his words coincide with our output. Only our order and our 729-cell framing were used.
- **Our key output.** The projection is turned back into its tape with our order. The 13 cells where the tape
  differs from the ink by a letter (earlier ink "?" filled in, V written as W, C and Q written as O) are set back to the ink letter,
  and the tape is decrypted again.
- **Unit: words.** A word counts only when every letter of it is in our key output. A repaired or supplied letter
  makes the word a hole. Words are matched after transliteration (в = V/W, ю = W/IU, ь = Q, ц = C/TS, щ = SC,
  я = IA). Words of three letters or fewer count only next to an exact neighbour or in a tight span. Holes for the
  uncovered output use the letter-per-word rate of our full provisional reading (729 letters, 120 words).

## Counts

| Message | Ours before | His claim | His words key-verified | Held as plausible | Rejected | Words read exactly, ours and his together |
| --- | --- | --- | ---: | ---: | ---: | --- |
| 468 (6696) | decoded, not read, not counted; 60 words of our provisional reading are exact | 145 of 145 groups; 121 words in his text | 63 (3 not in our reading) | 58 | 0 | 63 of an estimated 132 (0.477) |

Plausible means a letter repair or a letter he supplied in brackets. Two one-letter words are among them: "с"
(`L` in our output) and "в" (`I`). For example, `NASSEI` is read as нашей, `PILSUDIKOGO` as Пилсуд[с]кого, and
`PRELWMINARNOGO` as прелиминарного. Our own provisional reading makes the same repairs. His new exact words are
борьбою, изменить and one и (`IDEIMIRITOLQKO`, where мира has lost its A; so this и is not certain).
The merged measurement file is
[lasry_verification/6696_reading_verified.md](lasry_verification/6696_reading_verified.md).

## What changed

- outcome.texts: 6696 carries cipher_words, holes and read_share from this measurement. It stays **decoded, not
  read**: about half the words are holes, and the exact words do not read as sentences throughout. No reading_review
  was recorded.
- outcome.class stays "not read". This profile has no outcome.fraction_read, so none was recomputed.
- George Lasry's credit records the verified count, and a verification step was appended to solution.
- His reading was made independently with the same key. It agrees with our projection wherever both are exact.
  That supports the 468 order. The two readings make nearly the same repairs.
