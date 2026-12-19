# Controls for 5893

15 signs in two runs (9 + 6), bands 1 and 2 only (no sign above 52). The text is too short for a held-out portion, so the short-text rule was used: shuffled-key controls, an exhaustive scan of the four-row tables, and a second, blind reader. The protocol (SHA-256 `0009571fd211ed5e3cd9430bdbb72377aec9ee4576044c30785b942727491946`) and the frozen transcription (`fad442e8…`, kept here in [frozen/](frozen/SHA256SUMS)) were hashed locally on 2026-12-17T23:51Z before the single measurement; the digests did not leave the machine before it (deviation from the PR #1014 convention).

Before the protocol, the 13 published tables of this correspondence were tried on the 15 signs; only QJSV gave Spanish (*enemiojer*, *puntos*). The whole telegram was therefore seen before the measurement.

| Test (one run, 4-gram Spanish letter model, 1880-1930 Gutenberg texts) | Result |
|---|---|
| QJSV score (mean log10 per 4-gram) | -4.603 |
| 2,000 shuffled keys (random permutations of the 100 QJSV values, seed 20261218): best / mean | -6.026 / -8.362 |
| Exhaustive 26⁴ = 456,976 four-row tables | QJSV rank 1, but tied with the 676 tables QJ\*\* |
| Character agreement with the reading fixed before the run | 1.000 (circular: the reading is the key output) against 0.333 for the best shuffled key |

The ties are expected: no sign of bands 3-4 occurs, so 5893 confirms only rows Q and J of the table. If ties are counted against QJSV, the pre-set rank criterion (≤ 457) is not met. The table itself rests on 5760 and the three other telegrams of this folder.

Second reader: an AI agent that saw only the frozen transcription and the frozen table (not the first reading) hashed its own protocol (`ef37c346…9b821450`) and decode (`6581cffe…38aa2763`) and read *{enemigo} [Jerez] ‹…› demás puntos*: the same letters and the same status for each word (*puntos* exact, *enemigo* with one missing sign); it restored *Jerez* where the first reading leaves *Jer…* unresolved. Restorations are not counted.

Scan check (18 Dec 2026): run 1 has exactly nine signs, evenly spaced, with no sign lost between 19 and 25; no 17 (g) or other g sign (43, 69, 95) occurs in either run.

[Numerical results](control.json)
