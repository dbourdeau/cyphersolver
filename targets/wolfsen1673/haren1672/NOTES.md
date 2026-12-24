# Willem van Haren to the Grand Pensionary, Stockholm, 21/31 August 1672

Nationaal Archief, NL-HaNA 3.01.18 (Fagel) inv. 364, views 0001 (right page of the letter) and 0002 (left page: end, date, signature). At the foot: "de h^r^ Raedtpensionaris of desselfs plaets waernemende". Van Haren was the Dutch ambassador in Sweden. Two passages in numbers, 86 in all.

**Already known in clear; no solution is claimed.** The decipherment of the time is on the same page: the first passage in the margin, the second above the line. New here: the transcription and the table.

## The cipher: a third table of Wolfsen's

In [Wolfsen's letter of 1673](../NOTES.md) the first number of a passage, 36 or 44, names the table, and one number from 9 to 32 stands for each letter. Van Haren's passage begins with 43, which the decipherment leaves without a letter, and then runs from 9 to 30. The second passage has no indicator; the table goes on.

| a | c | d | e | f | h | i, y | k | l | m | n | o | p | r | s | t | u | y | 70 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 28 | 27 | 26 | 25 | 24 | 22 | 21 | 12 | 13 | 14 | 15 | 16 | 17 | 19 | 20 | 9 | 10 | 30 | Rycx Raden van Sweeden |

The table is built like 36 and 44: runs in alphabetical order between 9 and 32, some down (28 to 21, a to i), some up (12 to 20, k to s), and no place for b between a and c. That 43 is the indicator is our reading of this likeness; one letter cannot prove it. The letters b, g, q, w, x and z do not occur, and the numbers 11, 18, 23, 29, 31 and 32 are left open: we did not fill them in from the pattern.

## How well it fits

**Not a blind test:** the clear text is on the same page, and the author of the [rule](verification/protocol_fr.md) had seen it and matched part of it by eye before the rule was hashed (on our machine only). The rule fixed what would be counted.

| | result |
|---|---|
| table from the marginal passage, on that passage | 59 of 59 letters |
| the same table on the second passage | 22 of 25 (0.880) |
| 200 tables with the letters shuffled | mean 1.5, best 9 of 25 |

The three misses: 24, which the first passage does not have (*f*), and 26 26 where *fluctueert* needs 25 25. The figures are clear on the image; it is a slip of the cipher clerk, so the word counts as a hole.

Fifteen cipher words, 14 spelled right by the numbers or glossed as a code (0.933).

## Other keys tried

- **`bruyninx1672`** (pull request #3410), used by Van Haren in a letter of 6/16 January 1672 to The Hague (3.01.17 inv. 2036): its rule gives 0 of 86 as written, and with each of the 24 settings forced at most 5 of 61 and 0 of 25. By August he used another cipher.
- The other way round, this page gives no value for the words left open in the January letter (codes 432, 435, 437, 791, 1148): none of them occurs here, and the only word code here is 70.
- `heemskerck1675`, `heemskerck1676`, `rumpf1675`, `crommon1672`: other tables. In a rough machine search of the repository's key files, none agrees with this one on more than 11 of its 17 letter numbers below 30 (`mazzini1859_lugano`, unrelated).

## Prior art, 23 December 2026

- This repository: `research/sweep_2026-11-11_dutch_oai/na_hits.jsonl` line 4073 is the inventory line ("Een missive uit 1672 gedeeltelijk in cijfercode"). No target, pull request or issue on the letter; #3410 names it as not opened.
- DECODE: "Haren" gave nothing in the public list on 23 December 2026 (search made for #3410).
- **Not searched:** printed editions of Van Haren's despatches, the register of the States General for 1672, Cryptiana, HCPortal.

## Not checked

- The numbers were copied by one Claude agent from crops without the decipherment; the agent who directed the work, who had seen the whole page, read the same 86. The decipherment was copied by a second agent. No person has checked either.
- The clear part of the letter was copied by one reader. The rest of it, and the copy of a letter to the States General on view 0002, were read but not copied; they have no numbers.
- Only views 0001 and 0002 of inv. 364 were opened.

No image is copied here.
