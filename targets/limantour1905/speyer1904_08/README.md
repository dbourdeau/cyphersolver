# Speyer & Co. code, 1904-1908: seven more telegrams and a supplement letter

From OrjanLax345 (issue #3108), added in review round 23, 22 December 2026. MIT License (`LICENSE`). Records: CEHM-Carso, Colección José Y. Limantour, CDLIV.2a.1904.11, 1907.8 and 1908.9. No image is included.

This does not change the reading of 12.31, 12.86 or 12.106. It adds values of the same code book and shows that the book was in use from July 1904 to May 1908.

| file | contents |
|---|---|
| `key.tsv` | 62 code words: 41 not in the tables of 1905-1906 (36 from the telegrams, 5 from the letter); 35 of these are not in `../speyer1904/table_1904.tsv` either |
| `transcriptions.tsv` | the seven telegrams and their decodes of the time |
| `check.py` | checks the code words against the telegrams and counts them against the other tables |

## What is new
- **Letter of Speyer & Co., 1 June 1907** (1907.8.61, p. 42): five code words for the securities of the United National Railways of Mexico, with their page in the code book (lionly and lionship p. 70; kesselofen, kesselring and kettenbaum p. 37). *Lionly* is used in the telegram of 29 May 1908.
- **alpentrift = 50,000.** The telegram of 29 November 1904 (1904.11.102) has "Runagate upto alpentrift philomele 48725", and its decode "We offer you up to 50,000 cable transfer 48725". In 1906.9.12 p. 2 *antappen alpentrift* is 6,250,000, so *antappen* is 6,200,000. `../speyer1905_06/key.tsv` had divided the sum by guess (6,000,000 and 250,000); corrected there.
- **oberbolken** (29 May 1908) is underlined and left in code in the decode of the time; it stands in a list of banks.
- *armsweeps armenvogt* together are 137,500; the division is not known.

## Checked in the review
Scans of 1904.11.102 (pp. 1-2), 1907.8.61 p. 42 and 1908.9.37 (pp. 1-2) opened by the maintainers' AI agent: no difference from the copies here. Their SHA-256 are those of the issue. The other five telegrams were not opened. All 14 code words that are also in the table of 1904 have the same meaning there.

## Not found
The enclosed lists no. 8 (October 1905), 13 (April 1907) and 16 (June 1908) are not in the files; only their covering letters are. A telegram of 31 May 1907 (1907.8.61 p. 43) is in another code, shared by several banks. Pages 26-29 and 46-64 of 1907.8.61 are not yet copied.

Source: OrjanLax345, computational-philology-cryptanalysis, commit 47f0a8e0c78444869eae6e8d833e8fffef087d92, folder `sortie32/hunt32a_speyer`.
