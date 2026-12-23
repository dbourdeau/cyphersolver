# Noetzlin and Limantour, 1904: telegrams with their period clears, and the period decode lists of 1907

Status: **decoded, not read.** The clears and lists used here were made at the time and are kept in the fund, so this is a transcription and a check of the key, not a new decipherment. Two AI copies were made separately from the images, and a third blind AI reader settled the differences. No person has checked them.

Fund: Centro de Estudios de Historia de México (CEHM-Carso), Fondo CDLIV (Colección José Y. Limantour). Images were consulted in the public viewer and none is reproduced here. The clears and lists were made at the time; the later ones are signed "Rosas" and "Capd." or "R. y C.".

## What was found

1. **CDLIV.2a.1904.13** (January to September 1904) holds the same word code as `../key_1908.tsv`. The first copy took 28 coded cables, 21 with a period clear on or beside the form. The second copy found one more (13.5, with a pencil clear) and the clear of 13.2, quoted in a letter. That makes 29 cables, 23 with a period clear; six, all from Limantour, have none. (Limantour's short reply on the back of 13.5 is nearly all in clear and is not counted.)
2. **CDLIV.2a.1907.18.2** (images 1 to 49, April to December 1907) holds typed decode lists of 1907. They include the lists for **six of the seven telegrams of this folder's main target**. `../NOTES.md` said that no 1907 decode had been found; it is corrected. Only the telegram of 21 May 1907 still has none.
3. **A letter filed at CDLIV.2a.1904.13.3** (Noetzlin, 30 December 1903, image 2) quotes in clear the telegram of 17 December 1903, catalogue 10774, decoded in part in `../telegrams_1900_1903/`.

### Which list goes with which telegram

The numbers used in this folder (204, 200...) are the telegraph company's: they are written in or by the "No." box of the forms in CDLIV.2a.1907.18.7. **They do not appear on the lists**, which give only a date. The match is by date and by the code words themselves.

| form in 1907.18.7 | number on the form | date on the form | list in 1907.18.2 |
|---|---|---|---|
| image 2 | 204 | 21 May 1907 | none found |
| image 3 | 200 | 23 July | 23 July, image 2 |
| images 6-7 | 278 | 9 December | 9 December, images 4-5 |
| image 8 | 192 | 10 December | 10 December, image 6 |
| images 9-10 | 15 | 19 December | 19 December, images 21-22 |
| images 4-5 | 173 | none | 25 December, images 27-29 |
| images 11-12 | 150 | 27 December | 27 December, image 34 |

"173" is not a whole telegram: the two forms are sheets 5 and 6 of a longer cable. Their words match the middle of the list of 25 December, so that date comes from the list, not from the forms.

## Two measures

Each rule was written and hashed before its measure. The freezes were local only, not published first. The key was `../key_1908.tsv`, unchanged. "First value" is the most frequent value of the 1908 lists.

| | 1904 clears | 1907 lists |
|---|---|---|
| pieces | 19 cables, 834 words | 6 telegrams |
| code words tested | 473 | 183 |
| first value agrees | **396 (0.837)** | **174 (0.951)** |
| any listed value agrees | 440 (0.930) | 180 (0.984) |
| best of 2,000 shuffled keys | 0.080 | 0.082 |
| bar set beforehand | 0.85: **not met** | 0.85: met |

- By its own rule the 1904 test reads "same code, values partly wrong". Looking at the misses afterwards, about 42 of them have another 1908 value that does match: the first value often carries a neighbouring word (`arquons` = "avons grand" for "avons") or another form (`opera` = "2 ans" for "deux"). That is an explanation after the fact, not a second score.
- The 1907 test was not blind: images 1 to 25 of the lists had been seen before its rule was written (the rule says so). It compares line by line; the 1904 test aligns a cable with running text.
- Cables 1904.13.16 and 13.50 had been used to recognise the code, so they are outside the 1904 test.

### After the second copy (indicative; the declared results above stand)

- Agreement of the two copies: 1907 lists, 1,433 of 1,433 codes, and the same values except the way 1o, 2o, 3o are typed; 1904 cables, 932 words in common for 940 and 941 (0.991); 1904 clears, 0.990. All nine differences of reading are in `second_copy/differences.tsv`, with the third reader's answer.
- With the settled readings, the 1904 measure gives 395 of 472 (0.837), still under the bar. The 1907 measure does not change.
- Cable 13.5 was not in the test. All eight of its words that are in the key agree with the pencil clear.

## What it adds

- **1907 telegrams:** 303 of the 335 words now have the value written on the period list of the same telegram (`decode_1907_period.tsv`). Of the 104 words that reader B's copy left without a 1908 value, 91 get one. Outside no. 204, three words have none: `herquet` (left blank on the list, which suggests "Heurt - Sans ?"), and `an` and `fredaine`, which the alignment does not match (the list has `au` and `freden` = "point de vue").
- **1904 key:** 414 headwords in `key_1904.tsv`, of which 194 are new, 167 were in the 1908 key and 53 pass in clear. For the new words seen in two cables or more, leaving one cable out, 26 of 34 checks agree. The 8 others are 4 words: three dates written in another order, and `bondree` (constants / constamment).
- **1907 lists:** 251 single code words absent from the 1908 key. 14 of them are also among the new words of 1904, and all 14 agree.
- **Six cables without a clear:** 62 of 80 words are sure (word of the 1908 key, or French word in clear, the latter judged by eye); 6 more have a value in 1904 or 1907; 12 stay open. None reaches 95 %, so none is read (`cables_without_clear.tsv`). In 13.19 the word under the watermark, `parasol`, is 6,000,000 in the 1908 key and is followed by `caporal` = dollars.
- **1900-1903 telegrams (Vincent Johansson's reading):** the letter of 30 December 1903 gives the clear of catalogue 10774: "motif opération élévation dividende : crois limite prix ne doit dépasser que peu 65[.] et quantité mille. Télégraphiez si désirez marge." It settles its five open words (`elevation`, `Clane`, `ours`, `ovine`, `empan`; the last figure of `ours` is lost in a punch hole). `ours` and `ovine` fall inside the brackets given there from alphabetical order. It also corrects `decagez`: "désirez", not "décidez". See `clears_in_letters.tsv`.
- The same letter repeats catalogue 10773 in code, which confirms its words, and calls it a proposal to buy; `accoler` and `beable` stay open. For `pekin`, 13.2 gives only `pekin pauvresse` = "21 %".
- `halalis` = "représentants" (17 December 1907) suggests "représentant" for `halali` in catalogue 10764 ("vous désigniez [halali] pour discuter avec eux"). It is a hypothesis, from the plural only.

## Not checked

- Doubtful words: `coulis` (13.6), `civilites` (13.61, punch hole), the word before `chevreau` (13.18, punch hole).
- The passages quoted from the letters of 13.3 were read by the third reader and checked once more on the image; the rest of those letters is not transcribed.
- Images 35 to 49 of 1907.18.2 are in the second copy only. Image 23 is a cable in another code (a "TYBO" cable from London, 21 December 1907).
- `alignment_1904.tsv` pairs code words with running clear text; the cut between neighbouring phrases is ours.
- Printed editions and studies of the Limantour papers were not searched page by page.

## Files

`cipher_1904.txt`, `clear_1904.txt`, `lists_1904.tsv` (copies; accents left out; "glose" = period clear, "sans clair" = none; the number is the item of CDLIV.2a.1904.13, and 50b is a second cable filed with 50). `alignment_1904.tsv`, `key_1904.tsv`. `lists_1907.txt` (`@image date direction`, then `code=clear`). `decode_1907_period.tsv`, `cables_without_clear.tsv`. `clears_in_letters.tsv`. `second_copy/` (the second copy as delivered, except one private family telegram left out, and `differences.tsv`; the first copy and the measured files are unchanged). `protocol_1904.md`, `protocol_1907.md` (the frozen rules, in French). `lib.py`, `measure_1904.py`, `measure_1907.py` and their `.json` results. `replay_telegrams_1904.py` reruns both measures and prints `REPLAY_OK`.

Hashes frozen before each measure: rule 1904 `21b4b2fd86ca17beab7a55bb6afb099b09a355972c54b87f8bd40225dcb39a32`, rule 1907 `a247c89b6f35b40f44a08041d19c2e71346beb06ca3ccf3c88eb71899756e41f`.

Prepared with Claude agents, for Brice Dudout.
