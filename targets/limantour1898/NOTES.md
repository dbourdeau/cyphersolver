# limantour1898: the number code of José Y. Limantour with Bernardo Reyes, 1898 and 1900, and with Olegario Molina, 1906

Status: seven telegrams of December 1898 were already deciphered at the time; the key is rebuilt from them. Two telegrams of August 1900 with no decipherment found are **read in part** with that key. Three telegrams of Olegario Molina of March and April 1906 (catalogue 11441-11443) use the same table with 21 added to every number and are **read in part** too.

CEHM-Carso, Mexico City, Fondo CDLIV (Colección José Y. Limantour): 1a.1883.43.11371-11383, Copiadores.Ministro-II.7.Libro16.462, and 2a.1900.3.15130-15131.

[Transcription](transcription.txt) · [clear texts of the time](period_clear.txt) · [key](key.tsv) · [raw output](decryption.txt) · [reading](reading.md) · [English](translation.md) · [checks](verification/README.md)

- **15130**, 12 August 1900: from Tehuacán, Reyes, then Minister of War, presses for an answer on easing the import of horses for the army and on raising the budget by 500,000 pesos.
- **15131**, 14 August 1900: Limantour answers that the horses matter is settled, and that the budget must wait for September.

- **1906.3.98**, 19 March 1906: from Mérida, Molina, governor of Yucatán, offers 120,000 pesos, 10,000 a month.
- **1906.3.99**, 31 March 1906: the offer is for the Dragoons' barracks; the Ministry can order the deed of sale.
- **1906.3.101**, 5 April 1906: he has nothing to suggest on the capital of the Banco Yucateco.

For 1906: [transcription](transcription_1906.txt) · [key](key_1906.tsv) · [raw output](decryption_1906.txt) · [reading](reading_1906.md) · [English](translation_1906.md) · `scripts/decode_1906.py`

## The key
One table in alphabetical order, mixed with words in clear.

| Numbers | Values |
|---|---|
| 0 to 309 | letters and syllables, *a* to *yo*; within a letter the groups with *r* or *l* come after the plain ones (*cu* 45, *cre* 52) |
| 319 to 349 | endings: *ado, ando, ción, ciones, endo, ento, esa, mente, oso* |
| 374 to 498 | common words, *aquí* to *porque* |
| 536 to 584 | persons and offices: *Ud.*, *presidente* |

`key.tsv` has 140 numbers: 102 from pairs of cipher and clear, 32 from the context of the two telegrams of 1900, 3 probable, 3 without a value. In DLI-1.15.9776 (16 April 1898) Reyes thanks Limantour for a key; the key sheet itself has not been found.

