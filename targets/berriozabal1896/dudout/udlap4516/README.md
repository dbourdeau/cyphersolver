# The 1896 key in a telegram of 18 November 1910 (UDLAP folio 4516)

Porfirio Díaz to General Lauro Villar, Nuevo Laredo, 18 November 1910. UDLAP, Archivo Porfirio Díaz, Telegramas 1910, [folio 4516](https://catarina.udlap.mx/xmLibris/projects/telegramas/browse/item.jsp?key=4516&period=1910-11).

This is a cipher and clear pair, not a new reading. UDLAP prints the whole text in its record, and pencil letters of the time stand under all 82 groups. What the folder adds is a check of `../../key.tsv` (Tarruck Wheeler, #3564) on a text written 14 years later, and ten more values.

## Text (UDLAP record)

> Enterado interesantes informes carta del catorce. **Redoblé vigilancia sobre todo** Ciudad Guerrero, **que es uno de los** puntos **que de preferencia atacarán revolucionarios** según **plan**.

Bold is cipher on the sheet, the rest is in clear there.

*Noted, the interesting reports in [your] letter of the 14th. I have doubled the watch, above all at Ciudad Guerrero, which is one of the points that the revolutionaries will attack by preference, according to plan.* (*Redoblé* may stand for the order *redoble*, "double the watch"; the sheet has no accent in cipher.)

## Test

The protocol (`PROTOCOL.fr.md`, in French) and `measure.py` were hashed before any image was opened. The brief had already given the first 26 groups, the start of the record text and the expected key, so this was not a blind find. Two agents copied the sheet separately and a third settled the doubts.

S is the share of groups with a value in the 1896 key whose letter agrees with the record. The bar was 0.85, and 0.30 above the best of 200 keys with shuffled values.

| | S | Best shuffled key | Groups without a value |
|---|---|---|---|
| whole sheet (decisive) | 1.0000 (64 of 64) | 0.4062 | 18 of 82 |
| from group 27 (secondary) | 1.0000 (43 of 43) | 0.4186 | 13 of 56 |

The test was met. Counting all 82 groups, the 1896 key alone gives 64 (0.7805).

    python measure.py ../../key.tsv transcription.txt record_text.txt

## Values (`values_4516.tsv`)

- **Confirmed:** 25 of the 34 numbers of `../../key.tsv` occur here, all with the same letter. The other nine do not occur.
- **Not in `../../key.tsv`, already in PR #5656** (from the pencil letters of folio 4448): 2 = c, 32 = u, 33 = u, 48 = n, 49 = q, 50 = q, 57 = r. Same letters here.
- **Not in either:** 5 = b (twice), 19 = g (once), 25 = f (once).

PR #5656 left 19 open, between g and the b of folio 4448. Here it is the g of *vigilancia*, in the pencil letters and in the record.

25 rests on the record's *preferencia*. Both copyists took the pale pencil letter under it for a doubtful p, one noting that f is possible. It is the weakest of the ten.

`../../key.tsv` is not changed.

## Words

Fifteen words are in cipher (`words.tsv`).

| Values used | Words complete |
|---|---|
| 1896 key alone | 5 of 15 |
| 1896 key and PR #5656 | 11 of 15 |
| with 5, 19 and 25 from this pair | 15 of 15, circular: the values come from the same text |

## Limits

- The pencil letters are visible on the sheet and form words, so the copies of the numbers are not blind to them.
- The copies were made from two screen captures of low resolution. Four numbers were in doubt: 25 (or 35), the last 56 of its line (or 50, 58), 29 (or 39) and the 53 of *plan* (or 57), which stays marked.
- All readings are by Claude models. No person has checked them.
- No image is included.

## Earlier work

The text is UDLAP's. The key is by Tarruck Wheeler (#3564). PR #5656 (Brice Dudout, open on 31 December 2026) found the key in use between Díaz and Villar in 1910. Andrew Beling's UDLAP series (#5173, #5221) covers other correspondents; its `trevino1910` cites folio 4974 of 24 November, also about Ciudad Guerrero. Folio 4516 was searched for in the issues, the pull requests and the 1910 and 1911 folders of this repository and was not found. DECODE, HCPortal, Cryptiana and printed work were not searched.

Prepared with Claude agents, for Brice Dudout.

*Note of the maintainers, 31 December 2026: the new values are now in `../../key.tsv`. The key of 34 numbers, as it was tested here, is kept as `../../key_1896.tsv`. To run the test again: `python measure.py ../../key_1896.tsv transcription.txt record_text.txt`.*
