# Verification of George Lasry's readings (30 December 2026)

George Lasry's list of 30 December 2026 gives three telegrams of this target as read further on ww1ciphers.com: no. 572
(m/8081), no. 560 (m/8083) and no. 565 (m/8090). His groups and values are taken from `ww1ciphers_lasry.md`.

## How

- His group lists agree with `transcription.txt` in all three telegrams.
- **Key:** `key.tsv` gives none of his new values; the code book is not known.
- **Consistency:** each group was counted over our nine telegrams. A value counts as verified when the group stands in
  a second telegram with the same value and sense, or an outside source confirms it, and it fits the alphabetical order
  of `key.tsv`. Of the groups we leave open, none stands in a second telegram (53172 *Boot* stands twice, both in
  no. 572). One is confirmed by an outside source: 52903 *beschossen* in no. 572, whose entry in the file index (f. 267)
  is "Beschießung Kavallas"; it falls between *aus* 52505 and *bis* 53123.
- **Clear text:** no clear text of nos. 560, 565 or 572 is known; the war diary after 17 May was not seen.
- 55963: his *nach* in no. 565 (*begebe mich nach Berlin*) fits there and the alphabet (between his 55912 *Motor-* and
  our 55986 *naechster*), but `key.tsv` has *Motorboot* (probable) for it, from nos. 559 and 565. A group with two values
  is excluded by the rule, so it is not counted; the maintainer should decide. His reading of no. 572 writes the motor
  boat as 55912 *Motor-* + 53172 *Boot*, which argues against a one-group *Motorboot*; if 55963 is *nach*, no. 559 would
  read *nach* [...] too.

## Counts (groups)

| No. | Groups | Ours: sure + probable + proposed (check.txt) | His claim | Units he reads that we leave open | Verified |
|---|---|---|---|---|---|
| 572 | 35 | 7 (3 + 0 + 4) | 30 | 23 | 1 (52903 *beschossen*) |
| 560 | 5 | 4 (4 + 0 + 0) | 5 | 1 (54403 *genauer*) | 0 |
| 565 | 14 | 7 (2 + 5 + 0) | 14 | 7, and 55963 read differently | 0 |

This target keeps no fraction_read and every text is "decoded, not read"; the one verified group does not change a
state. No. 572 now has 8 of 35 groups with a value. The other values are listed in `lasry_verification.tsv` as plausible.