## The telegrams of 1906
tox5tox5 rebuilt the key separately (issue #3445). The telegram 2a.1906.3.100 of 4 April 1906 has a typed decipherment, which gives 14 values; the syllables between them were counted off in alphabetical order. The review then saw that it is the table of 1898 with 21 added: *a* 0 and 21, *de* 64 and 85, *un* 282 and 303, *Ud.* 536 and 557, *para* 494 and 515. Every value that the contributor found and that is also in `key.tsv` agrees (`python scripts/decode_1906.py --check`), once 46 is read *ba*.

| | Cipher words | Read | Holes |
|---|---|---|---|
| 98 | 17 | 14 (0.824) | está (130 for 110), ciento (29 for 279), mensuales (24, 88 for 204, 188) |
| 99 | 20 | 18 (0.900) | pagar (138 for 134), 583 |
| 101 | 9 | 7 (0.778) | 543, Yucateco (35 for 65) |
| All | 46 | 39 (0.848) | 7 |

Here a value from the context is not counted as a hole when the alphabetical place also fits: *of* 222, *z* 332 (*ofrezco*) and *ot* 234 (*otorgar*). The count for 1900 below is stricter.
Contributor's control, not repeated: the output scores -5.22 a letter with a Spanish model; the best of 2,000 shuffled keys -5.64.
"Aumento capital Banco Yucateco" fits Limantour's letter of 16 March 1906 (2a.1906.3.72), as quoted by the contributor.

## Test
The key drawn from one pair only (11371 and 11372) was frozen, then tried on the three other telegrams with a clear text on the back (11379, 11381, 11382).

| | Groups in order in the clear text | Best of 2,000 shuffled keys |
|---|---|---|
| Announced test, first copy | 58 of 59 (0.983) | 0.288 |
| Same, with the second reader's copy | 56 of 58 (0.966) | 0.293 |
| 11375 and 11383, found later | 31 of 32 (0.969) | 0.375 |

The bar was 0.90 and 0.30 above the best shuffled key. The test was not blind: part of the clear text shows through the paper.

## How much of 1900 is read
`python3 scripts/decode.py --count`

| | Cipher words | From the 1898 pairs only | With values from the context |
|---|---|---|---|
| 15130 | 35 | 20 (0.571) | 32 (0.914) |
| 15131 | 32 | 15 (0.469) | 28 (0.875) |
| Both | 67 | 35 (0.522) | 60 (0.896) |

The plan, written before the two telegrams were decoded, counts a value taken from the context as a hole. So `fraction_read` is 0.522. A second reader, given the key but not our reading, copied the same 158 groups and came to the same text and the same context values.

## Doubtful words of the reading
- *resuelva*: the groups give *re-su-el-re* (239 253 82 239). A slip of 239 for 293 (*va*) is likely.
- *respecto* is in clear but half under the CEHM watermark.
- 581 is a ministry: Guerra or Hacienda. 551 is a body that meets in September: Cámara or Congreso. 507 is an infinitive: resolver, tratar, proponer. None is settled.

## Transcription doubts
- `45` in 11375 (*dirigir*) - read: 45; checked: image, decode. The clear wants *gi*. The first copy had 115, drawn by the sense; corrected after the second copy. The value *gi* for 115 rests on *urgiendo* (15130) only.
- `252`, `165`, `295` in 11379 (*resolví*) - read: 252, 165, 295; checked: image, decode; the second reader has 232, 163, 293.
- `179` in 11383 - read: 179; checked: image, decode, gloss *me*; the second reader has 119.
- `320` in 11375 (*invitación*) - read: 320; checked: image, decode; the clear wants 326.
- `248` in 15130 (*los*) - read: 248; checked: image, decode; last figure at a punch hole.
- "respecto" in 15130, in clear - read: respecto; checked: image, decode; half under the watermark; the word is in clear, and it fits between the deciphered words on both sides.

- `110`, `280`, `204` in 1906.3.99 - read: 110, 280, 204; checked: image, decode; the first copy had 140, 28, 284; the contributor agrees.
- `130`, `29`, `24`, `88`, `138`, `35` in the telegrams of 1906 - read: as given; checked: image, decode; slips of the time, their words are holes.

## Remaining gaps
- 583 and 543 in the telegrams of 1906 (562 and 522 in the table of 1898) - blocker: no-key-material; each seen once; 543 is probably *sobre*.
- {está}, {ciento}, {mensuales}, {pagar}, {Yucateco} in 1906 - blocker: no-key-material; the groups as written do not give the word.
- 581, 551, 507 - blocker: no-key-material; each seen once: a ministry, a body that meets in September, an infinitive.
- {oficial}, {necesario}, {después} (582, 483, 412) - blocker: no-key-material; likely from the sense and the alphabetical order, seen once each.
- {resuelva} - blocker: no-key-material; the groups give *resuelre*.

## Escalation
- [x] siblings - 11358-11385 of the same file (first pages) and 1900.3.15132-15149 and 15153-15157 opened: no other piece in cipher. 15156 mentions a message in cipher of 9 January 1900, not found.
- [x] clear-pages - the backs of the 1898 telegrams carry the clear; none found for 15130 or 15131
- [x] known-keys - the keys of zuniga1900, torres1900 and garcia1900 (PR #3345) share up to 66 numbers with this one and no value
- [x] print - see Prior work
- [x] key-rebuild - 102 values from pairs, 32 from the context
- [x] retry - second copy of all the pieces, then a second reading of 1900

For 1906: items 1 to 104 of 2a.1906.3 were looked at by the contributor; no other piece uses this key except number 100.

## Prior work
For 1906, 23 and 24 December 2026: nothing found in this repository, DECODE (local copy) and Lasry's list (catalogue vetting).

Checked on 23 December 2026.
- **This repository**: the CEHM sweep in `research/hunt_2026-12-21/cehm/` (Daniel Bourdeau) had seen that the key could be rebuilt from DLI.28.5406.1. It gave 16 values and the general sense of 15130 and 15131, and held 462 as without clear. Its clear is on the back of 11381. No folder has this key. DLI.28.5406.1 itself was transcribed in PR #2588 (Feng-Yi (Hamilton) Wang, 17 December 2026) and set aside as a telegram of Díaz in another system (`research/issue_leads_2026-12-17_diaz1886_altkeys/`); the clear text shows that it is from Limantour.
- **DECODE**, public search: no record for Limantour, Reyes or CDLIV. Cryptiana, the pages on Mexico and unsolved ciphers: nothing.
- **Web searches** on the content of 15130: inconclusive.
- **Not checked**: the biographies of Reyes (Niemeyer) and Limantour, Narváez's work of 2019 and 2025, and the Reyes papers (Fondo DLI) for the form received on 14 August 1900. The HCPortal AI register was searched at the review of PR #3405 (Limantour, Bernardo Reyes): nothing.

No claim of priority.

## Licence of the 1906 part
Transcription, key, readings and translation by tox5tox5, with Claude Opus, CC BY 4.0, stated in issue #3445. The CEHM images are not covered. No person is recorded as having compared the groups with the images.

## Images
CEHM's public viewer, no login; linked, not copied: [15130](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1900/3/15130/CDLIV.2a.1900.3.15130.0001.jpg) (pages 1 to 4), [15131](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1900/3/15131/CDLIV.2a.1900.3.15131.0001.jpg). 1906: [98](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1906/3/98/CDLIV.2a.1906.3.98.0001.jpg), [99](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1906/3/99/CDLIV.2a.1906.3.99.0001.jpg), [101](https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1906/3/101/CDLIV.2a.1906.3.101.0001.jpg). The others are in `profile.json`.

`profile.json` says `mixed`: `_check_profile.py` refuses `contributed` when our only credit is the transcription (precedent `baluze1709`). If that puts the folder in the wrong place in the paper data, please change it.

## Readings on ww1ciphers.com, from George Lasry's requests of 31 December 2026

His records are copied into [ww1ciphers_lasry.md](ww1ciphers_lasry.md) with their credit lines. Measure: `research/ww1ciphers_lasry_2026-12-31/measure.py`.

- [José Y. Limantour to General Bernardo Reyes, 14 August 1900](https://www.ww1ciphers.com/m/4182) (his count: 81 of 83 (deciphered)). All but one of his words come out of our decryption, but 13 of the 32 cipher words rest on values taken from the context of this same telegram, and 507 and 551 are open. Read in part is kept.
