# Speyer & Co. code, 1905-1906: glossed telegrams and supplement lists reported in issues #2985, #2998 and #3001

From Vincent Johansson, three issues of 21 December 2026, checked in review round 21 (AI agent). **No new reading of 12.31, 12.86 or 12.106
is counted here**, and `key_frozen.tsv` (hashed before the held-out test) and `key.tsv` are unchanged. The merged key table (558 rows), the
18 transcriptions, the seven lists and a replay script came in with PR #3036 and are in [`../speyer1905_06/`](../speyer1905_06/README.md).

## What the issues report

| issue | telegrams with a contemporary decode | lists | code words |
|---|---|---|---|
| #2985 | 1905.12.23 p. 3 + 12.24 p. 1; 12.26 pp. 1-5; 12.76 pp. 1-2 | - | 118, of which 96 new |
| #2998 | 1906.9.12 pp. 2, 6, 8-10; 9.13 pp. 1-2, 6, 11, 14; 9.15 p. 1; 1905.12.74 p. 2; 12.76 p. 5 | No. 9 (47), No. 10 (28) | 208, of which 175 new |
| #3001 | 1906.9.50, 9.51, 9.54, 9.58, 9.59 | 2 March 1905 (21), No. 6 (7), No. 7 (16), No. 11 (46), No. 12 (57 new, 3 amended) | 259, of which 227 new |

No telegram is in two issues. 12.76 is named in two, for different telegrams (17 and 20 July 1905). The decodes of 12.53 and 1904.11.61,
cited in #2998, were already used in this folder.

## Checked on the CEHM images

- All 80 image hashes that #2975 and these three issues list are those of the public files (72 of them for these three).
- The seven lists have the number of entries stated: 21, 7, 16, 47, 28, 46 and 60 lines. They are typed sheets, not printed ones.
- Opened with their decodes and in step with them: 12.23/12.24, 12.26 p. 1, 12.74, 12.76 (both telegrams), 9.12 p. 2, 9.13 pp. 6, 11 and 14,
  9.15, 9.51 and 9.59. Opened in review round 22 (PR #3036) and in step with the transcriptions, one word apart (pachtkorn in 9.13 p. 1): 12.26
  pp. 2 and 6, 9.13 p. 1, 9.50 p. 1, 9.54 pp. 1-3 and 9.58 pp. 1-2. Not opened: 12.26 pp. 3-5, 9.12 pp. 6-10, 9.13 p. 2, 9.50 p. 2 and its decode.
- `values_checked.tsv` has the values that were seen.

## The seven code words of 12.31

| code word | value | now |
|---|---|---|
| rogueship | meeting | attested in two telegrams of 1906 (9.51, 9.59) |
| salzhecht | Paris | attested in a telegram of 12 October 1904 (1904.11.61), and three more in `speyer1904/cipher_1904_suite.tsv`; `outlast` is Paris too |
| stralings | refer to our wires of | by the sibling form stralinged (12.26) |
| headland, heedman | March 17th, 20th | not attested; headful is March 16th and heliolatry April 20th, so both fall in place. Speyer's telegrams of 17 and 20 March are 12.23/12.24 and 12.26 |
| scidarum | ratified | not attested; between scialbata (cable rate, p. 446, List No. 12) and the next entry of that list, on p. 447 ("Is there any special reason for") |
| sestermos | sale | not attested; between sesbania (safe, 12.76) and shawling (securities, 9.13 p. 11) |

The issues count three of seven as proved. Two are attested as written, and one through another ending.

## Rows of key_frozen.tsv that these telegrams correct

The file stays as it is. subtenses is "we have written" and suedpoles "you"; schrank is "quotation" and ravines "French Government". That
leaves pannicolo ("Government" in the frozen key, from 12.22) as "will agree": List No. 12 has pannikin = You agree on p. 155. The image of
12.22 was not opened again for this. The five matches of the held-out test are not affected.

Three of the five differences between the 1904 table and the frozen key (`speyer1904/README.md`, 16 of 21) are these rows, where the 1904
value is now seen in 1905-1906. Counted that way the two agree on 19 of 21. This was worked out afterwards, so it does not replace the
preregistered result, but one book from 1904 to 1906 is now the better explanation.

## Errors found in the issues

- #3001 gives poemones = Bankers' in 9.59 and a difference from the 1904 table. The decode has "correspondents'", as in 1904.
- #2985 counts schrank as confirming the frozen key. It corrects it.
