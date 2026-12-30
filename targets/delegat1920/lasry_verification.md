# Verification of George Lasry's reading of 10643 (30 December 2026)

Checked: his reading of 10643 (ww1ciphers m/15046, copied in `ww1ciphers_lasry.md`) against our transcription
(`texts/10643/tape.txt`), the curated key (`key.json` "curated", `key_curated.tsv`) run through `cipher.py`
(offset 444) as in `texts/10643/decode.tsv`, and our word count (`words.tsv`).

- Transcription: his 129 groups are ours, group for group (primary witness).
- Reading: his Russian text is our `texts/10643/ru.txt` word for word, with the same `[?…]` restorations, except one
  word: he prints `происходящую` without our `[?…]`. His "1 gap in 74 words" counts the bracketed restorations as read;
  his own text marks them as uncertain.
- `происходящую` (slots 216-227, mechanical `происходя?ую`) needs pair 24 = щ. Pair 24 is not in the curated key; its
  only other occurrence in the corpus is U136 `обра?ите` (`[?обратите]`), where т is expected. One-off value, no second
  support: plausible, not verified.
- The other 23 hole words he counts: same restoration as ours, bracketed in both; plausible. (The superseded
  automatic table gives 39 = а and so `генерала`; the curated table dropped 39, and it was not reinstated here.)

| message | ours before | his claim | verified |
|---|---|---|---|
| 10643 | 29 of 54 words (literal) | 73 of 74 words (1 gap) | 0 |

Nothing raises the count: `fraction_read` stays 42/78 (0.538462) and 10643 stays "read in part". Rows in
`lasry_verification.tsv` (24 rows, all plausible).
