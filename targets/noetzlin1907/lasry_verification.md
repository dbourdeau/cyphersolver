# Verification of George Lasry's readings, noetzlin1907 (30 December 2026)

Checked: his two messages of the list of 30 Dec 2026, telegram 204 of 21 May 1907 (ww1ciphers.com/m/4278) and catalogue 10773 of 15 Dec 1903 (m/4242), against our transcriptions (transcription_1907.txt; telegrams_1900_1903/noetzlin_1900_1903_verified.json) and every key and list in this folder: key_1908.tsv, telegrams_1904/key_1904.tsv, telegrams_1904/lists_1907.txt. His transcription of both telegrams is the same as ours.

Rule used: a value is verified only if a key or period list of this folder gives it for the code word. For four words of telegram 204 that needs a one-letter correction of a Morse kind (f/l twice, g/q, c/p); they are counted, and marked so in lasry_verification.tsv. Values with no key entry and one occurrence are "plausible" and not counted: alphabetical interpolation failed its pre-registered test on these telegrams (0.093 against a 0.85 bar, telegrams_1900_1903/README.md).

| message | ours before | his claim | verified | plausible |
|---|---|---|---|---|
| telegram 204 (1907) | 18 of 29 | 27 of 29 | +5 (dofman, defire, giques, clumer by key after a one-letter correction; ressortir from the 1907 lists) = 23 of 29 | 4 (goche, cabitals, campanile, anemometre) |
| catalogue 10773 (1903) | 3 of 5 | 4 of 5 | 0 | 1 (accoler = acheter) |

Seven of his other values in 204 are the key values we already had, in a shorter form (suis, mêmes, comptais, côté, sérieux, je vous prie, ma lettre); nothing changed there.

fraction_read (code words of the seven 1907 telegrams with a value): 234 of 335 (0.699) -> 239 of 335 (0.713). Class stays "not read"; the 1907 text stays "decoded, not read". Merged decoding of 204: reading_204_lasry.md.
