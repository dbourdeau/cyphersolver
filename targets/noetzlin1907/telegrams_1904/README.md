# Noetzlin and Limantour, 1904: telegrams with their period clears, and the period decode lists of 1907

Status: **decoded, not read.** The clears and lists used here were made at the time and are kept in the fund, so this is a transcription and a check of the key, not a new decipherment. Every copy here is a single AI reading of the images. The second blind copy is still to do.

Fund: Centro de Estudios de Historia de México (CEHM-Carso), Fondo CDLIV (Colección José Y. Limantour). Images were consulted in the public viewer and none is reproduced here. The clears and lists were made at the time; the later ones are signed "Rosas" and "Capd." or "R. y C.".

## What was found

1. **CDLIV.2a.1904.13** (January to September 1904) holds the same word code as `../key_1908.tsv`. 28 coded cables were copied: 21 have a period clear on or beside the form, 7 (all from Limantour) have none.
2. **CDLIV.2a.1907.18.2** (images 1 to 49, April to December 1907) holds typed decode lists of 1907. They include the lists for **six of the seven telegrams of this folder's main target** (nos. 200, 278, 192, 15, 173 and 150). `../NOTES.md` said that no 1907 decode had been found; it is corrected. Only no. 204 (May 1907) still has none.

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

## What it adds

- **1907 telegrams:** 303 of the 335 words now have the value written on the period list of the same telegram (`decode_1907_period.tsv`). Of the 104 words that reader B's copy left without a 1908 value, 91 get one. Outside no. 204, three words have none: `herquet` (left blank on the list, which suggests "Heurt - Sans ?"), and `an` and `fredaine`, which the alignment does not match (the list has `au` and `freden` = "point de vue").
- **1904 key:** 414 headwords in `key_1904.tsv`, of which 194 are new, 167 were in the 1908 key and 53 pass in clear. For the new words seen in two cables or more, leaving one cable out, 26 of 34 checks agree. The 8 others are 4 words: three dates written in another order, and `bondree` (constants / constamment).
- **1907 lists:** 251 single code words absent from the 1908 key. 14 of them are also among the new words of 1904, and all 14 agree.
- **Seven cables without a clear:** 68 of 91 words are sure (word of the 1908 key, or French word in clear, the latter judged by eye); 6 more have a value in 1904 or 1907; 17 stay open. None reaches 95 %, so none is read (`cables_without_clear.tsv`).
- **1900-1903 telegrams:** none of the 11 open words appears as such. `halalis` = "représentants" (17 December 1907) suggests "représentant" for `halali` in catalogue 10764 ("vous désigniez [halali] pour discuter avec eux"). It is a hypothesis, from the plural only.

## Not checked

- No second copy of the 1904 cables, clears or lists, nor of the 1907 lists.
- Doubtful words in the 1904 copy: `coulis` (13.6), a word under the watermark (`par[..]`, 13.19), `factes` (13.51), `civilites` (13.61, punch hole), the word before `chevreau` (13.18, punch hole).
- Images 35 to 49 of 1907.18.2 are not transcribed (35 to 40 were looked at, 41 to 49 were not). Image 23 is a cable in another code (a "TYBO" cable from London, 21 December 1907).
- `alignment_1904.tsv` pairs code words with running clear text; the cut between neighbouring phrases is ours.
- Printed editions and studies of the Limantour papers were not searched page by page.

## Files

`cipher_1904.txt`, `clear_1904.txt`, `lists_1904.tsv` (copies; accents left out; "glose" = period clear, "sans clair" = none; the number is the item of CDLIV.2a.1904.13, and 50b is a second cable filed with 50). `alignment_1904.tsv`, `key_1904.tsv`. `lists_1907.txt` (`@image date direction`, then `code=clear`). `decode_1907_period.tsv`, `cables_without_clear.tsv`. `protocol_1904.md`, `protocol_1907.md` (the frozen rules, in French). `lib.py`, `measure_1904.py`, `measure_1907.py` and their `.json` results. `replay_telegrams_1904.py` reruns both measures and prints `REPLAY_OK`.

Hashes frozen before each measure: rule 1904 `21b4b2fd86ca17beab7a55bb6afb099b09a355972c54b87f8bd40225dcb39a32`, rule 1907 `a247c89b6f35b40f44a08041d19c2e71346beb06ca3ccf3c88eb71899756e41f`.

Prepared with Claude agents, for Brice Dudout.
