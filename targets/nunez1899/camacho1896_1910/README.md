# Code words from telegrams of 1896 to 1910, with a scan for each

Hacienda word code (the code of this folder). By Charlie Dalton, with Claude Opus 5.6, issue #4128, 26 December 2026 (CC BY 4.0). The values are the translations, fair copies and glosses of the time; no code was broken.

[values.tsv](values.tsv): 4028 entries, 4005 different code words, from 330 records. Each entry names two scans: the page with the code word and the page with the plain text (one page where both are on it, 169 entries).

| records (CEHM-Carso, CDLIV) | number |
|---|---|
| 1a.1883.10, 11, 13 and 38 (1896-1899) | 48 |
| 2a.1900.8 | 23 |
| 2a.1901.11 | 53 |
| 2a.1902.8 | 40 |
| 2a.1904.14 | 28 |
| 2a.1905.14 | 14 |
| 2a.1907.13 | 1 (a long bundle) |
| 2a.1908.16 | 15 |
| 2a.1909.15 | 9 |
| 2a.1910.33 | 99 |

## Compared with the tables already here
Read from the scans independently, then compared on 26 December 2026 with `key.tsv`, `key_frozen.tsv`, `may_june1899/`, `camacho1900/`, `zamacona1910/`, `camacho1902_09/` and `camacho_1902_values.tsv` (column `in_tables`):

- 2033 entries (2028 words) are not in them.
- 1962 have the same value, wording and word order aside.
- 33 differ, most only in form (*vaya* and *ir*, *muchos* and *muchas*). The ones that change a meaning have a note. On *mallo* (lo, not ella), *da* (causa, not la), *ovalas* (nuestras), *catholics* (esto es), *feasting* (1886, not 1888), *sacudieron* (quedaron) and *sostuvo* (renunció) the scans support the value given here.

Six words open in `copiadores1893/words.tsv` have a value here: *crossing* (E. Cassel), *ropilla* (publicación), *verdugos* (términos), *cadet* (á que), *embreadura* (definitivamente) and *relajo* (premio). They were not put into the readings of 10820, 10823, 10824 and 10825. Eleven of the 13 words of 11425 to 11439 that had no checked source are here too, and another form of the other two (*excaven*, *hablan*). The review opened both scans of all 13, and they are now in the readings.

## What was left out
- 61 entries known only from the tables of other contributors.
- 53 words deduced from context or from their place in the alphabet, with no translation.
- About 320 entries whose two pages could not be matched, or whose value does not stand where the order of the words puts it. Some of these are right.
- 12 words that stand for themselves.

## How the pages were matched, and what was checked
- A program looked for each code word in the transcriptions, and for its value in the plain text of the same telegram (in the same record, or in one close to it). An entry is kept only when at least three of the code words next to it (and 40 % of them) have their values close by, and when the value stands between the values of its neighbours.
- All 767 images open. For 18 entries picked at random both scans were looked at again: the word, the value and the pages were right in all 18.
- The scans were transcribed once, by Claude. No person who reads Spanish has checked the list. 2667 entries rest on one record; for those a slip of the clerk, or of the transcription, would not show.
- Code words are written without accents, as on the forms. A few are misspelled on the form (*cohieress*) and are kept so.

## Words with two values
23 words have two entries, each with its own scans. The note says which one is probably a slip, where that can be told.

Images: `https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/<series>/<year>/<folder>/<record>/CDLIV.<series>.<year>.<folder>.<record>.<image, 4 digits>.jpg`, linked, not copied. For example 2a.1902.8.80.0001 is https://visor.cehm.org.mx/assets/docx/fondos/jzd/CDLIV/2a/1902/8/80/CDLIV.2a.1902.8.80.0001.jpg
