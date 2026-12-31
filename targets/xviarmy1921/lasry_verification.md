# Verification of George Lasry's reading of 10642 (30 December 2026)

Checked: his reading of 10642 (ww1ciphers m/15053, copied in `ww1ciphers_lasry.md`) against our transcription
(`texts/10642/tape.txt`), the curated key (`key.json`) run through `cipher.py` (division stream, restart after field 7)
as in `texts/10642/decode.tsv`, our word count (`words.tsv`) and the pair values across all fifteen decodes.

- Transcription: his 64 groups match ours except group 10, his `351348` for our `391348` (and `225::` for our
  `225??`). Group 10 falls in the unread run after the restart (slots 19-24); neither form reads there. Ours is used.
- Every word he reads beyond ours carries a bracketed letter, and in each case the key reads that pair as another letter
  at every occurrence in the corpus (e.g. 36 = п in `купюры` of this same wire, against his `про[ш]у`). These are
  letter corrections (clerk slips or misreadings), not values of our key, and no clear copy or parallel gives the words.
  Most are the same words we already hold as `[?…]`.
- Two single letters he keeps outside brackets (`в` after `казна[ч]еиства`, `и` before `обмен`) are key-given, but they
  stand next to unread runs, so the word boundaries are guesses: plausible.

| message | ours before | his claim | verified |
|---|---|---|---|
| 10642 | 9 of 25 words (literal) | 30 of 33 words (3 gaps) | 0 |

Nothing raises the count: 10642 stays "decoded, not read" at 9/25, and `fraction_read` stays 359/453 (0.792494).
Rows in `lasry_verification.tsv` (11 rows, all plausible).
