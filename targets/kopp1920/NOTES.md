# Kopp to Chicherin, SALAMBO no. 673, Berlin to Moscow, 7 December 1920

Single columnar transposition of Russian in Latin letters. The indicator SALAMBO 90749 agrees with a 749-letter body once one repeated group is collapsed. The permutation of 23 columns was recovered with the published Cyphersolver Stomoniakov solver and its Russian Wikipedia language model.

| Catalogue | Date | Correspondents | Exact words | Contents |
|---|---|---|---:|---|
| 6645 | 7 Dec 1920 | Viktor Kopp, Berlin → Georgy Chicherin, Moscow, relaying [Łapiński] | 46 | Kopp relays a report about Urbanowicz’s memorandum on a prospective Soviet embassy in Warsaw and the resignation of railway minister [Bartel]. |

## Verification

Re-encryption restores all 749 positions, including the uncertain letter. On the withheld 40% of the Wikipedia corpus the observed four-gram log score is −3.39794, against a maximum of −4.87497 for 2,000 shuffled permutations (z = 26.12). The text-specific 112-position masked search failed, selecting width 35. The same-budget shuffled search reached +0.1811 against +1.5320 for the intact wire. Planted width-15, -23 and -25 controls recovered their permutations.

Run `python3 targets/kopp1920/replay.py` from the repository root. The local freeze has no external timestamp.

[words.tsv](telegrams/6645/words.tsv) aligns every literal word segment with the Russian reading. [decryption.tsv](telegrams/6645/decryption.tsv) maps each source group to plaintext positions. The 46/97 count retains the primary transcription. The blind reading of the overstrike would add полиции.

## Transcription doubts

- 6645, p. 121, line 6 — read: ta?is; checked: image, decode, independent transcription; The overstrike is unresolved on the primary copy. The independent copy reads talis, giving policii. The primary count leaves it open.
- 6645, p. 121, line 7 — read: svvcv svvcv; checked: image, decode, independent transcription; Both transcribers record an immediate repetition. Collapsing one group gives the 749 positions specified in the indicator.
- 6645, pp. 120–121 — read: five differences in 754 positions; checked: image, decode, independent transcription; The independent variant gives a better initial for Warsaw and changes politiks to politike. The transcription and all word segments in the main edition use the conservative primary copy.

## Remaining gaps

- Overstrikes, uncertain letters and missing or substituted letters in the intercept. See the question marks in the transcription and brackets in the parallel readings. (blocker: illegible)

## Escalation

- [x] siblings — Replaying the permutation on same-date no. 672 gave no coherent reading.
- [x] clear-pages — The clear address, serial, indicator and closure were checked across pp. 120–122.
- [x] known-keys — Compared the Stomoniakov, Voikov and Lejava methods and existing keys with this SALAMBO indicator.
- [x] print — Consulted OCR of the Soviet diplomatic source editions listed in PRIOR_ART.md.
- [x] key-rebuild — Recovered a width-23 permutation and checked it against three planted widths and 2,000 wrong permutations.
- [x] retry — The image-based second transcript improved several letters. A 112-position masked recovery failed.

## Source

The archive, shelfmarks, scan links, page ranges and PDF digests are listed in [sources.tsv](sources.tsv). The Russian editions and English translations are under [telegrams](telegrams/). Brackets mark conjectural letters, words and expansions. A bare ellipsis marks damage of unknown extent.
